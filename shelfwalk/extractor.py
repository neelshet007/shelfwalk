"""
shelfwalk/extractor.py
----------------------
Streaming slot extractor with completeness status tracking.

What this file does:
1. Takes the stream of words observed so far.
2. Extracts shopping slots:
   - category
   - colour
   - size
   - brand
   - budget_min (e.g. from "above / over / at least")
   - budget_max (e.g. from "under / below / less than / up to / within")
3. Tracks a "complete" boolean flag for every slot:
   - If user says "under...", budget_max is present but incomplete (complete=False).
   - If user says "under two...", budget_max is a partial fragment (complete=False).
   - If user says "size...", size is incomplete (complete=False).
   - If user says "oops...", a correction is in flight (complete=False).
   - Once the value is fully articulated, complete=True.

JS Equivalent Comments:
- In JS: You would return `{ slots: { ... }, complete: { ... }, hasIncompleteSlot: boolean }`.
  In Python, we return a dictionary with the exact same structure.
- In JS: `RegExp.test()` or `str.match()`.
  In Python: `re.search()` or `re.finditer()`.
"""

import re
from typing import Dict, Any, List
from shelfwalk.lexicon import (
    CATEGORY_SYNONYMS,
    COLOUR_MAP,
    CLOTHING_SIZE_MAP,
    NUMBER_WORDS,
    HINDI_NUMBERS,
    BRANDS,
    BRAND_SYNONYMS,
    CORRECTION_MARKERS
)
from shelfwalk.numbers import parse_number

# Triggers for maximum budget (upper bound)
MAX_BUDGET_TRIGGERS = (
    "under", "below", "less than", "within", "max", "maximum",
    "up to", "budget", "not more than", "for under", "ke andar", "se kam", "tak"
)

# Triggers for minimum budget (lower bound)
MIN_BUDGET_TRIGGERS = (
    "above", "over", "at least", "more than", "min", "minimum",
    "starting from", "from"
)


