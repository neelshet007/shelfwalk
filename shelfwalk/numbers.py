"""
shelfwalk/numbers.py
--------------------
Robust number and budget parser with completion state detection.

What this file does:
1. Parses diverse budget expressions:
   - Pure digits: "2000", "700"
   - Comma formatted: "2,000", "1,500"
   - Currency symbols & words: "₹2,000", "Rs. 4000", "below 3500 rupees"
   - Multiplier suffix: "2k" -> 2000, "0.8k" -> 800, "1.5k" -> 1500, "3.7k" -> 3700
   - English compound number words: "two thousand" -> 2000, "twenty five hundred" -> 2500,
     "forty five hundred" -> 4500, "one thousand five hundred" -> 1500
   - Hindi number phrases: "do hazaar" -> 2000, "saadhe teen hazaar" -> 3500,
     "dedh hazaar" -> 1500, "paanch hazaar" -> 5000, "pandrah sau" -> 1500
2. Incomplete State Detection:
   - Dangling fragments like "two", "twenty", "forty", "saadhe" in a budget context
     are incomplete (they typically precede "thousand" or "hundred").
   - Returns a structured result: (value: int | None, is_complete: bool).

JS Equivalent Comments:
- In JS: You would return an object `{ value: 2000, isComplete: true }`.
  In Python, returning a named tuple or lightweight class `NumberResult` gives
  clean access via `.value` and `.is_complete`, while unpacking like `val, ok = parse_number(...)`.
"""

import re
from typing import NamedTuple, Optional
from shelfwalk.lexicon import NUMBER_WORDS, HINDI_NUMBERS


class NumberResult(NamedTuple):
    """
    Result of parsing a budget or number string.
    value: parsed integer value in rupees (or None if unparseable / incomplete)
    is_complete: True if the number representation has concluded,
                 False if it is a dangling partial fragment.
    """
    value: Optional[int]
    is_complete: bool


# Single number words that typically act as prefixes in prices (e.g. "two thousand")
DANGLING_NUMBER_WORDS = {
    "one", "two", "three", "four", "five", "six", "seven", "eight", "nine",
    "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen",
    "seventeen", "eighteen", "nineteen", "twenty", "thirty", "forty", "fifty",
    "sixty", "seventy", "eighty", "ninety",
    "saadhe", "dedh", "dhai", "do", "teen", "char", "chaar", "paanch", "panch"
}


def parse_number(text: str) -> NumberResult:
    """
    Parse a numeric or word-based price string.

    Returns:
        NumberResult(value=..., is_complete=...)
    """
    if not text:
        return NumberResult(value=None, is_complete=False)

    raw = text.strip().lower()

    # Strip currency signs at start
    raw = re.sub(r"^(?:rs\.?|₹|\$)\s*", "", raw)
    # Strip trailing punctuation
    raw = re.sub(r"[\.,;:!\?]+$", "", raw)
    # Strip currency words at end
    raw = re.sub(r"\s*(?:rupees|rs\.?|₹)$", "", raw)
    raw = raw.replace(",", "").strip()

    if not raw:
        return NumberResult(value=None, is_complete=False)

    # Check for dangling fragments
    # e.g. single words like "two", "forty", "saadhe" without multiplier
    tokens = raw.split()
    if len(tokens) == 1 and tokens[0] in DANGLING_NUMBER_WORDS:
        # A standalone "two" in budget context is incomplete ("two thousand" / "twenty")
        return NumberResult(value=None, is_complete=False)

    # 1. Multiplier suffix 'k' e.g. "0.8k", "2k", "1.5k"
    m_k = re.match(r"^([\d\.]+)\s*k$", raw)
    if m_k:
        try:
            val = int(float(m_k.group(1)) * 1000)
            return NumberResult(value=val, is_complete=True)
        except ValueError:
            return NumberResult(value=None, is_complete=False)

    # 2. Pure digits e.g. "2000", "700"
    if raw.isdigit():
        val = int(raw)
        # In catalogue, prices range from 350 to 8899 rupees.
        # Single digit numbers like "2" or "4" are incomplete prefixes, not prices.
        if val < 50:
            return NumberResult(value=None, is_complete=False)
        return NumberResult(value=val, is_complete=True)

    # 3. Hindi number phrases
    if "saadhe teen hazaar" in raw:
        return NumberResult(value=3500, is_complete=True)
    if "saadhe char hazaar" in raw or "saadhe chaar hazaar" in raw:
        return NumberResult(value=4500, is_complete=True)
    if "dedh hazaar" in raw:
        return NumberResult(value=1500, is_complete=True)
    if "dhai hazaar" in raw:
        return NumberResult(value=2500, is_complete=True)

    for hword, hval in [("paanch", 5000), ("panch", 5000), ("chaar", 4000), ("char", 4000),
                        ("teen", 3000), ("do", 2000), ("ek", 1000)]:
        if f"{hword} hazaar" in raw or f"{hword} hazar" in raw:
            return NumberResult(value=hval, is_complete=True)

    m_h = re.search(r"(\w+)\s+haza?ar", raw)
    if m_h and m_h.group(1) in HINDI_NUMBERS:
        return NumberResult(value=HINDI_NUMBERS[m_h.group(1)] * 1000, is_complete=True)

    m_sau = re.search(r"(\w+)\s+sau", raw)
    if m_sau and m_sau.group(1) in HINDI_NUMBERS:
        return NumberResult(value=HINDI_NUMBERS[m_sau.group(1)] * 100, is_complete=True)

    # 4. English number words
    # Tokens can be "forty five hundred", "two thousand", "twenty five hundred"
    total = 0
    current = 0
    has_multiplier = False
    matched = False

    word_tokens = raw.replace("-", " ").split()
    for w in word_tokens:
        if w in NUMBER_WORDS:
            val = NUMBER_WORDS[w]
            current += val
            matched = True
        elif w == "hundred":
            if current == 0:
                current = 1
            current *= 100
            has_multiplier = True
            matched = True
        elif w == "thousand":
            if current == 0:
                current = 1
            total += current * 1000
            current = 0
            has_multiplier = True
            matched = True
        elif w.isdigit():
            current += int(w)
            matched = True

    total += current

    if matched and total > 0:
        # If the number is small and has no multiplier ("forty five", "two"), it's incomplete
        if total < 100 and not has_multiplier:
            return NumberResult(value=None, is_complete=False)
        return NumberResult(value=total, is_complete=True)

    return NumberResult(value=None, is_complete=False)
