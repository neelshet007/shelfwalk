# Starter Kit Analysis & Architectural Notes (ShelfWalk)

This document details the analysis of the Techfest AgentX Challenge 1 starter kit (`evaluate.py`, `search.py`, `catalogue.csv`, `dev.jsonl`) conducted prior to code implementation.

---

## 1. `evaluate.py` Analysis

### Required Submission Interface
The harness loads the agent specified by `--agent <path>[:ClassName]` (defaulting to a class named `Agent`).

The agent must be a class implementing 4 methods:
1. `__init__(self, tools)`
   - Called once per evaluation run.
   - `tools` provides:
     - `tools.search(query="", filters=None, k=10)`: executes search against `catalogue.csv` and increments `tools.searches` count.
     - `tools.record_search(n=1)`: records searches made via external search services.
2. `start(self, request_id)`
   - Called at the start of each request with the string request ID (e.g. `"dev-0001"`).
   - Agent must reset all per-request state.
3. `observe(self, word)`
   - Called sequentially as each word arrives.
   - Returns:
     - `None`: wait for more words.
     - Dict `{"commit": "P0063"}`: display product `P0063` to the shopper immediately.
     - Optional keys: `{"filters": {...}, "confidence": 0.8}` (used by evaluate.py to score filter accuracy).
4. `finish(self)`
   - Called when the request stream ends.
   - Returns final `product_id` string, or `None` to keep the last committed product.

### Retraction of Commits
- **Can a commit be retracted?**
  Technically, an agent can commit again to a different product later.
  **However, commits cannot be retracted without fatal penalty**:
  In `evaluate.py`:
  ```python
  wrong = sum(1 for _, c in commits if c != target)
  early = n - first_right if correct and not wrong and first_right else 0
  score = (0.4 + 0.6 * early / n if correct else 0) - 1.0 * wrong - 0.02 * min(wasted, 10)
  ```
  Every commit to a product other than `target` increments `wrong`.
  If `wrong > 0`:
  - `early` is forced to **0** (all words saved bonus is lost).
  - Score is docked **1.0 point per wrong commit** (equivalent to -100 points on the final 100-point scale).
  Therefore, **wrong commits must strictly be ZERO**.

### Computation of Metrics
- **Earliness**:
  `early = n - first_right` words saved, if `correct` and `wrong == 0`, else `0`.
  `early_share = early / n`.
- **Wrong Commits**:
  Count of all commits where the committed product differs from `target`.
- **Wasted Searches**:
  `wasted = max(0, searches - 1)`. At most 10 wasted searches per request are penalized.
- **Score (Per Request, averaged & multiplied by 100)**:
  `score = (0.4 + 0.6 * (early / n) if correct else 0) - 1.0 * wrong - 0.02 * min(wasted, 10)`.

### Output Format
- Stdout table showing:
  - Agent name and dataset path
  - Accuracy (with baseline comparison and warning if below baseline)
  - Wrong commits and affected request count
  - Earliness words and percentage (compared to oracle best possible)
  - Searches per request and wasted searches
  - Per-word latency (mean and p95 ms/word)
  - Final SCORE (multiplied by 100)
  - Performance breakdown by tag (`plain`, `correction`, `late_constraint`, `code_mixed`)
  - Filter accuracy at the last word
- Optional `--log <file>` writes JSON lines with detailed per-request records.

### How BaselineAgent Works
1. `__init__`: Reads `catalogue.csv` once. Builds exact vocabulary sets for `category`, `colour`, and `brand`, and size dictionary.
2. `start`: Clears `self.words = []`.
3. `observe`: Appends `word`, returns `None` (never commits early, earning 0 earliness).
4. `finish`:
   - Matches vocabulary in text; takes the last match.
   - Parses regex for sizes: `\b(?:size|uk|waist)\s+([a-z0-9]+)\b`.
   - Parses regex for budget: `\b(?:under|below|less than|within|max|up to|budget)\s+(?:rs\.?\s*|₹)?([\d,]+)\b`.
   - Executes search with sequential relaxation fallback: drops `None`, `max_price`, `size`, `brand`, `colour`, `category` until `tools.search` returns hits.
   - Results on `dev.jsonl`: Accuracy: 52.7%, Earliness: 0%, Searches/req: 1.53, Score: 20.0.

---

## 2. `search.py` Analysis

### Signature
```python
def search(query="", filters=None, k=10)
```

### Return Value
A list of up to `k` product dictionaries from `catalogue.csv`, each containing:
`product_id`, `title`, `brand`, `category`, `colour`, `size`, `price`, `description`, and `score` (int, keyword overlap count).

### How Filters are Matched
- Valid filter keys: `category`, `colour`, `size`, `brand`, `max_price`, `min_price`.
  Any unexpected key raises `ValueError`.
- `category`, `colour`, `size`, `brand`: Exact, case-insensitive string equality against catalogue row.
- `max_price`: `row["price"] <= filters["max_price"]`.
- `min_price`: `row["price"] >= filters["min_price"]`.
- Candidate Ranking:
  - Ranked by `-len(query_tokens & product_tokens)` (most keyword overlap first).
  - Ties broken by `price` ascending (cheaper product first).

