"""
shelfwalk/features.py
---------------------
Feature extraction for early commitment policy.

What this file does:
1. For any prefix of shopping words, computes predictive features for deciding
   whether to commit now or wait:
   - candidate_count: number of matching products in the catalogue
   - is_single_candidate: 1 if count == 1 else 0
   - slots_filled: count of non-None slots
   - has_category, has_colour, has_size, has_brand, has_budget
   - words_seen: prefix length
   - fraction_seen: words seen / total words (or estimated length)
   - has_hazards: 1 if hazard detector raised any concerns, else 0
   - hazard_count: number of active hazard reasons
   - price_ratio: max_price / min_price among current candidates
   - size_spread_count: number of distinct sizes in current candidate set
   - last_token_is_number: 1 if last token is a number or partial number
   - last_token_is_marker: 1 if last token is a correction/addition marker
   - has_closure: 1 if shopper has entered conversational closure
2. Builds training datasets from dev.jsonl with GroupKFold request IDs.

JS Equivalent Comments:
- In JS: You would produce an array of feature objects `[{ candidateCount: 1, ... }]`.
  In Python: We produce dictionaries and convert them into pandas DataFrame / numpy arrays for scikit-learn.
"""

import json
from pathlib import Path
from typing import List, Dict, Any, Tuple
import pandas as pd
from shelfwalk.extractor import extract_slots
from shelfwalk.tracker import get_candidate_summary
from shelfwalk.hazard import get_hazards, CORRECTION_AND_ADDITION_MARKERS
from shelfwalk.numbers import parse_number, DANGLING_NUMBER_WORDS
from shelfwalk.lexicon import CLOSING_TRIGGERS

FEATURE_NAMES = [
    "candidate_count",
    "is_single_candidate",
    "slots_filled",
    "has_category",
    "has_colour",
    "has_size",
    "has_brand",
    "has_budget",
    "words_seen",
    "fraction_seen",
    "has_hazards",
    "hazard_count",
    "price_ratio",
    "size_spread_count",
    "last_token_is_number",
    "last_token_is_marker",
    "has_closure"
]


def extract_prefix_features(
    words: List[str],
    slots: Dict[str, Any],
    candidate_summary: Dict[str, Any],
    total_words: int = 14,
    csm_status: Optional[Dict[str, Any]] = None
) -> Dict[str, float]:
    """
    Compute feature dictionary for the current prefix.
    """
    count = candidate_summary.get("candidate_count", 0)
    candidates = candidate_summary.get("candidates", [])

    # Slot presence
    has_cat = 1.0 if slots.get("category") else 0.0
    has_col = 1.0 if slots.get("colour") else 0.0
    has_siz = 1.0 if slots.get("size") else 0.0
    has_brd = 1.0 if slots.get("brand") else 0.0
    has_bud = 1.0 if (slots.get("budget_max") is not None or slots.get("budget_min") is not None) else 0.0
    slots_filled = has_cat + has_col + has_siz + has_brd + has_bud

    # Hazards
    hazards = get_hazards(words, slots, candidate_summary, csm_status=csm_status)
    has_haz = 1.0 if len(hazards) > 0 else 0.0

    # Price ratio and size spread
    price_ratio = 1.0
    if count > 1 and candidate_summary.get("price_spread"):
        p_min = candidate_summary["price_spread"]["min"]
        p_max = candidate_summary["price_spread"]["max"]
        if p_min > 0:
            price_ratio = float(p_max) / float(p_min)

    size_spread_count = float(len(candidate_summary.get("size_spread", [])))

    # Token types
    last_word = words[-1].lower().strip(".,;:!?") if words else ""
    is_num = 1.0 if (last_word.isdigit() or last_word in DANGLING_NUMBER_WORDS or "k" in last_word) else 0.0
    is_marker = 1.0 if last_word in CORRECTION_AND_ADDITION_MARKERS else 0.0
    has_closure = 1.0 if any(last_word.startswith(trig) for trig in CLOSING_TRIGGERS) else 0.0

    words_seen = float(len(words))
    fraction_seen = min(1.0, words_seen / float(total_words if total_words > 0 else 14))

    return {
        "candidate_count": float(count),
        "is_single_candidate": 1.0 if count == 1 else 0.0,
        "slots_filled": slots_filled,
        "has_category": has_cat,
        "has_colour": has_col,
        "has_size": has_siz,
        "has_brand": has_brd,
        "has_budget": has_bud,
        "words_seen": words_seen,
        "fraction_seen": fraction_seen,
        "has_hazards": has_haz,
        "hazard_count": float(len(hazards)),
        "price_ratio": price_ratio,
        "size_spread_count": size_spread_count,
        "last_token_is_number": is_num,
        "last_token_is_marker": is_marker,
        "has_closure": has_closure
    }


def build_prefix_dataset(jsonl_path: Path) -> Tuple[pd.DataFrame, pd.Series, pd.Series]:
    """
    Build training dataset of all prefixes across requests in dev.jsonl.
    Returns: (X_df, y_series, groups_series)
    """
    with open(jsonl_path, encoding="utf-8") as fh:
        requests = [json.loads(line) for line in fh if line.strip()]

    records = []
    labels = []
    groups = []

    from shelfwalk.corrections import CorrectionStateMachine

    for req in requests:
        words = req["words"]
        target = req["target"]
        req_id = req["id"]
        n = len(words)
        csm = CorrectionStateMachine()

        for t in range(1, n + 1):
            sub_words = words[:t]
            csm_status = csm.step(sub_words)
            slots = csm_status["slots"]
            summary = get_candidate_summary(slots, query_text=" ".join(sub_words))

            feats = extract_prefix_features(sub_words, slots, summary, total_words=n, csm_status=csm_status)

            # Label: committing here yields the final target product
            # i.e. candidates are non-empty and candidate 0 is the exact target
            cands = summary.get("candidates", [])
            label = 1 if (len(cands) >= 1 and cands[0]["product_id"] == target) else 0

            records.append(feats)
            labels.append(label)
            groups.append(req_id)

    X = pd.DataFrame(records)[FEATURE_NAMES]
    y = pd.Series(labels, name="label")
    g = pd.Series(groups, name="group")

    return X, y, g
