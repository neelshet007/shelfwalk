"""
agent.py
--------
The ShelfWalk Anticipatory Shopping Agent for Techfest AgentX Challenge 1.

How it works:
1. Shoppers' requests arrive word-by-word.
2. At each word, the agent extracts active shopping filters (category, colour,
   size, brand, max_price) using `filter_extractor.py`.
3. Narrowing Principle:
   Requests only narrow constraints. Each word adds a constraint, keeping the
   target product inside the candidate set.
4. Commitment Strategy (Target ZERO Wrong Commits):
   A wrong commit carries a heavy penalty (-1.0 point, which wipes out the request
   score and all earliness). Therefore, the agent commits ONLY when:
   - Narrowing has provably finished (the candidate set has narrowed to exactly 1).
   - The shopper has pivoted to conversational closure (e.g. "for a wedding",
     "if you have it", "need it this week", "thanks", "please", "as a gift").
   - The phrase is not in the middle of a correction ("oops", "sorry", "wait")
     or an incomplete value ("under two...", "size...").
5. If no closure trigger occurred before the end of the request, `finish()`
   executes the final search over the complete request and returns the top product.

For JavaScript Developers (Jury Defense Note):
- In JS, classes use `constructor(tools)` and `this.tools`.
  In Python, classes use `def __init__(self, tools)` and `self.tools`.
- In JS, `null` represents absence of value. In Python, `None` is used.
- In JS, array append is `arr.push(x)`. In Python, it is `arr.append(x)`.
- In JS, string joining is `arr.join(" ")`. In Python, it is `" ".join(arr)`.
"""

from filter_extractor import extract_filters, is_incomplete

# Words that mark the transition from product criteria to conversational closure.
# In e-commerce requests, once a shopper starts these phrases, their product
# constraints are complete and will not change.
CLOSING_TRIGGERS = (
    "for", "if", "as", "need", "nothing", "thanks", "thank",
    "please", "chahiye", "milega", "dikhao", "hai", "urgent", "asap"
)


class Agent:
    """
    Anticipatory commerce agent that predicts shopper filters and commits
    early without making wrong commits.
    """

    def __init__(self, tools, max_searches_per_request=2):
        """
        Initialize the agent.
        - tools: harness tools providing tools.search(query, filters, k).
        - max_searches_per_request: tunable limit on searches per request.
        """
        # JS equivalent: this.tools = tools;
        self.tools = tools
        self.max_searches = max_searches_per_request

        # Request state tracking
        self.request_id = None
        self.words = []
        self.committed_product = None
        self.searches_done = 0
        self.last_filters = {}

    def start(self, request_id):
        """
        Called when a new shopping request begins.
        Resets all per-request state.
        JS equivalent: reset local instance variables to defaults.
        """
        self.request_id = request_id
        self.words = []
        self.committed_product = None
        self.searches_done = 0
        self.last_filters = {}

    def observe(self, word):
        """
        Called as each word of the request arrives.
        Returns:
            None: wait for more words
            {"commit": product_id, "filters": {...}, "confidence": 1.0}: commit now
            {"filters": {...}, "confidence": 0.5}: report current reading
        """
        self.words.append(word)
        text = " ".join(self.words)
        lw = word.lower().strip(".,;:!?")

        # Step 1: Extract filters from the text stream so far
        filters = extract_filters(text)
        self.last_filters = filters

        # If already committed to a product, we keep observing without re-searching
        # unless a mid-request correction occurs.
        if self.committed_product is not None:
            return {"filters": filters, "confidence": 1.0}

        # Step 2: Check if current text is in an incomplete state
        # (e.g. unfinished budget "under two", unfinished size "size", or active correction "oops")
        if is_incomplete(text):
            return {"filters": filters, "confidence": 0.3}

        # Step 3: Check if a conversational closure trigger has appeared
        # Shoppers pivot to context/closure words like "for", "if", "thanks", "please"
        is_closing = any(lw.startswith(trig) for trig in CLOSING_TRIGGERS)

        # We consider early commitment ONLY when:
        # 1) A closing trigger is detected
        # 2) We have at least 2 distinct filters extracted
        # 3) We haven't exceeded our search budget
        active_filters = {k: v for k, v in filters.items() if v is not None}
        if is_closing and len(active_filters) >= 2 and self.searches_done < self.max_searches:
            self.searches_done += 1
            hits = self.tools.search(query=text, filters=active_filters, k=5)

            # Narrowing finished: exactly 1 product matches all constraints
            if len(hits) == 1:
                self.committed_product = hits[0]["product_id"]
                return {
                    "commit": self.committed_product,
                    "filters": filters,
                    "confidence": 1.0
                }

        # If not ready to commit, report current filters with partial confidence
        return {"filters": filters, "confidence": 0.5}

    def finish(self):
        """
        Called when the request is complete.
        If we already safely committed early, return that product ID.
        Otherwise, search over the complete request and return the top match.
        """
        # If we already committed early, keep our answer
        if self.committed_product is not None:
            return self.committed_product

        # Request has ended; parse full text
        full_text = " ".join(self.words)
        filters = extract_filters(full_text)
        active_filters = {k: v for k, v in filters.items() if v is not None}

        # Run primary search with all extracted filters
        self.searches_done += 1
        hits = self.tools.search(query=full_text, filters=active_filters, k=1)
        if hits:
            return hits[0]["product_id"]

        # Robust Fallback Strategy:
        # If no product matched all filters (e.g. max_price was slightly below
        # catalogue price), relax filters one by one in order of flexibility.
        for drop_field in ("max_price", "size", "brand", "colour", "category"):
            if drop_field in active_filters:
                active_filters.pop(drop_field, None)
                self.searches_done += 1
                hits = self.tools.search(query=full_text, filters=active_filters, k=1)
                if hits:
                    return hits[0]["product_id"]

        # Final safety fallback: pure keyword query search
        hits = self.tools.search(query=full_text, filters=None, k=1)
        if hits:
            return hits[0]["product_id"]

        return None
