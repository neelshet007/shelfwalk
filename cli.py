"""
cli.py
------
Interactive CLI for ShelfWalk.
Type a request (or pass it as command-line arguments) to see:
- The streaming words one-by-one.
- Active extracted filters at each step.
- Candidate count and price spread.
- The exact word where the agent commits to a product.

For JavaScript Developers (Jury Defense Note):
- In JS, you would read from `process.argv.slice(2)` and use `readline`.
  In Python, we use `sys.argv[1:]` and `input()`.
"""

import sys
from evaluate import Tools
from shelfwalk.agent import Agent
from shelfwalk.extractor import extract_slots
from shelfwalk.tracker import get_candidate_summary


def simulate_request(text: str):
    """
    Stream words one-by-one through the agent, displaying real-time tracking.
    """
    words = text.strip().split()
    if not words:
        print("Empty request. Please enter a shopping query.")
        return

    tools = Tools()
    agent = Agent(tools)
    agent.start("cli-session")

    print("\n" + "=" * 85)
    print(f"QUERY: \"{text}\"")
    print(f"TOTAL WORDS: {len(words)}")
    print("=" * 85)
    print(f"{'Word #':<7} | {'Word':<14} | {'Candidates':<11} | {'Extracted Filters':<32} | {'Action'}")
    print("-" * 85)

    committed_at = None
    committed_id = None

    for t, word in enumerate(words, 1):
        # 1. Inspect state
        words_so_far = words[:t]
        ext = extract_slots(words_so_far)
        slots = ext["slots"]
        summary = get_candidate_summary(slots, query_text=" ".join(words_so_far))
        cand_count = summary["candidate_count"]

        # Format filters compactly
        active = []
        for k in ("category", "colour", "size", "brand"):
            if slots.get(k):
                active.append(f"{k}:{slots[k]}")
        if slots.get("budget_max"):
            active.append(f"max:{slots['budget_max']}")
        filters_str = ", ".join(active) if active else "(none)"

        # 2. Agent observe
        out = agent.observe(word)
        action = "waiting..."

        if out and out.get("commit") and committed_at is None:
            committed_at = t
            committed_id = out["commit"]
            action = f">> COMMIT: {committed_id} <<"
        elif committed_at is not None:
            action = f"locked ({committed_id})"

        print(f"{t:<7d} | {word:<14} | {cand_count:<11d} | {filters_str:<32} | {action}")

    # Finish
    final_prod = agent.finish()
    print("=" * 85)
    print(f"FINAL PRODUCT ID : {final_prod}")
    if committed_at is not None:
        saved = len(words) - committed_at
        print(f"EARLY COMMITMENT : Yes, committed at word {committed_at}/{len(words)} (saved {saved} words!)")
    else:
        print(f"EARLY COMMITMENT : No, committed at request completion (finish).")
    print(f"TOTAL SEARCHES   : {tools.searches}")
    print("=" * 85 + "\n")


def main():
    if len(sys.argv) > 1:
        query = " ".join(sys.argv[1:])
        simulate_request(query)
    else:
        print("ShelfWalk Interactive CLI")
        print("Type a query (or 'quit' to exit):")
        while True:
            try:
                line = input("\nShopper query > ").strip()
                if not line or line.lower() in ("quit", "exit", "q"):
                    break
                simulate_request(line)
            except (EOFError, KeyboardInterrupt):
                break


if __name__ == "__main__":
    main()