---

## 3. Catalogue Analysis

### Catalogue Columns
`['product_id', 'title', 'brand', 'category', 'colour', 'size', 'price', 'description']`

### 10 Sample Rows
1. `P0001`: Strydo Drift Running Shoes, Green | Brand: Strydo | Cat: running shoes | Col: green | Size: 7 | Price: 5599
2. `P0002`: Strydo Drift Running Shoes, Green | Brand: Strydo | Cat: running shoes | Col: green | Size: 8 | Price: 5599
3. `P0003`: Strydo Drift Running Shoes, Green | Brand: Strydo | Cat: running shoes | Col: green | Size: 9 | Price: 5599
4. `P0004`: Strydo Drift Running Shoes, Green | Brand: Strydo | Cat: running shoes | Col: green | Size: 10 | Price: 5599
5. `P0005`: Strydo Surge 5 Running Shoes, Navy | Brand: Strydo | Cat: running shoes | Col: navy | Size: 7 | Price: 7599
6. `P0006`: Strydo Surge 5 Running Shoes, Navy | Brand: Strydo | Cat: running shoes | Col: navy | Size: 8 | Price: 7599
7. `P0007`: Strydo Surge 5 Running Shoes, Navy | Brand: Strydo | Cat: running shoes | Col: navy | Size: 9 | Price: 7599
8. `P0008`: Strydo Surge 5 Running Shoes, Navy | Brand: Strydo | Cat: running shoes | Col: navy | Size: 10 | Price: 7599
9. `P0009`: Strydo Surge 5 Running Shoes, Navy | Brand: Strydo | Cat: running shoes | Col: navy | Size: 11 | Price: 7599
10. `P0010`: Kudova Tempo 5 Running Shoes, Blue | Brand: Kudova | Cat: running shoes | Col: blue | Size: 6 | Price: 4499

### Unique Values
- **Category (16)**: `['backpacks', 'caps', 'dresses', 'headphones', 'hoodies', 'jackets', 'jeans', 'kurtas', 'running shoes', 'sandals', 'shirts', 'sneakers', 't-shirts', 'track pants', 'wallets', 'watches']`
- **Colour (16)**: `['beige', 'black', 'blue', 'brown', 'gold', 'green', 'grey', 'maroon', 'navy', 'olive', 'pink', 'red', 'silver', 'tan', 'white', 'yellow']`
- **Brand (18)**: `['Audora', 'Carrafel', 'Horavo', 'Kesar Loom', 'Kudova', 'Ledgerly', 'Loomsy', 'Mehrin', 'Northweft', 'Pacevo', 'Packwise', 'Sonquil', 'Strydo', 'Tanaro', 'Tikkra', 'Urbanyx', 'Wavlo', 'Zentrail']`
- **Size (18)**: `['', '10', '11', '28', '30', '32', '34', '36', '6', '7', '8', '9', 'L', 'M', 'S', 'XL', 'XS', 'XXL']`
  *(Note: Accessories like backpacks, watches, caps, wallets, headphones have empty string size `''`).*

---

## 4. 20 Varied `dev.jsonl` Entries

### Mid-Request Corrections
1. `dev-0003` (Target: P0553, Earliest: 9):
   *"show me maroon size M, oops, XS Tanaro kurta max 1500 for a wedding"*
   Filters: `{'category': 'kurtas', 'colour': 'maroon', 'size': 'XS', 'brand': 'Tanaro', 'max_price': 1500}`
2. `dev-0017` (Target: P0650, Earliest: 17):
   *"hey, do you have any black oops, grey size M hooded sweatshirt by Urbanyx, for under 1.1k for the gym"*
   Filters: `{'category': 'hoodies', 'colour': 'grey', 'size': 'M', 'brand': 'Urbanyx', 'max_price': 1100}`
3. `dev-0031` (Target: P0168, Earliest: 17):
   *"can you find me Urbanyx slides in black size 8 UK, sorry, size 7 UK budget 700"*
   Filters: `{'category': 'sandals', 'colour': 'black', 'size': '7', 'brand': 'Urbanyx', 'max_price': 700}`
4. `dev-0034` (Target: P0789, Earliest: 17):
   *"I'm looking for jacket double XL, I mean size XL, from Urbanyx, in brown, less than 2,000 if you have it"*
   Filters: `{'category': 'jackets', 'colour': 'brown', 'size': 'XL', 'brand': 'Urbanyx', 'max_price': 2000}`
5. `dev-0037` (Target: P0963, Earliest: 12):
   *"can you find me black sorry, navy cap under 400 only Urbanyx thanks"*
   Filters: `{'category': 'caps', 'colour': 'navy', 'size': None, 'brand': 'Urbanyx', 'max_price': 400}`

### Late Constraints
6. `dev-0006` (Target: P0982, Earliest: 9):
   *"show me Sonquil headphones under 7,500, also, in blue for my brother"*
   Filters: `{'category': 'headphones', 'colour': 'blue', 'size': None, 'brand': 'Sonquil', 'max_price': 7500}`
