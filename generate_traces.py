"""
generate_traces.py
------------------
Precomputes full word-by-word streaming execution traces for presets
and sample dev requests, saving them to demo/traces.json.
This ensures the interactive demo works seamlessly 100% offline
even without running server.py!
"""

import json
from pathlib import Path
import pandas as pd

from shelfwalk.extractor import extract_slots
from shelfwalk.tracker import get_candidate_summary
from shelfwalk.hazard import get_hazards
from shelfwalk.corrections import CorrectionStateMachine
from shelfwalk.policy import load_policy
from shelfwalk.features import extract_prefix_features

HERE = Path(__file__).resolve().parent
DEMO_DIR = HERE / "demo"
CATALOGUE_PATH = HERE / "catalogue.csv"
DEV_PATH = HERE / "dev.jsonl"
TRACES_PATH = DEMO_DIR / "traces.json"

df_cat = pd.read_csv(CATALOGUE_PATH)
df_cat = df_cat.where(pd.notnull(df_cat), None)
PRODUCTS = {row["product_id"]: row for row in df_cat.to_dict(orient="records")}

PRESETS = {
    "preset-clean": {
        "title": "Clean Narrowing (Fast Early Commit)",
        "text": "I want navy blue sneakers size 7 Loomsy under 4500 please",
        "tag": "clean",
        "description": "Progressively narrows until only 1 product remains, commits early at conversational closure."
    },
    "preset-correction": {
        "title": "Mid-Stream Correction (Safety Recovery)",
        "text": "Looking for black kurtas XS wait actually maroon Tanaro under 1500",
        "tag": "correction",
        "description": "Refuses premature commitment when 'wait actually' arrives, rewrites colour to maroon, and safely commits to Tanaro XS."
    },
    "preset-late-constraint": {
        "title": "Late Constraint (Addition Trigger)",
        "text": "show me Sonquil headphones under 7,500, also, in blue for my brother",
        "tag": "late_constraint",
        "description": "Handles mid-utterance 'also, in blue' adding a deciding constraint before committing."
    },
    "preset-hinglish": {
        "title": "Hinglish Code-Mixed Shopping",
        "text": "mujhe Pacevo runners chahiye 3000 se kam me neela colour size 9 please",
        "tag": "code_mixed",
        "description": "Natively extracts Hindi tokens ('mujhe', 'chahiye', 'se kam', 'neela') with zero errors."
    }
}


def compute_trace(text: str, policy) -> list:
    words = text.split()
    trace = []
    csm = CorrectionStateMachine()
    committed_product = None
    committed_at = None

    for t in range(1, len(words) + 1):
        sub_words = words[:t]
        c_status = csm.step(sub_words)
        slots = c_status["slots"]
        summary = get_candidate_summary(slots, query_text=" ".join(sub_words))
        hazards = get_hazards(sub_words, slots, summary, csm_status=c_status)
        feat = extract_prefix_features(sub_words, slots, summary, csm_status=c_status)
        should_c, conf = policy.should_commit(feat)

        cand_count = summary["candidate_count"]
        is_safe = (cand_count == 1 and len(hazards) == 0 and (conf >= policy.threshold or should_c))

        if is_safe and not committed_product and summary.get("candidates"):
            pid = summary["candidates"][0]["product_id"]
            committed_product = PRODUCTS.get(pid)
            committed_at = t

        top_cand = None
        if summary.get("candidates"):
            top_cand = PRODUCTS.get(summary["candidates"][0]["product_id"])

        step_obj = {
            "t": t,
            "word": words[t - 1],
            "text_so_far": " ".join(sub_words),
            "filters": {k: v for k, v in slots.items() if v is not None},
            "candidate_count": cand_count,
            "confidence": round(conf, 4),
            "hazards": hazards,
            "is_committed": (committed_product is not None),
            "just_committed": (committed_at == t),
            "committed_product": committed_product,
            "top_candidate": top_cand,
            "committed_at_word": committed_at
        }
        trace.append(step_obj)

    return trace


def main():
    policy = load_policy()
    traces_bundle = {"presets": {}, "dev_examples": {}}

    print("Generating precomputed traces for presets...")
    for preset_id, info in PRESETS.items():
        trace = compute_trace(info["text"], policy)
        traces_bundle["presets"][preset_id] = {
            "id": preset_id,
            "title": info["title"],
            "text": info["text"],
            "tag": info["tag"],
            "description": info["description"],
            "words": info["text"].split(),
            "total_words": len(info["text"].split()),
            "steps": trace
        }

    # Add 10 varied dev examples
    if DEV_PATH.exists():
        print("Generating precomputed traces for dev examples...")
        with open(DEV_PATH, encoding="utf-8") as fh:
            dev_reqs = [json.loads(line) for line in fh if line.strip()]

        for req in dev_reqs[:12]:
            req_id = req["id"]
            trace = compute_trace(req["text"], policy)
            traces_bundle["dev_examples"][req_id] = {
                "id": req_id,
                "title": f"Dev Request {req_id} ({', '.join(req.get('tags', [])) or 'plain'})",
                "text": req["text"],
                "tag": req.get("tags", ["plain"])[0] if req.get("tags") else "plain",
                "words": req["words"],
                "total_words": len(req["words"]),
                "steps": trace
            }

    DEMO_DIR.mkdir(parents=True, exist_ok=True)
    with open(TRACES_PATH, "w", encoding="utf-8") as fh:
        json.dump(traces_bundle, fh, indent=2)

    print(f"Precomputed traces written to {TRACES_PATH}")


if __name__ == "__main__":
    main()
