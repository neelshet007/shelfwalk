"""
shelfwalk/agent.py
------------------
Phase 1 rule-based anticipatory agent.

What this file does:
1. Implements the official evaluation interface for evaluate.py:
   - __init__(tools)
   - start(request_id)
   - observe(word)
   - finish()
2. Rule-based commitment policy (Phase 1):
   - Extract slots and completion flags using shelfwalk.extractor.
   - Track candidate set using shelfwalk.tracker.
   - Commit rule: exactly one candidate (candidate_count == 1) AND no incomplete slot.
   - If candidate_count == 1 and no incomplete slot:
     Execute counted search via self.tools.search and commit immediately.
3. Finish fallback:
   - If no early commit occurred, search over the full request and return top match.

JS Equivalent Comments:
- In JS: Class methods do not require an explicit `self` argument.
- In JS: `this.tools = tools;` is `self.tools = tools` in Python.
"""

from typing import Optional, Dict, Any
from shelfwalk.extractor import extract_slots
from shelfwalk.tracker import get_candidate_summary


class Agent:
    """
    Phase 1 Rule-based Anticipatory Agent.
    """

    def __init__(self, tools):
        """
        Initialize the agent with evaluation harness tools.
        tools provides tools.search(query, filters, k).
        """
        # JS equivalent: this.tools = tools;
        self.tools = tools
        self.request_id = None
        self.words = []
        self.committed_product = None
        self.last_slots = {}
        self.searches_done = 0

    def start(self, request_id: str):
        """
        A new shopping request begins. Reset all per-request state.
        """
        self.request_id = request_id
        self.words = []
        self.committed_product = None
        self.last_slots = {}
        self.searches_done = 0

    def observe(self, word: str) -> Optional[Dict[str, Any]]:
        """
        Observe the next word in the stream.
        Returns:
            None: wait for more words
            {"commit": product_id, "filters": {...}, "confidence": 1.0}
        """
        self.words.append(word)
        text = " ".join(self.words)

        # 1. Extract slots and completeness
        extraction = extract_slots(self.words)
        slots = extraction["slots"]
        has_incomplete = extraction["has_incomplete_slot"]
        self.last_slots = slots

        # Format filters for evaluate.py analysis reporting
        reported_filters = {
            "category": slots.get("category"),
            "colour": slots.get("colour"),
            "size": slots.get("size"),
            "brand": slots.get("brand"),
            "max_price": slots.get("budget_max")
        }

        # If already committed to a product, stay committed
        if self.committed_product is not None:
            return {
                "filters": reported_filters,
                "confidence": 1.0
            }

        # 2. Phase 1 Commit Rule:
        # Commit ONLY if:
        # (a) No slot is currently in an incomplete state
        # (b) Exactly one candidate matches all active constraints
        if not has_incomplete:
            summary = get_candidate_summary(slots, query_text=text)
            if summary["candidate_count"] == 1:
                # Exactly one candidate found! Execute counted search to retrieve product_id
                self.searches_done += 1
                hits = self.tools.search(query=text, filters=summary["active_filters"], k=1)
                if hits:
                    self.committed_product = hits[0]["product_id"]
                    return {
                        "commit": self.committed_product,
                        "filters": reported_filters,
                        "confidence": 1.0
                    }

        # If not committing, report current filter reading for analysis
        return {
            "filters": reported_filters,
            "confidence": 0.5
        }

    def finish(self) -> Optional[str]:
        """
        The request is complete.
        Return the final product_id (or None to keep last commit).
        """
        # If we already committed early, keep our answer
        if self.committed_product is not None:
            return self.committed_product

        # Request complete: run final search on full query text
        full_text = " ".join(self.words)
        extraction = extract_slots(self.words)
        slots = extraction["slots"]

        # Build clean filters for search.py
        active_filters = {}
        if slots.get("category"):
            active_filters["category"] = slots["category"]
        if slots.get("colour"):
            active_filters["colour"] = slots["colour"]
        if slots.get("size"):
            active_filters["size"] = slots["size"]
        if slots.get("brand"):
            active_filters["brand"] = slots["brand"]
        if slots.get("budget_max") is not None:
            active_filters["max_price"] = slots["budget_max"]
        if slots.get("budget_min") is not None:
            active_filters["min_price"] = slots["budget_min"]

        self.searches_done += 1
        hits = self.tools.search(query=full_text, filters=active_filters, k=1)
        if hits:
            return hits[0]["product_id"]

        # Fallback relaxation if no exact match passes all constraints
        for drop_key in ("max_price", "size", "brand", "colour", "category"):
            if drop_key in active_filters:
                active_filters.pop(drop_key, None)
                self.searches_done += 1
                hits = self.tools.search(query=full_text, filters=active_filters, k=1)
                if hits:
                    return hits[0]["product_id"]

        # Final query-only fallback
        hits = self.tools.search(query=full_text, filters=None, k=1)
        if hits:
            return hits[0]["product_id"]

        return None