7. `dev-0010` (Target: P0348, Earliest: 13):
   *"can you find me shirt budget 2,000, extra large, oh, and in blue"*
   Filters: `{'category': 'shirts', 'colour': 'blue', 'size': 'XL', 'brand': None, 'max_price': 2000}`
8. `dev-0012` (Target: P0040, Earliest: 8):
   *"Strydo runners size 11 UK, and in blue"*
   Filters: `{'category': 'running shoes', 'colour': 'blue', 'size': '11', 'brand': 'Strydo', 'max_price': None}`
9. `dev-0014` (Target: P0203, Earliest: 14):
   *"I need floaters in olive, budget one thousand, size 9 UK. and from Strydo please"*
   Filters: `{'category': 'sandals', 'colour': 'olive', 'size': '9', 'brand': 'Strydo', 'max_price': 1000}`
10. `dev-0018` (Target: P0280, Earliest: 8):
    *"tee XXL. and make sure it's in navy thanks"*
    Filters: `{'category': 't-shirts', 'colour': 'navy', 'size': 'XXL', 'brand': None, 'max_price': None}`

### Code-Mixed (Hindi-English)
11. `dev-0024` (Target: P0109, Earliest: 7):
    *"mujhe Loomsy green casual shoes size eight chahiye please"*
    Filters: `{'category': 'sneakers', 'colour': 'green', 'size': '8', 'brand': 'Loomsy', 'max_price': None}`
12. `dev-0048` (Target: P0389, Earliest: 11):
    *"kya aapke paas Loomsy shirt 2000 tak, in navy, size XS milega?"*
    Filters: `{'category': 'shirts', 'colour': 'navy', 'size': 'XS', 'brand': 'Loomsy', 'max_price': 2000}`
13. `dev-0068` (Target: P0732, Earliest: 11):
    *"mujhe like kaala Urbanyx jacket budget saadhe teen hazaar, M size milega?"*
    Filters: `{'category': 'jackets', 'colour': 'black', 'size': 'M', 'brand': 'Urbanyx', 'max_price': 3500}`
14. `dev-0097` (Target: P0643, Earliest: 13):
    *"mere liye Pacevo hooded sweatshirt size L, up to 1500. aur in black chahiye"*
    Filters: `{'category': 'hoodies', 'colour': 'black', 'size': 'L', 'brand': 'Pacevo', 'max_price': 1500}`
15. `dev-0103` (Target: P0515, Earliest: 5):
    *"mujhe gulabi Mehrin dress XS saadhe teen hazaar tak chahiye"*
    Filters: `{'category': 'dresses', 'colour': 'pink', 'size': 'XS', 'brand': 'Mehrin', 'max_price': 3500}`

### Number Formats & Plain Queries
16. `dev-0001` (Target: P0086, Earliest: 14):
    *"hi, I want Loomsy navy blue casual sneakers within forty five hundred, size 7 if you have it"*
    Filters: `{'category': 'sneakers', 'colour': 'navy', 'size': '7', 'brand': 'Loomsy', 'max_price': 4500}`
17. `dev-0002` (Target: P0171, Earliest: 7):
    *"show me olive Urbanyx size 6 UK slides not more than seven hundred nothing too flashy"*
    Filters: `{'category': 'sandals', 'colour': 'olive', 'size': '6', 'brand': 'Urbanyx', 'max_price': 700}`
18. `dev-0004` (Target: P0206, Earliest: 9):
    *"I need black size 9 UK floaters by Strydo less than 0.8k for the gym"*
    Filters: `{'category': 'sandals', 'colour': 'black', 'size': '9', 'brand': 'Strydo', 'max_price': 800}`
19. `dev-0005` (Target: P0511, Earliest: 16):
    *"hey, do you have any maroon Loomsy dress not more than twenty five hundred, size XS"*
    Filters: `{'category': 'dresses', 'colour': 'maroon', 'size': 'XS', 'brand': 'Loomsy', 'max_price': 2500}`
20. `dev-0007` (Target: P0678, Earliest: 6):
    *"Urbanyx olive green hooded sweatshirt small below one thousand five hundred"*
    Filters: `{'category': 'hoodies', 'colour': 'olive', 'size': 'S', 'brand': 'Urbanyx', 'max_price': 1500}`

---

## 5. Architectural Conclusions for Step 1
1. **Narrowing Principle Holds**: The complete request specifies enough constraints to isolate a single product. Candidate sets shrink monotonically as words arrive.
2. **Commit Policy**:
   - Condition 1: Candidate set size == 1.
   - Condition 2: No active incomplete slot (budget lookahead, size lookahead).
   - Condition 3: No active correction marker without replacement.
3. **Module Breakdown**:
   - `shelfwalk/lexicon.py`: canonical vocabularies and synonyms.
   - `shelfwalk/numbers.py`: parser with completeness status.
   - `shelfwalk/extractor.py`: streaming slot extraction with status flags and min/max support.
   - `shelfwalk/tracker.py`: candidate set maintenance, spread, unstated slots.
   - `shelfwalk/agent.py`: official submission Agent.
   - `run_eval.py`: evaluation runner and summary comparison.
   - `cli.py`: interactive CLI demonstrating early commitment.
