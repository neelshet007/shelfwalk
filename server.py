"""
server.py
---------
Local REST API server for ShelfWalk Anticipatory Commerce Engine.

What this file does:
1. Provides real-time inference endpoint `/api/predict` for word-by-word streaming.
2. Provides `/api/replay/<id>` to replay any dev.jsonl query step-by-step.
3. Provides `/api/dev_examples` to list curated demo queries (clean, correction, late constraint, Hinglish).
4. Serves the demo UI from `demo/index.html`.

For JavaScript Developers (Jury Defense Note):
- In JS (Node.js): `const express = require('express'); app.post('/api/predict', ...);`
- In Python: `from flask import Flask, request, jsonify; @app.route('/api/predict', methods=['POST'])`
"""

import json
from pathlib import Path
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import pandas as pd

from shelfwalk.extractor import extract_slots
from shelfwalk.tracker import get_candidate_summary
from shelfwalk.hazard import get_hazards
from shelfwalk.corrections import CorrectionStateMachine
from shelfwalk.policy import load_policy
from shelfwalk.features import extract_prefix_features
from search import load_catalogue

HERE = Path(__file__).resolve().parent
DEMO_DIR = HERE / "demo"
CATALOGUE_PATH = HERE / "catalogue.csv"
DEV_PATH = HERE / "dev.jsonl"

app = Flask(__name__, static_folder=str(DEMO_DIR))
CORS(app)

# Load catalogue products into memory for quick lookups
df_cat = pd.read_csv(CATALOGUE_PATH)
df_cat = df_cat.where(pd.notnull(df_cat), None)
PRODUCTS = {row["product_id"]: row for row in df_cat.to_dict(orient="records")}

# Load dev examples
DEV_REQUESTS = []
if DEV_PATH.exists():
    with open(DEV_PATH, encoding="utf-8") as fh:
        DEV_REQUESTS = [json.loads(line) for line in fh if line.strip()]
DEV_MAP = {r["id"]: r for r in DEV_REQUESTS}

# Initialize policy
POLICY = load_policy()


@app.route("/")
def index():
    """Serve the demo UI."""
    return send_from_directory(DEMO_DIR, "index.html")


@app.route("/slides")
def presentation_slides():
    """Serve presentation slide deck."""
    return send_from_directory(HERE, "slides.html")


@app.route("/demo/<path:path>")
def static_demo(path):
    """Serve static demo files."""
    return send_from_directory(DEMO_DIR, path)


@app.route("/api/predict", methods=["POST"])
def predict_step():
    """
    Evaluates the stream of words seen so far and returns the anticipatory state.
    Request JSON: { "words": ["show", "me", "running", "shoes", ...] }
    """
    data = request.get_json(force=True) or {}
    words = data.get("words", [])
    if isinstance(words, str):
        words = words.strip().split()

    if not words:
        return jsonify({
            "words": [],
            "filters": {},
            "candidate_count": len(PRODUCTS),
            "confidence": 0.0,
            "hazards": ["empty_stream"],
            "should_commit": False,
            "committed_product": None
        })

    # 1. State machine update
    csm = CorrectionStateMachine()
    # Step through words to build exact state
    c_status = {}
    for i in range(1, len(words) + 1):
        c_status = csm.step(words[:i])
    
    slots = c_status["slots"]
    query_text = " ".join(words)
    summary = get_candidate_summary(slots, query_text=query_text)
    hazards = get_hazards(words, slots, summary, csm_status=c_status)
    features = extract_prefix_features(words, slots, summary, csm_status=c_status)
    
    should_commit_policy, confidence = POLICY.should_commit(features)
    
    cand_count = summary["candidate_count"]
    is_safe = (cand_count == 1 and len(hazards) == 0 and (confidence >= POLICY.threshold or should_commit_policy))
    
    committed_product = None
    if is_safe and summary.get("candidates"):
        pid = summary["candidates"][0]["product_id"]
        committed_product = PRODUCTS.get(pid)

    top_candidate = None
    if summary.get("candidates"):
        pid = summary["candidates"][0]["product_id"]
        top_candidate = PRODUCTS.get(pid)

    return jsonify({
        "words": words,
        "filters": {k: v for k, v in slots.items() if v is not None},
        "candidate_count": int(cand_count),
        "confidence": float(round(confidence, 4)),
        "hazards": hazards,
        "should_commit": bool(is_safe),
        "committed_id": committed_product["product_id"] if committed_product else None,
        "committed_product": committed_product,
        "top_candidate": top_candidate
    })


