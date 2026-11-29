"""
filter_extractor.py
-------------------
Extracts structured shopping filters (category, colour, size, brand, max_price)
from natural language shopping queries (including English, Hindi-English code-mixed,
and queries with mid-stream corrections).

Why this file exists:
In Techfest AgentX Challenge 1 (Anticipatory Commerce), shoppers' requests arrive
one word at a time. To anticipate the shopper's intent, the agent needs to extract
the active constraints as early as possible.
When a shopper corrects themselves ("black, no wait, white"), the latest stated
attribute replaces the earlier one.

For JavaScript Developers (Jury Defense Note):
- In JS, you would use regex `.matchAll()` and Array `.map()` / `.reduce()`.
  In Python, we use `re.finditer()` and list comprehensions `[x for x in ...]`.
- In JS, object keys without values are `undefined`. In Python, they are `None`.
- In JS, dictionaries are JSON Objects `{}`. In Python, `.get(key)` safely returns
  `None` if the key is missing (like `obj?.[key] ?? null` in JS).
"""

import re

# 1. CATEGORY SYNONYMS
# Maps canonical catalogue category names to user phrases.
CATEGORY_SYNONYMS = {
    "running shoes": ["running shoes", "running sneakers", "jogging shoes", "runners", "running"],
    "sneakers": ["casual sneakers", "casual shoes", "sneakers", "kicks"],
    "sandals": ["slides", "floaters", "sandals", "slippers", "chappal", "chappals"],
    "hoodies": ["hooded sweatshirt", "hoodies", "hoodie", "sweatshirt"],
    "t-shirts": ["t-shirts", "t-shirt", "t shirts", "t shirt", "tshirts", "tshirt", "tees", "tee"],
    "shirts": ["formal shirt", "casual shirt", "shirts", "shirt"],
    "track pants": ["track pants", "trackpants", "track pant", "trackpant", "joggers", "sweatpants"],
    "backpacks": ["bag pack", "bagpack", "backpacks", "backpack", "rucksack", "bag"],
    "watches": ["wrist watch", "wristwatch", "watches", "watch", "timepiece"],
    "headphones": ["headphones", "headphone", "headset", "earphones", "earbuds"],
    "kurtas": ["kurtas", "kurta", "kurti"],
    "dresses": ["dresses", "dress", "frock"],
    "jackets": ["jackets", "jacket", "coat", "blazer"],
    "jeans": ["pair of jeans", "denims", "denim", "jeans"],
    "caps": ["caps", "cap", "hat", "hats"],
    "wallets": ["wallets", "wallet", "purse"]
}

# 2. COLOURS (Including English and Hindi / Hinglish terms)
# JS equivalent: const COLOUR_MAP = { ... };
COLOUR_MAP = {
    "navy blue": "navy", "navy": "navy",
    "olive green": "olive", "olive": "olive",
    "black": "black", "kaala": "black", "kala": "black",
    "white": "white", "safed": "white",
    "blue": "blue", "neela": "blue", "nila": "blue",
    "grey": "grey", "gray": "grey", "slaty": "grey",
    "maroon": "maroon",
    "red": "red", "laal": "red", "lal": "red",
    "beige": "beige",
    "pink": "pink", "gulabi": "pink",
    "brown": "brown", "bhura": "brown",
    "green": "green", "hara": "green",
    "yellow": "yellow", "peela": "yellow", "pila": "yellow",
    "silver": "silver", "chaandi": "silver",
    "tan": "tan",
    "gold": "gold", "golden": "gold", "sunhera": "gold"
}

# 3. CLOTHING SIZES
# JS equivalent: Object mapping string size labels to standard sizes.
CLOTHING_SIZE_MAP = {
    "extra small": "XS", "xs": "XS",
    "extra large": "XL", "xl": "XL",
    "double xl": "XXL", "double extra large": "XXL", "2xl": "XXL", "xxl": "XXL",
    "small": "S", "chhota": "S",
    "medium": "M",
    "large": "L", "bada": "L"
}

# 4. NUMBER WORDS FOR ENGLISH AND HINDI
# Used to convert "forty five hundred" -> 4500, "two thousand" -> 2000, "size nine" -> "9"
NUMBER_WORDS = {
    "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
    "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
    "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15,
    "sixteen": 16, "seventeen": 17, "eighteen": 18, "nineteen": 19,
    "twenty": 20, "thirty": 30, "forty": 40, "fifty": 50,
    "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90
}

HINDI_NUMBERS = {
    "ek": 1, "do": 2, "teen": 3, "chaar": 4, "char": 4, "paanch": 5, "panch": 5,
    "chhe": 6, "saat": 7, "aath": 8, "nau": 9, "das": 10, "gyarah": 11, "barah": 12,
    "pandrah": 15, "solah": 16, "satrah": 17, "atharah": 18, "unnees": 19, "bees": 20
}

