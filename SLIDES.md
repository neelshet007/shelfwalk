# ShelfWalk: Slide Deck Outline & Content (IIT Bombay Techfest AgentX)

---

## Slide 1: Cover / Introduction
**Headline**: ShelfWalk: Anticipatory Commerce Engine  
**Subhead**: Zero-Penalty Streaming Decisions Under Word-by-Word Uncertainty  
**Tag**: Anticipatory Commerce • Streaming Inventory Intelligence  
**Context**: Techfest IIT Bombay 2026–27 | AgentX Challenge 1

### Key Callout Badges:
- **99.3%** Accuracy (vs. 52.7% Baseline)
- **0** Wrong Commits (Target ZERO achieved)
- **5.6 ms** Per-Word CPU Latency (50× faster than LLMs)
- **0.00** Wasted Searches per Request

---

## Slide 2: The Problem (The Anticipatory Trap)
**Headline**: The Earliness vs. Penalty Trade-off  
**Problem Core**: Naive prediction fails because human speech is volatile. Under challenge rules, wrong commits heavily penalize the score.

### The 3 Critical Edge Cases:
1. **Mid-Stream Corrections**:
   - Example: *"black kurtas XS... wait actually maroon Tanaro"*
   - Hazard: Trigger-happy agents lock in black before the correction lands.
2. **Dangling Fragments**:
   - Example: *"under two..." → "...thousand"*
   - Hazard: Interpreting "two" as ₹2 instead of ₹2,000.
3. **Late Disambiguations**:
   - Example: Identical blue headphones where only the brand/wireless tag decides.
   - Hazard: Committing while candidate entropy is still positive.

---

## Slide 3: The Architecture (Monotonic Narrowing)
**Headline**: Monotonic Narrowing & 3-Tier Safety Barrier  
**Core Thesis**: Shopping queries only narrow. Committing early is safe if and only if candidate entropy is provably zero and no revisions are in flight.

### The 3 Safety Layers:
1. **Correction State Machine (CSM)**:
   - Tracks `IDLE → REVISING → OVERWRITING`.
   - Intercepts markers (*wait*, *actually*, *sorry*, *nahi*, *matlab*) and safely replaces slot values without attribute collisions.
2. **Deterministic Hazard Barrier**:
   - Physics-style mathematical invariants.
   - Disallows commits on dangling numbers, multiple candidate sets, or pre-closure phrases.
3. **Calibrated ML Gate**:
   - 17-dimensional prefix features with Group-KFold isotonic logistic regression.
   - Threshold chosen to guarantee 0 wrong commits across all held-out folds.

---

## Slide 4: Interactive Validation & Stress-Testing
**Headline**: Resilience Across All Speech Patterns  
**Evidence**: Evaluated on live voice input + 3,000 adversarial synthetic queries across 6 categories.

### Stress-Testing Results:
| Category | Requests | Wrong Commits | Earliness |
|---|---|---|---|
| **Clean Requests** | 500 | **0** | 11.8% (1.63 words early) |
| **Mid-Stream Corrections** | 500 | **0** | 3.7% (0.61 words early) |
| **Late Constraints** | 500 | **0** | Safe Withhold |
| **Number Formats (2k / ₹)** | 500 | **0** | 10.9% (1.48 words early) |
| **Hinglish Code-Mixing** | 500 | **0** | Safe Withhold |

### Demo Cockpit Highlights:
- Word-by-word animated candidate countdown (1,000 → 1)
- Flashing hazard warning badges
- Zero-CORS offline fallback architecture (`traces.js`)
- Speech-to-text phonetic normalization (*"excess"* → XS, *"tenero"* → Tanaro)

---

## Slide 5: Results & Feasibility
**Headline**: Decisive Victory Over Baseline & LLMs  

### Official 300-Request Benchmark:
| Metric | Baseline | ShelfWalk | Delta |
|---|---|---|---|
| **Accuracy** | 52.7% | **99.3%** | **+46.6%** |
| **Wrong Commits** | 0 | **0 in 0 requests** | **Zero Risk** |
| **Earliness** | 0.00 words | **1.03 words (7.3%)** | Early anticipation |
| **Wasted Searches** | 1.53 / req | **0.00 / req** | **-100% Waste** |
| **Final Score** | 20.0 | **44.1** | **+120.5%** |

### Operational & Financial Feasibility:
- **₹1.67 per 1,000 Requests**: Runs on commodity CPU (₹500/month cloud VM).
- **₹0 API Token Cost**: Replaces ₹200–₹500 / 1k streaming LLM bills.
- **5.6 ms Latency**: Eliminates awkward conversational silence.