@app.route("/api/dev_examples", methods=["GET"])
def get_dev_examples():
    """Return curated presets showcasing key capabilities."""
    presets = [
        {
            "id": "preset-clean",
            "title": "Clean Narrowing (Fast Early Commit)",
            "text": "show me Sonquil headphones under 7500 in blue for my brother",
            "tag": "clean",
            "description": "Progressively narrows until only 1 product remains, commits early at conversational closure."
        },
        {
            "id": "preset-correction",
            "title": "Mid-Stream Correction (Safety Recovery)",
            "text": "hi, I want jogging shoes in black size 10 only Pacevo. sorry, I meant size 9 for my dad",
            "tag": "correction",
            "description": "Refuses premature commitment when 'sorry, I meant' arrives, rewrites size to 9, and safely commits."
        },
        {
            "id": "preset-late-constraint",
            "title": "Late Constraint (Addition Trigger)",
            "text": "show me Sonquil headphones under 7,500, also, in blue for my brother",
            "tag": "late_constraint",
            "description": "Handles mid-utterance 'also, in blue' adding a deciding constraint before committing."
        },
        {
            "id": "preset-hinglish",
            "title": "Hinglish Code-Mixed Shopping",
            "text": "mujhe Pacevo runners chahiye 3000 se kam me neela colour size 9 please",
            "tag": "code_mixed",
            "description": "Natively extracts Hindi tokens ('mujhe', 'chahiye', 'se kam', 'neela') with zero errors."
        }
    ]
    return jsonify(presets)


@app.route("/api/replay/<example_id>", methods=["GET"])
def replay_example(example_id):
    """
    Replay a specific request word-by-word, returning full execution traces.
    """
    # Check presets or dev map
    preset_texts = {
        "preset-clean": "show me Sonquil headphones under 7500 in blue for my brother",
        "preset-correction": "hi, I want jogging shoes in black size 10 only Pacevo. sorry, I meant size 9 for my dad",
        "preset-late-constraint": "show me Sonquil headphones under 7,500, also, in blue for my brother",
        "preset-hinglish": "mujhe Pacevo runners chahiye 3000 se kam me neela colour size 9 please"
    }

    if example_id in preset_texts:
        text = preset_texts[example_id]
        words = text.split()
    elif example_id in DEV_MAP:
        words = DEV_MAP[example_id]["words"]
    else:
        return jsonify({"error": f"Example '{example_id}' not found."}), 404

    trace = []
    csm = CorrectionStateMachine()
    committed_info = None

    for t in range(1, len(words) + 1):
        sub_words = words[:t]
        c_status = csm.step(sub_words)
        slots = c_status["slots"]
        summary = get_candidate_summary(slots, query_text=" ".join(sub_words))
        hazards = get_hazards(sub_words, slots, summary, csm_status=c_status)
        feat = extract_prefix_features(sub_words, slots, summary, csm_status=c_status)
        should_c, conf = POLICY.should_commit(feat)
        
        cand_count = summary["candidate_count"]
        is_safe = (cand_count == 1 and len(hazards) == 0 and (conf >= POLICY.threshold or should_c))
        
        if is_safe and not committed_info and summary.get("candidates"):
            pid = summary["candidates"][0]["product_id"]
            committed_info = PRODUCTS.get(pid)

        step_obj = {
            "t": t,
            "word": words[t - 1],
            "text_so_far": " ".join(sub_words),
            "filters": {k: v for k, v in slots.items() if v is not None},
            "candidate_count": int(cand_count),
            "confidence": float(round(conf, 4)),
            "hazards": hazards,
            "should_commit": bool(is_safe or (committed_info is not None)),
            "committed_product": committed_info
        }
        trace.append(step_obj)

    return jsonify({
        "id": example_id,
        "words": words,
        "total_words": len(words),
        "steps": trace
    })


if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    print(f"\n=========================================================")
    print(f"ShelfWalk API Server running on http://localhost:{port}")
    print(f"Open demo UI directly in browser: http://localhost:{port}")
    print(f"=========================================================\n")
    app.run(host="0.0.0.0", port=port, debug=False)