# 5. BRANDS in catalogue
BRANDS = [
    "Audora", "Carrafel", "Horavo", "Kesar Loom", "Kudova", "Ledgerly",
    "Loomsy", "Mehrin", "Northweft", "Pacevo", "Packwise", "Sonquil",
    "Strydo", "Tanaro", "Tikkra", "Urbanyx", "Wavlo", "Zentrail"
]

# Words that indicate a correction is happening right now
CORRECTION_MARKERS = [
    "oops", "sorry", "wait", "i meant", "meant", "no wait",
    "no change that to", "change that to", "make that",
    "actually", "or rather", "rather", "nahi", "matlab", "no no"
]

# Incomplete budget indicators (if query ends with one of these, budget is incomplete)
INCOMPLETE_BUDGET_WORDS = [
    "under", "below", "less than", "within", "max", "maximum",
    "up to", "budget", "not more than", "for under", "ke andar", "se kam", "tak"
]

# Partial number words that might continue
INCOMPLETE_NUMBER_PREFIXES = [
    "one", "two", "three", "four", "five", "six", "seven", "eight", "nine",
    "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety",
    "saadhe", "dedh", "dhai", "do", "teen", "char", "paanch"
]


def parse_price_str(raw):
    """
    Convert raw price strings like '1,500', '0.8k', 'forty five hundred',
    or 'saadhe teen hazaar' into an integer rupees value.
    JS equivalent: similar to parseInt(str.replace(/,/g, '')) with word parsing.
    """
    raw = raw.strip().lower()
    # Strip currency symbols at start
    raw = re.sub(r"^(?:rs\.?|₹|\$)\s*", "", raw)
    # Strip punctuation at end
    raw = re.sub(r"[\.,;:!\?]+$", "", raw)
    # Strip currency words at end
    raw = re.sub(r"\s*(?:rupees|rs\.?|₹)$", "", raw)
    raw = raw.replace(",", "").strip()

    # Case 1: '0.8k' or '2.5k' or '2k'
    m_k = re.match(r"^([\d\.]+)\s*k$", raw)
    if m_k:
        try:
            return int(float(m_k.group(1)) * 1000)
        except ValueError:
            pass

    # Case 2: Pure integer digits like '1500'
    if raw.isdigit():
        return int(raw)

    # Case 3: Hindi number phrases like 'saadhe teen hazaar'
    if "saadhe teen hazaar" in raw:
        return 3500
    if "saadhe char hazaar" in raw or "saadhe chaar hazaar" in raw:
        return 4500
    if "dedh hazaar" in raw:
        return 1500
    if "dhai hazaar" in raw:
        return 2500
    for hword, hval in [("paanch", 5000), ("panch", 5000), ("chaar", 4000), ("char", 4000),
                        ("teen", 3000), ("do", 2000), ("ek", 1000)]:
        if f"{hword} hazaar" in raw or f"{hword} hazar" in raw:
            return hval
    m_h = re.search(r"(\w+)\s+haza?ar", raw)
    if m_h and m_h.group(1) in HINDI_NUMBERS:
        return HINDI_NUMBERS[m_h.group(1)] * 1000
    m_sau = re.search(r"(\w+)\s+sau", raw)
    if m_sau and m_sau.group(1) in HINDI_NUMBERS:
        return HINDI_NUMBERS[m_sau.group(1)] * 100

    # Case 4: English number words like 'forty five hundred' or 'two thousand'
    tokens = raw.replace("-", " ").split()
    total = 0
    current = 0
    matched = False
    for w in tokens:
        if w in NUMBER_WORDS:
            val = NUMBER_WORDS[w]
            current += val
            matched = True
        elif w == "hundred":
            if current == 0:
                current = 1
            current *= 100
            matched = True
        elif w == "thousand":
            if current == 0:
                current = 1
            total += current * 1000
            current = 0
            matched = True
        elif w.isdigit():
            current += int(w)
            matched = True
    total += current
    if matched and total > 0:
        return total
    return None


