"""
shelfwalk/agent.py
------------------
Phase 2 Safety-Layer Anticipatory Agent.

What this file does:
1. Implements the official evaluation interface for evaluate.py:
   - __init__(tools, threshold=0.95, max_wasted_searches=1)
   - start(request_id)
   - observe(word)
   - finish()
2. Phase 2 Safety Layer Architecture:
   - State Machine (shelfwalk.corrections): tracks active slots and handles mid-stream
     corrections ("black, no wait, white") and late constraints ("also, in blue").
   - Hazard Detector (shelfwalk.hazard): detects in-flight markers, dangling operators,
     and candidate split hazards.
   - Calibrated Policy (shelfwalk.policy): uses scikit-learn isotonic calibrated
     probabilities trained with GroupKFold cross-validation.
   - Search Controller (shelfwalk.search_controller): caches searches, gates execution
     on filter state changes, verifies early answers against the full request, and
     enforces tunable max_wasted_searches.
3. Final Commit Rule:
   Commit if:
     (a) exactly one candidate matches all active constraints (candidate_count == 1)
     (b) NO hazards detected (len(hazards) == 0)
     (c) calibrated policy confidence >= threshold

JS Equivalent Comments:
- In JS: You would import modules and instantiate helper classes in the constructor.
  In Python, we import from `shelfwalk.*` and initialize them in `__init__`.
"""

from typing import Optional, Dict, Any
from shelfwalk.corrections import CorrectionStateMachine
from shelfwalk.tracker import get_candidate_summary
from shelfwalk.hazard import get_hazards
from shelfwalk.features import extract_prefix_features
from shelfwalk.policy import load_policy, CommitPolicy
from shelfwalk.search_controller import SearchController
from shelfwalk.extractor import extract_slots


class Agent:
    """
    Phase 2 Anticipatory Shopping Agent with Safety Layer.
    """

    def __init__(self, tools, threshold: Optional[float] = None, max_wasted_searches: int = 1):
        """
        Initialize the agent.
        - tools: harness tools (tools.search, tools.record_search)
        - threshold: calibrated confidence cutoff (defaults to model's zero-wrong threshold)
        - max_wasted_searches: tunable limit on wasted searches per request
        """
        # JS equivalent: this.tools = tools; this.threshold = threshold;
        self.tools = tools
        self.max_wasted_searches = max_wasted_searches

        # Subsystems
        self.corrections = CorrectionStateMachine()
        self.search_controller = SearchController(tools, max_wasted_searches=max_wasted_searches)
        self.policy: CommitPolicy = load_policy(threshold=threshold)
        self.threshold = self.policy.threshold

        # Per-request state
        self.request_id = None
        self.words = []
        self.committed_product = None
        self.committed_at_word: Optional[int] = None
        self.last_reported_filters = {}

    def start(self, request_id: str):
        """
        A new shopping request begins. Reset all subsystem states.
        """
        self.request_id = request_id
        self.words = []
        self.committed_product = None
        self.committed_at_word = None
        self.last_reported_filters = {}

        self.corrections.reset()
        self.search_controller.reset()

    def observe(self, word: str) -> Optional[Dict[str, Any]]:
        """
        Observe the next word in the streaming query.
        Returns:
            None: wait
            {"commit": product_id, "filters": {...}, "confidence": 1.0}
        """
        self.words.append(word)
        t = len(self.words)
        text = " ".join(self.words)

        # 1. Update corrections state machine
        corr_status = self.corrections.step(self.words)
        slots = corr_status["slots"]

        # Format filters for evaluate.py analysis reporting
        reported_filters = {
            "category": slots.get("category"),
            "colour": slots.get("colour"),
            "size": slots.get("size"),
            "brand": slots.get("brand"),
            "max_price": slots.get("budget_max")
        }
        self.last_reported_filters = reported_filters

        # If already committed to a product, stay committed
        if self.committed_product is not None:
            return {
                "filters": reported_filters,
                "confidence": 1.0
            }

        # 2. Candidate tracking
        summary = get_candidate_summary(slots, query_text=text)
        cand_count = summary["candidate_count"]

        # 3. Hazard detection
        hazards = get_hazards(self.words, slots, summary, csm_status=corr_status)

        # 4. Feature extraction & calibrated policy evaluation
        features = extract_prefix_features(self.words, slots, summary, total_words=14, csm_status=corr_status)
        should_commit_policy, confidence = self.policy.should_commit(features)

        # 5. Final Safety-Layer Commit Rule:
        # Commit if:
        #   (a) candidate set is unique (cand_count == 1)
        #   (b) NO hazard detected (len(hazards) == 0)
        #   (c) calibrated policy confidence >= threshold
        if cand_count == 1 and len(hazards) == 0 and (confidence >= self.threshold or should_commit_policy):
            hits = self.search_controller.search(
                query=text,
                filters=summary["active_filters"],
                k=1
            )
            if hits:
                self.committed_product = hits[0]["product_id"]
                self.committed_at_word = t
                self.search_controller.record_early_commit(hits[0])

                return {
                    "commit": self.committed_product,
                    "filters": reported_filters,
                    "confidence": confidence
                }

        # If waiting, report current filter reading for evaluate.py filter accuracy scoring
        return {
            "filters": reported_filters,
            "confidence": confidence
        }

    def finish(self) -> Optional[str]:
        """
        The request is complete.
        Verifies early commitment against the complete request or runs final search.
        """
        full_text = " ".join(self.words)
        full_extraction = extract_slots(self.words)
        full_slots = full_extraction["slots"]

        full_filters = {
            "category": full_slots.get("category"),
            "colour": full_slots.get("colour"),
            "size": full_slots.get("size"),
            "brand": full_slots.get("brand"),
            "max_price": full_slots.get("budget_max"),
            "min_price": full_slots.get("budget_min")
        }

        # Verify early answer against the full request using SearchController
        final_id = self.search_controller.verify_and_finalize(full_text, full_filters)
        return final_id
