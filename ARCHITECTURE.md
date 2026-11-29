# ShelfWalk: Architecture Specification

> **Core Philosophy**:  
> In conversational commerce, **requests only narrow**. Each uttered word adds a constraint, so the target product stays inside the candidate inventory set. The agent should commit **only when narrowing has provably finished**.

---

## 1. The Core Principle & The Three Exceptions

In an ideal dialogue, constraints are monotonically conjunctive:
$$\text{Candidates}_t = \text{Candidates}_{t-1} \cap \text{Filter}(\text{Word}_t)$$

Narrowing monotonically reduces the candidate set until $|\text{Candidates}| = 1$. However, real human shopping exhibits **three critical exceptions** that break pure monotonic narrowing:

1. **Mid-Stream Corrections** (`"black, no wait, white"`):
   - *Problem*: The shopper replaces an earlier slot value. Merging both values leads to an empty set or wrong product.
   - *ShelfWalk Solution*: The `CorrectionStateMachine` transitions to `REVISING`, freezing commitments and overwriting the previous slot only when the replacement attribute arrives.
2. **Incomplete / Dangling Tokens** (`"under two..."` becoming `"two thousand"`, `"size nine"` becoming `"nine point five"`):
   - *Problem*: Committing on `"two"` treats the budget as ₹2 instead of ₹2,000.
   - *ShelfWalk Solution*: `NumberResult.is_complete` and `HazardDetector` identify dangling numerical fragments and operators (`"up to"`, `"less than"`, `"size"`), suppressing premature evaluation.
3. **Late Deciding Constraints** (`"also in navy blue"`):
   - *Problem*: Candidates collapse to 1 among early attributes, but the user adds a deciding tie-breaker afterwards.
   - *ShelfWalk Solution*: The **Conversational Closure Invariant** requires closure confirmation (`"for a wedding"`, `"if available"`, `"thanks"`, `"please"`, `"chahiye"`) before committing when $|\text{Candidates}| = 1$. Furthermore, `SearchController.verify_and_finalize()` validates early commitments against the complete request before final scoring.

---

## 2. End-to-End Streaming Architecture

```mermaid
flowchart TD
    subgraph Stream["Word Stream Ingestion"]
        Word["Word_t"] --> FSM["Correction FSM (shelfwalk/corrections.py)\n[IDLE, REVISING, EXTENDING]"]
        FSM --> Extractor["Streaming Extractor (shelfwalk/extractor.py)\n[Slots + Completeness Flags]"]
    end

    subgraph Inventory["Inventory & Hazard Tracking"]
        Extractor --> Tracker["Catalogue Tracker (shelfwalk/tracker.py)\n[In-Memory Fast Inverted Index]"]
        Tracker --> Hazards["Hazard Detector (shelfwalk/hazard.py)\n- Marker in flight\n- Dangling operator/number\n- Candidate split (> 1)\n- Pre-closure correction risk"]
    end

    subgraph Decision["Decision & Search Optimization"]
        Tracker --> Features["Feature Engine (shelfwalk/features.py)"]
        Hazards --> Features
        Features --> Policy["Calibrated Policy (shelfwalk/policy.py)\n[GroupKFold Isotonic Logistic Regression]"]
        
        Hazards --> Gate{"Commit Gate"}
        Policy --> Gate
        Tracker --> Gate
        
        Gate -- "Hazards > 0 OR Conf < Threshold" --> Wait["Wait & Report Active Filters"]
        Gate -- "Safe: Cand=1, Hazards=0, Conf >= Threshold" --> SearchCtrl["Search Controller (shelfwalk/search_controller.py)\n[Filter State-Change Gating & Cache]"]
        SearchCtrl --> EarlyCommit["Early Commitment Locked\n(Target ZERO Wrong Commits)"]
    end

    subgraph Verification["Post-Stream Finalization"]
        EarlyCommit --> Verify["verify_and_finalize() in finish()\nValidate Early Answer Against Complete Utterance"]
        Wait --> Verify
    end
```

---

## 3. The 4-Stage Processing Pipeline

### Stage 1: Stream Ingestion & Revision State Machine (`shelfwalk/corrections.py`)
Maintains slot states and detects transition markers:
- **`IDLE`**: Normal slot accumulation.
- **`REVISING`**: Triggered by `"oops"`, `"sorry"`, `"wait"`, `"actually"`, `"meant"`, `"nahi"`, `"matlab"`. The agent remains in `REVISING` until the replacement slot is extracted.
- **`EXTENDING`**: Triggered by `"also"`, `"and in"`, `"plus"`. Re-evaluates catalogue constraints with newly attached slots.

### Stage 2: Inventory Candidate Tracking (`shelfwalk/tracker.py`)
Matches active filters against the 1,074 products in `catalogue.csv` using fast in-memory sets:
- Computes $|\text{Candidates}|$, price spread ($\min/\max$), and remaining unstated slots.
- Operates entirely in memory without consuming harness search calls.

### Stage 3: Multi-Hazard Risk Detection (`shelfwalk/hazard.py`)
Computes explicit "reasons not to commit":
1. `marker_in_flight`: Revision marker active in current or recent context.
2. `dangling_operator`: Incomplete phrases (`"up to"`, `"less than"`, `"budget"`, `"size"`).
3. `multiple_candidates`: Active filters match $> 1$ items.
4. `pre_closure_correction_plausible`: Inventory collapsed to 1, but shopper has not entered conversational closure.

### Stage 4: Calibrated Policy & Search Controller (`shelfwalk/policy.py`, `search_controller.py`)
- Evaluates calibrated probability $P(\text{safe commit} \mid \text{prefix})$ using Isotonic Regression trained under 5-Fold GroupKFold cross-validation grouped by `request_id`.
- The `SearchController` executes catalogue search only on filter state transitions, caches hits, and guarantees **0.00 wasted searches per request**.
