"""
shelfwalk/tracker.py
--------------------
Maintains and analyzes the candidate product set as filters evolve.

What this file does:
1. Translates extracted slots into catalogue filter constraints.
2. Queries the candidate set from catalogue.csv (reusing search.py logic).
3. Computes summary metrics after each word:
   - candidate_count: number of products currently matching all constraints
   - price_spread: min and max prices among current candidates
   - size_spread: set of distinct sizes available among candidates
   - unstated_slots: list of standard slots not yet constrained by the shopper
   - is_unique: boolean flag indicating if candidate_count == 1

JS Equivalent Comments:
- In JS: You would query an in-memory array using `.filter()` and compute spreads
  using `Math.min(...prices)` and `Math.max(...prices)`.
- In Python: We use list comprehensions and standard min()/max() functions.
"""

from typing import Dict, Any, List, Optional
from search import search, FILTER_FIELDS


def get_candidate_summary(slots: Dict[str, Any], query_text: str = "") -> Dict[str, Any]:
    """
    Compute candidate set metrics from current extracted slots.

    Parameters:
        slots: dictionary with keys 'category', 'colour', 'size', 'brand',
               'budget_min', 'budget_max'.
        query_text: raw text so far (used for ranking if needed).

    Returns:
        {
            "candidates": List[Dict],
            "candidate_count": int,
            "is_unique": bool,
            "price_spread": Optional[Dict[str, int]],
            "size_spread": List[str],
            "unstated_slots": List[str]
        }
    """
    # 1. Map slot keys to search.py filter keys
    # JS equivalent: build clean object without null/undefined
    filters = {}
    if slots.get("category"):
        filters["category"] = slots["category"]
    if slots.get("colour"):
        filters["colour"] = slots["colour"]
    if slots.get("size"):
        filters["size"] = slots["size"]
    if slots.get("brand"):
        filters["brand"] = slots["brand"]
    if slots.get("budget_max") is not None:
        filters["max_price"] = slots["budget_max"]
    if slots.get("budget_min") is not None:
        filters["min_price"] = slots["budget_min"]

    # 2. Identify unstated slots
    standard_slots = ["category", "colour", "size", "brand", "budget_max"]
    unstated = [s for s in standard_slots if slots.get(s) is None]

    # 3. Retrieve matching candidate products
    # We fetch up to 100 candidates to analyze the distribution
    candidates = search(query=query_text, filters=filters, k=100)
    count = len(candidates)

    # 4. Compute price and size spread
    price_spread = None
    size_spread = []

    if candidates:
        prices = [c["price"] for c in candidates]
        price_spread = {
            "min": min(prices),
            "max": max(prices)
        }
        # Unique non-empty sizes
        size_spread = sorted(list(set(c["size"] for c in candidates if c.get("size"))))

    return {
        "candidates": candidates,
        "candidate_count": count,
        "is_unique": (count == 1),
        "price_spread": price_spread,
        "size_spread": size_spread,
        "unstated_slots": unstated,
        "active_filters": filters
    }
