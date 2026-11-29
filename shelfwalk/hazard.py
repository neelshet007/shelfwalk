"""
shelfwalk/hazard.py
-------------------
Hazard detection layer for anticipatory shopping.

What this file does:
Evaluates whether it is unsafe to commit to a candidate product at the current word.
Returns a list of explicit hazard reasons ("do not commit yet"):
1. Last token is a correction or addition marker:
   English: wait, actually, no, I mean, instead, sorry, rather, but, also, plus, oops
   Hindi: nahi, matlab, ya phir, aur
2. Last token is a partial number or dangling operator ("under", "size", "two", "twenty", "saadhe")
3. An unstated slot could still split the current candidates into different products
4. Candidates collapsed to 1 product but a correction or late constraint is plausible next
   (e.g. utterance has not reached conversational closure or is too brief to be settled).

JS Equivalent Comments:
- In JS: You would return an array of strings: `const hazards = []; if (...) hazards.push("reason"); return hazards;`.
  In Python, we append to a list and return `hazards`.
"""

from typing import List, Dict, Any, Optional
from shelfwalk.lexicon import CLOSING_TRIGGERS
from shelfwalk.numbers import DANGLING_NUMBER_WORDS

# Markers indicating a correction or addition is currently in progress
CORRECTION_AND_ADDITION_MARKERS = {
    # English correction
    "wait", "actually", "no", "i mean", "mean", "instead", "sorry",
    "rather", "oops", "change that to", "make that", "meant",
    # English addition
    "but", "also", "plus", "and", "with",
    # Hindi markers
    "nahi", "matlab", "ya phir", "aur", "phir"
}

# Dangling operators that precede an attribute value
DANGLING_OPERATORS = {
    "under", "below", "less", "within", "max", "maximum", "up",
    "above", "over", "at", "min", "minimum", "starting",
    "size", "waist", "uk", "number", "budget", "price", "around", "approx"
}

DANGLING_PHRASES = {
    "up to", "less than", "more than", "not more than", "at least",
    "at most", "close to", "starting at", "starting from", "budget of"
}


def get_hazards(
    words: List[str],
    slots: Dict[str, Any],
    candidate_summary: Dict[str, Any],
    min_closure_words: int = 6,
    csm_status: Optional[Dict[str, Any]] = None
) -> List[str]:
    """
    Evaluate hazards for the current prefix.
    Returns a list of string reasons explaining why the agent should NOT commit yet.
    If the returned list is empty, there are no detected hazards.
    """
    hazards = []
    if not words:
        hazards.append("empty_stream")
        return hazards

    text = " ".join(words).strip().lower()
    last_word = words[-1].lower().strip(".,;:!?")
    last_two = " ".join(words[-2:]).lower().strip(".,;:!?") if len(words) >= 2 else last_word

    # -----------------------------------------------------------------------
    # HAZARD 1: Last token is a correction or addition marker / in-flight state
    # -----------------------------------------------------------------------
    if csm_status and csm_status.get("is_revising"):
        hazards.append(f"correction_in_progress: awaiting replacement after '{csm_status.get('pending_marker')}'")
    elif last_word in CORRECTION_AND_ADDITION_MARKERS or last_two in CORRECTION_AND_ADDITION_MARKERS:
        hazards.append(f"marker_in_flight: '{last_two if last_two in CORRECTION_AND_ADDITION_MARKERS else last_word}'")
    else:
        # Check if text ends on any marker substring
        for marker in CORRECTION_AND_ADDITION_MARKERS:
            if text.endswith(marker):
                hazards.append(f"marker_in_flight: '{marker}'")
                break
        # Also check if a correction trigger appeared in the recent 3 tokens
        if not hazards:
            for i in range(max(0, len(words) - 3), len(words)):
                w = words[i].lower().strip(".,;:!?")
                if w in ("sorry", "oops", "wait", "meant", "instead", "rather", "actually"):
                    hazards.append(f"marker_in_flight: '{w}' in recent context")
                    break

    # -----------------------------------------------------------------------
    # HAZARD 2: Last token is a partial number or dangling operator
    # -----------------------------------------------------------------------
    # Dangling operators (e.g. "under", "size", "waist", "up to")
    if last_word in DANGLING_OPERATORS:
        # Check if preceded by number (e.g. "32 waist" or "9 uk" is complete)
        if last_word in ("size", "waist", "uk") and len(words) >= 2:
            prev = words[-2].lower().strip(".,;:!?")
            if not (prev.isdigit() or prev in ("xs", "s", "m", "l", "xl", "xxl")):
                hazards.append(f"dangling_operator: '{last_word}'")
        else:
            hazards.append(f"dangling_operator: '{last_word}'")
    elif last_two in DANGLING_PHRASES:
        hazards.append(f"dangling_operator: '{last_two}'")
    elif last_word in ("to", "than") and len(words) >= 2:
        prev = words[-2].lower().strip(".,;:!?")
        if prev in ("up", "less", "more", "close", "equal", "down"):
            hazards.append(f"dangling_operator: '{prev} {last_word}'")

    # Dangling numbers (e.g. "two", "twenty", "forty", "saadhe")
    if last_word in DANGLING_NUMBER_WORDS or last_two in DANGLING_NUMBER_WORDS:
        hazards.append(f"partial_number: '{last_two if last_two in DANGLING_NUMBER_WORDS else last_word}'")

    # -----------------------------------------------------------------------
    # HAZARD 3: Unstated slot could still split current candidates
    # -----------------------------------------------------------------------
    cand_count = candidate_summary.get("candidate_count", 0)
    candidates = candidate_summary.get("candidates", [])

    if cand_count > 1:
        hazards.append(f"multiple_candidates: {cand_count} products match active filters")
    elif cand_count == 0:
        hazards.append("zero_candidates: no product matches active filters")

    # -----------------------------------------------------------------------
    # HAZARD 4: Candidate collapsed to 1 but correction/late constraint is plausible
    # -----------------------------------------------------------------------
    if cand_count == 1:
        # Check if shopper has entered conversational closure at the tail of the stream
        # (e.g. "for a wedding", "if you have it", "thanks", "please", "chahiye", "for my")
        tail_words = [w.lower().strip(".,;:!?") for w in words[-3:]]
        tail_text = " ".join(words[-3:]).lower()
        has_closure = (
            any(last_word.startswith(trig) for trig in CLOSING_TRIGGERS if trig != "please")
            or any(w in CLOSING_TRIGGERS for w in tail_words)
            or any(trig in tail_text for trig in ("for my", "for a", "as a", "if you", "if available", "nothing too", "need it", "thanks", "please", "urgent", "asap"))
        )

        # In dev data, queries without closure have high risk of mid-stream correction
        if len(words) < min_closure_words:
            hazards.append(f"too_early: only {len(words)} words seen, intent not settled")
        elif not has_closure:
            hazards.append("pre_closure_correction_plausible: utterance has not entered conversational closure")

    return hazards
