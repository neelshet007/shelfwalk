"""
shelfwalk/corrections.py
------------------------
State machine for tracking slot revisions, mid-stream corrections, and late constraints.

What this file does:
1. Maintains a state machine that observes tokens word-by-word.
2. Identifies correction triggers:
   - "oops", "sorry", "wait", "i meant", "meant", "no wait", "actually",
     "or rather", "make that", "change that to", "nahi", "matlab"
3. When a correction trigger occurs, enters REVISING state:
   - The next recognized value of the same slot type explicitly replaces and
     overwrites the previously committed slot value.
   - For example:
     - "size M, oops, XS" -> size M is revised to XS
     - "black oops, grey" -> colour black is revised to grey
     - "from Zentrail, sorry, from Urbanyx" -> brand Zentrail is revised to Urbanyx
     - "shirt... no, change that to dress" -> category shirt is revised to dress
4. Identifies late constraint triggers:
   - "also", "and in blue", "one more thing, large" -> transitions to EXTENDING state
     and triggers a constraint re-evaluation over the catalogue.

JS Equivalent Comments:
- In JS: Similar to a Redux reducer or XState machine tracking `{ state: 'IDLE' | 'REVISING', slots: { ... } }`.
- In Python: Encapsulated cleanly in the `CorrectionStateMachine` class.
"""

from typing import Dict, Any, List, Optional, Tuple
from shelfwalk.lexicon import CORRECTION_MARKERS
from shelfwalk.extractor import extract_slots


class CorrectionStateMachine:
    """
    Finite State Machine tracking shopping slot values and revisions over time.
    States:
      - IDLE: normal stream accumulation
      - REVISING: a correction marker was observed, actively awaiting replacement value
      - EXTENDING: an addition marker was observed (late constraint incoming)
    """

    def __init__(self):
        # Current active slot values
        self.slots: Dict[str, Any] = {
            "category": None,
            "colour": None,
            "size": None,
            "brand": None,
            "budget_min": None,
            "budget_max": None
        }

        # History tracking per slot: slot_name -> list of (token_index, value)
        self.history: Dict[str, List[Tuple[int, Any]]] = {
            k: [] for k in self.slots
        }

        # State flags
        self.state: str = "IDLE"  # "IDLE", "REVISING", "EXTENDING"
        self.pending_marker: Optional[str] = None
        self.revising_tokens: int = 0
        self.corrections_count: int = 0
        self.late_constraints_count: int = 0

    def reset(self):
        """Reset state machine for a new request."""
        self.__init__()

    def step(self, words_so_far: List[str]) -> Dict[str, Any]:
        """
        Process the token stream up to the current word.
        Updates state, slots, and correction history.
        """
        if not words_so_far:
            return self.get_status()

        t = len(words_so_far)
        last_word = words_so_far[-1].lower().strip(".,;:!?")
        last_two = " ".join(words_so_far[-2:]).lower().strip(".,;:!?") if len(words_so_far) >= 2 else last_word

        # 1. Check for correction marker
        # Matches single word ("oops", "sorry", "wait") or phrase ("i meant", "make that")
        is_corr_marker = False
        marker_found = None
        for cm in CORRECTION_MARKERS:
            if last_word == cm or last_two == cm or " ".join(words_so_far).lower().endswith(cm):
                is_corr_marker = True
                marker_found = cm
                break

        if is_corr_marker:
            self.state = "REVISING"
            self.pending_marker = marker_found
            return self.get_status()

        # 2. Check for addition marker ("also", "and", "plus", "aur")
        if last_word in ("also", "and", "plus", "aur") or last_two in ("also in", "and in"):
            self.state = "EXTENDING"
            self.pending_marker = last_word
            return self.get_status()

        # 3. Extract latest slots from words seen so far
        extraction = extract_slots(words_so_far)
        new_slots = extraction["slots"]

        # Check for slot value updates
        slot_overwritten = False
        newly_added_slot = False
        for key in self.slots:
            new_val = new_slots.get(key)
            old_val = self.slots.get(key)

            if new_val is not None and new_val != old_val:
                # Value has changed or newly appeared
                if old_val is not None:
                    # A slot is being overwritten!
                    self.corrections_count += 1
                    slot_overwritten = True
                elif self.state == "EXTENDING":
                    # An unstated slot appeared after an addition trigger
                    self.late_constraints_count += 1
                    newly_added_slot = True

                # Record revision in history and update slot
                self.history[key].append((t, new_val))
                self.slots[key] = new_val

        # If in REVISING, wait until a replacement slot value actually arrives
        if self.state == "REVISING":
            if slot_overwritten:
                self.state = "IDLE"
                self.pending_marker = None
                self.revising_tokens = 0
            else:
                self.revising_tokens += 1
                if self.revising_tokens > 6:  # Safety timeout if no slot matched
                    self.state = "IDLE"
                    self.pending_marker = None
                    self.revising_tokens = 0
        elif self.state == "EXTENDING" and newly_added_slot:
            self.state = "IDLE"
            self.pending_marker = None

        return self.get_status()

    def get_status(self) -> Dict[str, Any]:
        """Return the current snapshot of slots, state, and metrics."""
        return {
            "slots": dict(self.slots),
            "state": self.state,
            "is_revising": (self.state == "REVISING"),
            "is_extending": (self.state == "EXTENDING"),
            "corrections_count": self.corrections_count,
            "late_constraints_count": self.late_constraints_count,
            "history": self.history
        }