def extract_filters(text):
    """
    Extract the active filters from the query text so far.
    If multiple values are mentioned (e.g. during a mid-sentence correction like
    'black oops, grey'), the LATEST mentioned value wins.

    Returns a dict:
        {
            "category": "hoodies",
            "colour": "grey",
            "size": "M",
            "brand": "Urbanyx",
            "max_price": 1100
        }
    (Fields not present will have value None).
    """
    text_lower = text.lower()
    filters = {
        "category": None,
        "colour": None,
        "size": None,
        "brand": None,
        "max_price": None
    }

    # 1. CATEGORY:
    # Build list of all synonyms sorted by length descending so longer phrases match first
    # JS equivalent: Object.entries(CATEGORY_SYNONYMS).flatMap(...)
    all_syns = []
    for cat_name, syn_list in CATEGORY_SYNONYMS.items():
        for syn in syn_list:
            all_syns.append((syn, cat_name))
    all_syns.sort(key=lambda x: len(x[0]), reverse=True)

    cat_matches = []
    used_cat_spans = []
    for syn, cat_name in all_syns:
        pattern = rf"\b{re.escape(syn)}\b"
        for m in re.finditer(pattern, text_lower):
            span = (m.start(), m.end())
            # Skip if inside an already matched longer span (e.g. 'sneakers' inside 'running sneakers')
            if any(s[0] <= span[0] and span[1] <= s[1] for s in used_cat_spans):
                continue
            start = m.start()
            # Ensure "shirt" doesn't trigger on "t shirt" or "t-shirt"
            if syn in ("shirt", "shirts"):
                if re.search(r"\bt\s*$", text_lower[:start]):
                    continue
            if syn == "bag" and start >= 4 and text_lower[start-4:start] == "bag ":
                continue
            used_cat_spans.append(span)
            cat_matches.append((m.start(), cat_name))

    if cat_matches:
        # Sort by start position: latest mention wins (handles corrections)
        cat_matches.sort(key=lambda x: x[0])
        filters["category"] = cat_matches[-1][1]

    # 2. COLOUR:
    colour_matches = []
    # Sort colour keys by length descending so 'navy blue' matches before 'blue'
    sorted_colours = sorted(COLOUR_MAP.keys(), key=len, reverse=True)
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
        filters["colour"] = colour_matches[-1][1]

    # 3. BRAND:
    brand_matches = []
    for b in BRANDS:
        pattern = rf"\b{re.escape(b.lower())}\b"
        for m in re.finditer(pattern, text_lower):
            brand_matches.append((m.start(), b))

    if brand_matches:
        brand_matches.sort(key=lambda x: x[0])
        filters["brand"] = brand_matches[-1][1]

    # 4. SIZE:
    size_matches = []
    used_size_spans = []

    # Explicit patterns: "size X", "size: X"
    for m in re.finditer(r"\bsize\s*[:#]?\s*([a-z0-9]+)\b", text_lower):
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

    # Pattern: "X size" (e.g. "M size", "8 size")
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

    # Waist patterns: "32 waist", "waist 32"
    for m in re.finditer(r"\bwaist\s*[:#]?\s*(\d{2})\b", text_lower):
        if m.group(1) in ("28", "30", "32", "34", "36"):
            span = (m.start(), m.end())
            used_size_spans.append(span)
            size_matches.append((m.start(), m.group(1)))
    for m in re.finditer(r"\b(\d{2})\s+waist\b", text_lower):
        if m.group(1) in ("28", "30", "32", "34", "36"):
            span = (m.start(), m.end())
            used_size_spans.append(span)
            size_matches.append((m.start(), m.group(1)))

    # UK patterns: "UK 10", "10 UK"
    for m in re.finditer(r"\buk\s*[:#]?\s*(\d{1,2})\b", text_lower):
        if m.group(1) in ("6", "7", "8", "9", "10", "11"):
            span = (m.start(), m.end())
            used_size_spans.append(span)
            size_matches.append((m.start(), m.group(1)))
    for m in re.finditer(r"\b(\d{1,2})\s*uk\b", text_lower):
        if m.group(1) in ("6", "7", "8", "9", "10", "11"):
            span = (m.start(), m.end())
            used_size_spans.append(span)
            size_matches.append((m.start(), m.group(1)))

    # Hindi: "das number" -> 10
    for m in re.finditer(r"\b([a-z]+)\s+number\b", text_lower):
        w = m.group(1)
        if w in HINDI_NUMBERS:
            span = (m.start(), m.end())
            used_size_spans.append(span)
            size_matches.append((m.start(), str(HINDI_NUMBERS[w])))

    # Standalone clothing phrases like "extra large", "double xl", "small", "medium", "large"
    sorted_clothing = sorted(CLOTHING_SIZE_MAP.keys(), key=len, reverse=True)
    for c_str in sorted_clothing:
        val = CLOTHING_SIZE_MAP[c_str]
        for m in re.finditer(rf"\b{re.escape(c_str)}\b", text_lower):
            span = (m.start(), m.end())
            if any(s[0] <= span[0] and span[1] <= s[1] for s in used_size_spans):
                continue
            used_size_spans.append(span)
            size_matches.append((m.start(), val))

    # Standalone uppercase single letters XS, XL, XXL, S, M, L
    # We ensure they are NOT preceded by apostrophe like in "it's" or "i'm"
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

    # Size corrections: "actually six", "sorry, size seven"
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
        filters["size"] = size_matches[-1][1]

    # 5. MAX_PRICE (Budget):
    price_matches = []

    # Pattern A: Direct number right after trigger: "less than 1k", "within 3.7k", "under 1500"
    for m in re.finditer(r"\b(?:under|below|less\s+than|within|max(?:imum)?|up\s+to|budget|not\s+more\s+than|for\s+under|ke\s+andar)\s*[:=]?\s*(?:rs\.?\s*|₹\s*)?([\d\.]+\s*k?)\b", text_lower):
        parsed = parse_price_str(m.group(1))
        if parsed is not None and 100 <= parsed <= 15000:
            price_matches.append((m.start(), parsed))

    # Pattern B: Textual number budget phrases (e.g. "forty five hundred", "two thousand")
    budget_triggers = r"(?:under|below|less\s+than|within|max(?:imum)?|up\s+to|budget|not\s+more\s+than|for\s+under|ke\s+andar)"
    delims = r"(?:[,;\.](?:\s+|$)|(?:\s+(?:for|with|and|in|size|from|only|need|thanks|chahiye|if|please|nothing|uh|oh|also|hai|kya|dikhao|milega)\b)|$)"
    pattern = rf"\b{budget_triggers}\s*[:=]?\s*(?:rs\.?\s*|₹\s*)?([a-z0-9\.,\s]+?){delims}"

    for m in re.finditer(pattern, text_lower):
        raw_val = m.group(1).strip()
        parsed = parse_price_str(raw_val)
        if parsed is not None and 100 <= parsed <= 15000:
            price_matches.append((m.start(), parsed))

    # Pattern C: Hindi "X tak", "X se kam", "X ke andar"
    for m in re.finditer(r"([a-z0-9\.,\s]+?)\s+(?:tak|se\s+kam|ke\s+andar)\b", text_lower):
        raw_val = m.group(1).strip()
        for sub_token in ["budget", "within", "kam", "andar"]:
            if sub_token in raw_val:
                raw_val = raw_val.split(sub_token)[-1].strip()
        parsed = parse_price_str(raw_val)
        if parsed is not None and 100 <= parsed <= 15000:
            price_matches.append((m.start(), parsed))

    if price_matches:
        price_matches.sort(key=lambda x: x[0])
        filters["max_price"] = price_matches[-1][1]

    return filters


