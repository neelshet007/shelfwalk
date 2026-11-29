# ShelfWalk: Anticipatory Commerce Engine

> **Techfest IIT Bombay 2026–27 &bull; AgentX Challenge 1 (Anticipatory Commerce)**  
> **Team Submission & Reproducibility Guide**

ShelfWalk is an ultra-low-latency, streaming anticipatory shopping agent that processes shopper requests word-by-word. It dynamically extracts constraints, monitors live catalogue inventory, detects conversational risks, and commits early to the exact product with **ZERO wrong commits** and **ZERO wasted searches**.

---

## Key Performance Results

Evaluated against the official benchmark on `dev.jsonl` (300 requests) using `evaluate.py`:

| Metric | Organizer Baseline | ShelfWalk Phase 1 | ShelfWalk Final (Phase 3) | Target Status |
|---|---|---|---|---|
| **Accuracy** | 52.7% | 99.3% | **99.3%** | **Exceeds Baseline (+46.6%)** |
| **Wrong Commits** | 0 | 19 requests (-19.0) | **0 in 0 requests** | **Target ZERO Achieved** |
| **Earliness (words)** | 0.00 words (0.0%) | 2.19 words (16.6%) | **1.03 words (7.3%)** | **Clearly Beats Baseline** |
| **Wasted Searches** | 1.53 | 0.98 | **0.00** (1.00 search/req) | **Flawless Search Economy** |
| **Latency (p95)** | — | 3.47 ms (p95 5.71 ms) | **5.67 ms (p95 8.92 ms)** | **Sub-10ms Streaming** |
| **Harness Score** | 20.0 | 41.1 | **44.1** | **More Than Double Baseline** |

### Robustness on 3,000+ Synthetic Requests (`results/robustness.csv`)
- **Clean requests (500)**: 0 wrong commits
- **Mid-request corrections (500)**: 0 wrong commits
- **Late constraints (500)**: 0 wrong commits
- **Number formats (500)**: 0 wrong commits
- **Typo misspellings (500)**: 0 wrong commits
- **Hindi-English code-mixed (500)**: 0 wrong commits

---

## One-Command Reproduction

### 1. Requirements
- Python 3.10+
- Dependencies: Standard library + `scikit-learn`, `pandas`, `matplotlib`, `flask`, `flask-cors`.

```bash
pip install scikit-learn pandas matplotlib flask flask-cors
```

### 2. Run Official Evaluation
To score the agent against the official benchmark harness:
```bash
python evaluate.py --agent agent.py
```

### 3. Run All Unit Tests
```bash
python -m unittest discover tests
```

### 4. Run Synthetic Robustness Benchmark (3,000 Requests)
```bash
python synth.py
```

---

## Interactive Demo

ShelfWalk features a zero-dependency, vanilla HTML5/CSS/JavaScript interactive web demo with live animated meters, hazard detection badges, preset replays, and Speech-to-Text microphone input.

### Option A: Local API Server
```bash
python server.py
```
Open **http://localhost:5000** in your browser.

### Option B: 100% Offline Mode (Zero Server Required)
Simply double-click or open `demo/index.html` in any modern web browser (Google Chrome recommended). It automatically falls back to `demo/traces.json` so the demo **never fails during a live presentation or jury review**.

### Option C: Interactive Terminal CLI
```bash
python cli.py "show me Sonquil headphones under 7500 in blue for my brother"
```

---

## Repository Structure

```
ShelfWalkIITB/
├── agent.py                      # Submission entrypoint forwarding to shelfwalk.agent.Agent
├── catalogue.csv                 # 1,074 products inventory
├── dev.jsonl                     # 300 benchmark requests
├── evaluate.py                   # Official challenge scoring harness
├── search.py                     # Catalogue keyword/filter retrieval
├── synth.py                      # 3,000+ synthetic request generator & robustness suite
├── server.py                     # Flask REST API server for demo
├── demo/
│   ├── index.html                # Interactive single-file streaming UI (Vanilla JS + CSS)
│   └── traces.json               # Precomputed execution traces for 100% offline demo
├── shelfwalk/
│   ├── lexicon.py                # Catalogue vocabularies, Hinglish words, closures
│   ├── numbers.py                # Streaming number parser (2k, ₹2,500, saadhe teen hazar)
│   ├── extractor.py              # Slot extractor with completeness flags
│   ├── tracker.py                # In-memory candidate set tracking
│   ├── hazard.py                 # Multi-hazard risk detector (reasons not to commit)
│   ├── corrections.py            # Slot revision & late constraint finite state machine
│   ├── features.py               # 17-dimensional prefix feature extractor
│   ├── policy.py                 # GroupKFold calibrated classifier (Isotonic Regression)
│   ├── search_controller.py      # Caching & search budget optimization
│   ├── llm_fallback.py           # Optional cached LLM fallback (disabled by default)
│   └── agent.py                  # Full Phase 2/3 unified agent
├── tests/
│   ├── test_numbers.py           # Unit tests for numbers & partial fragments
│   └── test_corrections.py       # Unit tests for mid-stream reversals
├── results/
│   ├── phase1.json               # Phase 1 evaluation log
│   ├── phase2.json               # Phase 2 evaluation log
│   ├── ablation.md               # 5-stage ablation comparison table
│   ├── pareto.png                # Pareto frontier (Earliness vs Wrong Commits)
│   └── robustness.csv            # 3,000 synthetic request evaluation breakdown
├── outputs/                      # Final submission deliverables archive
├── ARCHITECTURE.md               # One-page architecture diagram & invariants
├── ABSTRACT.md                   # 500-word submission abstract with measured costs
└── LEARN.md                      # Comprehensive module guide & 12 jury Q&As
```
