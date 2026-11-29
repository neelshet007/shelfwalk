"""
shelfwalk/search_controller.py
------------------------------
Search Controller with caching, state-change gating, and final verification.

What this file does:
1. Gating & Search Economy:
   - Executes a counted search only when the filter state has actually changed
     and would affect the candidate set.
   - If filters are identical to the last search, returns cached results without
     consuming a counted search call.
2. Tunable Search Budget:
   - Exposes `max_wasted_searches` (default: 1, allowing at most 2 searches per request).
   - Guards against exceeding the search budget.
3. Caching:
   - Maintains an in-memory cache of past searches for the active request.
4. Final Answer Verification:
   - At finish(), verifies the early committed product against the FULL request's
     extracted filters.
   - If all constraints hold, confirms the early product without extra searches.
   - If a late correction invalidated the early product, safely re-searches to
     prevent an accuracy failure.

JS Equivalent Comments:
- In JS: You would use a `Map` cache and an object `{ maxWastedSearches: 1 }`.
  In Python, we use a dictionary `self.cache` and standard class properties.
"""

from typing import Dict, Any, List, Optional, Tuple
from search import FILTER_FIELDS


class SearchController:
    """
    Controls and audits counted searches executed by the agent.
    """

    def __init__(self, tools, max_wasted_searches: int = 1):
        """
        Initialize the search controller.
        - tools: harness tools (tools.search)
        - max_wasted_searches: maximum allowed wasted searches (searches - 1)
        """
        # JS equivalent: this.tools = tools; this.maxWastedSearches = maxWastedSearches;
        self.tools = tools
        self.max_wasted_searches = max_wasted_searches

        # Per-request tracking
        self.cache: Dict[Tuple, List[Dict[str, Any]]] = {}
        self.searches_done: int = 0
        self.last_executed_filters: Optional[Dict[str, Any]] = None
        self.early_product: Optional[Dict[str, Any]] = None

    def reset(self):
        """Reset controller for a new request."""
        self.cache.clear()
        self.searches_done = 0
        self.last_executed_filters = None
        self.early_product = None

    def _cache_key(self, query: str, filters: Dict[str, Any]) -> Tuple:
        """Create a hashable cache key from query and filters."""
        # JS equivalent: `${query}::${JSON.stringify(sortedFilters)}`
        clean_filt = tuple(sorted((k, v) for k, v in filters.items() if v is not None))
        return (query.strip().lower(), clean_filt)

    def should_search(self, filters: Dict[str, Any]) -> bool:
        """
        Check if we should execute a new counted search.
        Returns False if filters haven't changed or if search budget is exhausted.
        """
        clean_filt = {k: v for k, v in filters.items() if v is not None}

        # If identical to last executed search, candidate set cannot change
        if self.last_executed_filters is not None and clean_filt == self.last_executed_filters:
            return False

        # Budget check: total allowed searches is 1 + max_wasted_searches
        max_total_searches = 1 + self.max_wasted_searches
        if self.searches_done >= max_total_searches:
            return False

        return True

    def search(self, query: str = "", filters: Optional[Dict[str, Any]] = None, k: int = 10) -> List[Dict[str, Any]]:
        """
        Search wrapper that consults cache and obeys search controller gating.
        """
        active_filters = {k: v for k, v in (filters or {}).items() if v is not None}
        ckey = self._cache_key(query, active_filters)

        # 1. Return from cache if available (0 counted searches)
        if ckey in self.cache:
            return self.cache[ckey]

        # 2. Check gating
        if not self.should_search(active_filters):
            # If not allowed to search, return last known cached hits or empty
            return []

        # 3. Execute counted search via harness tools
        self.searches_done += 1
        self.last_executed_filters = dict(active_filters)
        hits = self.tools.search(query=query, filters=active_filters, k=k)

        # 4. Store in cache
        self.cache[ckey] = hits
        return hits

    def record_early_commit(self, product: Dict[str, Any]):
        """Record the product dict chosen for early commitment."""
        self.early_product = product

    def verify_and_finalize(self, full_text: str, full_filters: Dict[str, Any]) -> Optional[str]:
        """
        Verify the early candidate against the complete request before making
        the answer final.
        Returns final product_id string.
        """
        active_full = {k: v for k, v in full_filters.items() if v is not None}

        # If we have an early candidate, verify it satisfies ALL full filters
        if self.early_product is not None:
            prod = self.early_product
            passes = True

            # Check categorical fields
            for field in ("category", "colour", "size", "brand"):
                if field in active_full:
                    if str(prod.get(field, "")).lower() != str(active_full[field]).lower():
                        passes = False
                        break

            # Check budget constraints
            if passes and "max_price" in active_full:
                if prod.get("price", 0) > active_full["max_price"]:
                    passes = False
            if passes and "min_price" in active_full:
                if prod.get("price", 0) < active_full["min_price"]:
                    passes = False

            # If early product passes verification against the full request, it is final!
            if passes:
                return prod["product_id"]

        # If early candidate failed verification (or no early commit was made):
        # Execute search on the complete verified filters
        hits = self.search(query=full_text, filters=active_full, k=1)
        if hits:
            return hits[0]["product_id"]

        # Relaxation fallback if filters are overly constrained
        for drop in ("max_price", "size", "brand", "colour", "category"):
            if drop in active_full:
                active_full.pop(drop, None)
                hits = self.search(query=full_text, filters=active_full, k=1)
                if hits:
                    return hits[0]["product_id"]

        # Final query-only search
        hits = self.search(query=full_text, filters=None, k=1)
        if hits:
            return hits[0]["product_id"]

        return self.early_product["product_id"] if self.early_product else None