def extract_slots(words: List[str]) -> Dict[str, Any]:
    """
    Extract shopping slots and completion flags from the word stream so far.

    Parameters:
        words: List of word strings observed so far.

    Returns:
        {
            "slots": {
                "category": Optional[str],
                "colour": Optional[str],
                "size": Optional[str],
                "brand": Optional[str],
                "budget_min": Optional[int],
                "budget_max": Optional[int]
            },
            "complete": {
                "category": bool,
                "colour": bool,
                "size": bool,
                "brand": bool,
                "budget_min": bool,
                "budget_max": bool
            },
            "has_incomplete_slot": bool
        }
    """
    # Join words into string
    # JS equivalent: const text = words.join(" ");
    text = " ".join(words).strip()
    text_lower = text.lower()

    slots = {
        "category": None,
        "colour": None,
        "size": None,
        "brand": None,
        "budget_min": None,
        "budget_max": None
    }

    complete = {
        "category": True,
        "colour": True,
        "size": True,
        "brand": True,
        "budget_min": True,
        "budget_max": True
    }

    if not text:
        return {"slots": slots, "complete": complete, "has_incomplete_slot": False}

    # -----------------------------------------------------------------------
    # 1. CATEGORY EXTRACTION
    # -----------------------------------------------------------------------
    all_syns = sorted(CATEGORY_SYNONYMS.keys(), key=len, reverse=True)
    cat_matches = []
    used_cat_spans = []

    for syn in all_syns:
        pattern = rf"\b{re.escape(syn)}\b"
        for m in re.finditer(pattern, text_lower):
            span = (m.start(), m.end())
            if any(s[0] <= span[0] and span[1] <= s[1] for s in used_cat_spans):
                continue
            start = m.start()
            # Prevent "shirt" from matching "t shirt" or "t-shirt"
            if syn in ("shirt", "shirts"):
                if re.search(r"\bt\s*$", text_lower[:start]):
                    continue
            if syn == "bag" and start >= 4 and text_lower[start-4:start] == "bag ":
                continue
            used_cat_spans.append(span)
            cat_matches.append((m.start(), CATEGORY_SYNONYMS[syn]))

    if cat_matches:
        cat_matches.sort(key=lambda x: x[0])
        slots["category"] = cat_matches[-1][1]

    # -----------------------------------------------------------------------
    # 2. COLOUR EXTRACTION
    # -----------------------------------------------------------------------
    sorted_colours = sorted(COLOUR_MAP.keys(), key=len, reverse=True)
    colour_matches = []
    used_col_spans = []

    for col_str in sorted_colours:
        pattern = rf"\b{re.escape(col_str)}\b"
        for m in re.finditer(pattern, text_lower):
            span = (m.start(), m.end())
            if any(s[0] <= span[0] and span[1] <= s[1] for s in used_col_spans):
                continue
            used_col_spans.append(span)
            colour_matches.append((m.start(), COLOUR_MAP[col_str]))

    if colour_matches:
        colour_matches.sort(key=lambda x: x[0])
        slots["colour"] = colour_matches[-1][1]

    # -----------------------------------------------------------------------
    # 3. BRAND EXTRACTION
    # -----------------------------------------------------------------------
    brand_matches = []
    # Match brand synonyms and common speech mishearings
    sorted_brand_terms = sorted(BRAND_SYNONYMS.keys(), key=len, reverse=True)
    for b_term in sorted_brand_terms:
        pattern = rf"\b{re.escape(b_term)}\b"
        for m in re.finditer(pattern, text_lower):
            brand_matches.append((m.start(), BRAND_SYNONYMS[b_term]))

    if brand_matches:
        brand_matches.sort(key=lambda x: x[0])
        slots["brand"] = brand_matches[-1][1]

    # -----------------------------------------------------------------------
    # 4. SIZE EXTRACTION & COMPLETION
    # -----------------------------------------------------------------------
    size_matches = []
    used_size_spans = []

    # Check for unfinished size trigger at the end (e.g. "shoes size", "jeans waist")
    if words:
        last_word = words[-1].lower().strip(".,;:!?")
        if last_word in ("size", "waist", "uk"):
            # If not preceded by a number, it's incomplete
            if len(words) >= 2:
                prev = words[-2].lower().strip(".,;:!?")
                if not (prev.isdigit() or prev in ("xs", "s", "m", "l", "xl", "xxl") or
                        prev in NUMBER_WORDS or prev in HINDI_NUMBERS):
                    complete["size"] = False
            else:
                complete["size"] = False

    # (a) "size X", "size: X" or "sice X"
    for m in re.finditer(r"\b(?:size|sice)\s*[:#]?\s*([a-z0-9]+)\b", text_lower):
        val_str = m.group(1)
        val = None
        if val_str in ("6", "7", "8", "9", "10", "11", "28", "30", "32", "34", "36"):
            val = val_str
        elif val_str.upper() in ("XS", "S", "M", "L", "XL", "XXL"):
            val = val_str.upper()
        elif val_str in CLOTHING_SIZE_MAP:
            val = CLOTHING_SIZE_MAP[val_str]
        elif val_str in NUMBER_WORDS and str(NUMBER_WORDS[val_str]) in ("6", "7", "8", "9", "10", "11"):
            val = str(NUMBER_WORDS[val_str])
        elif val_str in HINDI_NUMBERS and str(HINDI_NUMBERS[val_str]) in ("6", "7", "8", "9", "10", "11"):
            val = str(HINDI_NUMBERS[val_str])
        if val:
            span = (m.start(), m.end())
            used_size_spans.append(span)
            size_matches.append((m.start(), val))

    # (b) "X size"
    for m in re.finditer(r"\b([a-z0-9]+)\s+size\b", text_lower):
        val_str = m.group(1)
        val = None
        if val_str in ("6", "7", "8", "9", "10", "11", "28", "30", "32", "34", "36"):
            val = val_str
        elif val_str.upper() in ("XS", "S", "M", "L", "XL", "XXL"):
            val = val_str.upper()
        elif val_str in CLOTHING_SIZE_MAP:
            val = CLOTHING_SIZE_MAP[val_str]
        if val:
            span = (m.start(), m.end())
            used_size_spans.append(span)
            size_matches.append((m.start(), val))

    # (c) Waist & UK patterns
    for m in re.finditer(r"\bwaist\s*[:#]?\s*(\d{2})\b", text_lower):
        if m.group(1) in ("28", "30", "32", "34", "36"):
            size_matches.append((m.start(), m.group(1)))
    for m in re.finditer(r"\b(\d{2})\s+waist\b", text_lower):
        if m.group(1) in ("28", "30", "32", "34", "36"):
            size_matches.append((m.start(), m.group(1)))
    for m in re.finditer(r"\buk\s*[:#]?\s*(\d{1,2})\b", text_lower):
        if m.group(1) in ("6", "7", "8", "9", "10", "11"):
            size_matches.append((m.start(), m.group(1)))
    for m in re.finditer(r"\b(\d{1,2})\s*uk\b", text_lower):
        if m.group(1) in ("6", "7", "8", "9", "10", "11"):
            size_matches.append((m.start(), m.group(1)))

    # (d) Standalone clothing sizes
    for c_str in sorted(CLOTHING_SIZE_MAP.keys(), key=len, reverse=True):
        val = CLOTHING_SIZE_MAP[c_str]
        for m in re.finditer(rf"\b{re.escape(c_str)}\b", text_lower):
            span = (m.start(), m.end())
            if any(s[0] <= span[0] and span[1] <= s[1] for s in used_size_spans):
                continue
            used_size_spans.append(span)
            size_matches.append((m.start(), val))

    # Standalone letter sizes (XS, S, M, L, XL, XXL) not preceded by apostrophe
    for m in re.finditer(r"(?<!['’\w])\b(xxl|xl|xs|s|m|l)\b", text_lower):
        start = m.start()
        if start > 0 and text[start-1] in ("'", "’"):
            continue
        val = m.group(1).upper()
        span = (m.start(), m.end())
        if any(s[0] <= span[0] and span[1] <= s[1] for s in used_size_spans):
            continue
        used_size_spans.append(span)
        size_matches.append((m.start(), val))

    # (e) Corrections: "actually six", "sorry, size seven"
    for m in re.finditer(r"(?:actually|sorry|meant)\s+([a-z0-9]+)\b", text_lower):
        w = m.group(1)
        val = None
        if w in ("6", "7", "8", "9", "10", "11", "28", "30", "32", "34", "36"):
            val = w
        elif w in NUMBER_WORDS and str(NUMBER_WORDS[w]) in ("6", "7", "8", "9", "10", "11"):
            val = str(NUMBER_WORDS[w])
        if val:
            size_matches.append((m.start(), val))

    if size_matches:
        size_matches.sort(key=lambda x: x[0])
        slots["size"] = size_matches[-1][1]
        complete["size"] = True

    # -----------------------------------------------------------------------
    # 5. BUDGET (MIN & MAX) EXTRACTION & COMPLETION
    # -----------------------------------------------------------------------
    # Check if text ends on an unfinished budget trigger
    for trig in MAX_BUDGET_TRIGGERS:
        if text_lower.endswith(trig):
            complete["budget_max"] = False
            break
    for trig in MIN_BUDGET_TRIGGERS:
        if text_lower.endswith(trig):
            complete["budget_min"] = False
            break

    # (A) BUDGET MAX: "under", "below", "less than", "within", "max", "up to", etc.
    max_triggers_regex = r"(?:under|below|less\s+than|within|max(?:imum)?|up\s+to|budget|not\s+more\s+than|for\s+under|ke\s+andar)"
    delims = r"(?:[,;\.](?:\s+|$)|(?:\s+(?:for|with|and|in|size|from|only|need|thanks|chahiye|if|please|nothing|uh|oh|also|hai|kya|dikhao|milega)\b)|$)"

    # Direct digits/k suffix right after trigger: "under 1500", "within 2k", "max 0.8k"
    for m in re.finditer(rf"\b{max_triggers_regex}\s*[:=]?\s*(?:rs\.?\s*|₹\s*)?([\d\.]+\s*k?)\b", text_lower):
        num_res = parse_number(m.group(1))
        if num_res.value is not None:
            slots["budget_max"] = num_res.value
            complete["budget_max"] = num_res.is_complete

    # Textual number phrases: "under two thousand", "within forty five hundred"
    pattern_max = rf"\b{max_triggers_regex}\s*[:=]?\s*(?:rs\.?\s*|₹\s*)?([a-z0-9\.,\s]+?){delims}"
    for m in re.finditer(pattern_max, text_lower):
        raw_val = m.group(1).strip()
        num_res = parse_number(raw_val)
        if num_res.value is not None:
            slots["budget_max"] = num_res.value
            complete["budget_max"] = num_res.is_complete
        elif not num_res.is_complete and raw_val:
            complete["budget_max"] = False

    # Hindi: "X tak", "X se kam"
    for m in re.finditer(r"([a-z0-9\.,\s]+?)\s+(?:tak|se\s+kam)\b", text_lower):
        raw_val = m.group(1).strip()
        for sub_token in ["budget", "within", "kam"]:
            if sub_token in raw_val:
                raw_val = raw_val.split(sub_token)[-1].strip()
        num_res = parse_number(raw_val)
        if num_res.value is not None:
            slots["budget_max"] = num_res.value
            complete["budget_max"] = num_res.is_complete

    # (B) BUDGET MIN: "above", "over", "at least", "more than", "starting from"
    # Ensure "more than" is not preceded by "not " (since "not more than" is budget_max!)
    min_triggers_regex = r"(?:above|over|at\s+least|(?<!not )more\s+than|min(?:imum)?|starting\s+from)"
    pattern_min = rf"\b{min_triggers_regex}\s*[:=]?\s*(?:rs\.?\s*|₹\s*)?([a-z0-9\.,\s]+?){delims}"
    for m in re.finditer(pattern_min, text_lower):
        raw_val = m.group(1).strip()
        num_res = parse_number(raw_val)
        if num_res.value is not None:
            slots["budget_min"] = num_res.value
            complete["budget_min"] = num_res.is_complete
        elif not num_res.is_complete and raw_val:
            complete["budget_min"] = False

    # -----------------------------------------------------------------------
    # 6. IN-FLIGHT CORRECTION DETECTION
    # -----------------------------------------------------------------------
    # If the text ends with a correction word, slots are currently in flux
    for cm in CORRECTION_MARKERS:
        if text_lower.endswith(cm):
            # Mark that a slot is currently in an incomplete state
            complete["category"] = False
            complete["colour"] = False
            complete["size"] = False
            complete["brand"] = False
            break

    # Determine global completeness
    has_incomplete_slot = any(not is_done for is_done in complete.values())

    return {
        "slots": slots,
        "complete": complete,
        "has_incomplete_slot": has_incomplete_slot
    }