def is_incomplete(text):
    """
    Check if the text ends on an unfinished phrase where committing early
    would be risky.
    The 3 exceptions:
      (1) Corrections ("oops", "sorry", "wait", "no wait", "mean", etc.)
      (2) Incomplete values ("under", "below", "size", "under two", "twenty")
      (3) Conjunctions that precede late constraints ("and", "also", "plus")

    Returns True if the text is in an unfinished state, False otherwise.
    """
    clean = text.strip().lower()
    words = clean.split()
    if not words:
        return True

    last_word = words[-1]
    last_two = " ".join(words[-2:]) if len(words) >= 2 else last_word

    # 1. Unfinished correction marker at the end
    for cm in CORRECTION_MARKERS:
        if clean.endswith(cm):
            return True

    # 2. Unfinished budget trigger at the end (e.g. "under", "below", "within")
    for bw in INCOMPLETE_BUDGET_WORDS:
        if clean.endswith(bw):
            return True

    # 3. Unfinished number prefix at the end (e.g. "under two", "below forty")
    if last_word in INCOMPLETE_NUMBER_PREFIXES or last_two in INCOMPLETE_NUMBER_PREFIXES:
        return True

    # 4. Unfinished size trigger at the end (e.g. "size", "waist", "uk")
    # If preceded by a number (e.g. "32 waist", "10 uk", "m size"), it is complete!
    if last_word in ("size", "waist", "uk"):
        if len(words) >= 2:
            prev_word = words[-2]
            if prev_word.isdigit() or prev_word in ("xs", "s", "m", "l", "xl", "xxl"):
                pass  # "32 waist" or "m size" is complete!
            elif prev_word in NUMBER_WORDS or prev_word in HINDI_NUMBERS:
                pass  # "nine uk" or "das number" is complete!
            else:
                return True
        else:
            return True

    # 5. Connective word waiting for a late constraint (e.g. "and", "also", "with")
    if last_word in ("and", "also", "with", "or", "plus", "in", "from", "by", "of"):
        return True

    return False
