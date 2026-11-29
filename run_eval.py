"""
run_eval.py
-----------
Evaluation script for Phase 1.
Runs evaluate.py programmatically on dev.jsonl with shelfwalk.agent.Agent,
prints a clear summary comparison table against the baseline, and saves
structured output to results/phase1.json.

For JavaScript Developers (Jury Defense Note):
- In JS, you would use `JSON.stringify(data, null, 2)` and `fs.writeFileSync`.
  In Python, we use `json.dump(data, fh, indent=2)`.
"""

import json
from pathlib import Path
from evaluate import BaselineAgent, run, summarise, filter_accuracy
from shelfwalk.agent import Agent

HERE = Path(__file__).resolve().parent
DATA_PATH = HERE / "dev.jsonl"
RESULTS_DIR = HERE / "results"
RESULTS_FILE = RESULTS_DIR / "phase1.json"


def run_evaluation():
    # 1. Load requests
    with open(DATA_PATH, encoding="utf-8") as fh:
        requests = [json.loads(line) for line in fh if line.strip()]

    print(f"Loaded {len(requests)} requests from {DATA_PATH.name}...")

    # 2. Run Baseline Agent
    print("Evaluating BaselineAgent...")
    base_results, base_per_word = run(BaselineAgent, requests)
    base_summary = summarise(base_results)

    # 3. Run ShelfWalk Phase 1 Agent
    print("Evaluating ShelfWalk Phase 1 Agent (shelfwalk.agent.Agent)...")
    agent_results, agent_per_word = run(Agent, requests)
    agent_summary = summarise(agent_results)

    # 4. Filter accuracy
    agent_fa = filter_accuracy(agent_results)

    # 5. Print Comparison Table
    print("\n" + "=" * 80)
    print(" " * 22 + "PHASE 1 EVALUATION RESULTS SUMMARY")
    print("=" * 80)
    print(f"{'Metric':<30} | {'Baseline':<18} | {'ShelfWalk (Phase 1)':<18} | {'Difference':<12}")
    print("-" * 80)

    score_diff = agent_summary["score"] - base_summary["score"]
    acc_diff = agent_summary["accuracy"] - base_summary["accuracy"]
    early_diff = agent_summary["early_words"] - base_summary["early_words"]
    search_diff = agent_summary["searches"] - base_summary["searches"]

    print(f"{'FINAL SCORE (0-100)':<30} | {base_summary['score']:<18.2f} | {agent_summary['score']:<18.2f} | {score_diff:+12.2f}")
    print(f"{'Accuracy':<30} | {base_summary['accuracy']:<18.3f} | {agent_summary['accuracy']:<18.3f} | {acc_diff:+12.3f}")
    print(f"{'Wrong Commits':<30} | {base_summary['wrong_commits']:<18d} | {agent_summary['wrong_commits']:<18d} | {agent_summary['wrong_commits'] - base_summary['wrong_commits']:+12d}")
    print(f"{'Reqs with Wrong Commit':<30} | {base_summary['requests_with_wrong_commit']:<18d} | {agent_summary['requests_with_wrong_commit']:<18d} | {agent_summary['requests_with_wrong_commit'] - base_summary['requests_with_wrong_commit']:+12d}")
    print(f"{'Earliness (words saved)':<30} | {base_summary['early_words']:<18.2f} | {agent_summary['early_words']:<18.2f} | {early_diff:+12.2f}")
    print(f"{'Earliness Share':<30} | {base_summary['early_share']:<18.1%} | {agent_summary['early_share']:<18.1%} | {agent_summary['early_share'] - base_summary['early_share']:+12.1%}")
    print(f"{'Searches per Request':<30} | {base_summary['searches']:<18.2f} | {agent_summary['searches']:<18.2f} | {search_diff:+12.2f}")
    print(f"{'Wasted Searches':<30} | {base_summary['wasted']:<18.2f} | {agent_summary['wasted']:<18.2f} | {agent_summary['wasted'] - base_summary['wasted']:+12.2f}")
    print("=" * 80)

    # Breakdown by tag
    tags = sorted({t for r in agent_results for t in r["tags"]}) + ["plain"]
    print("\nPERFORMANCE BREAKDOWN BY TAG:")
    print(f"{'Tag':<18} | {'Count':<6} | {'Accuracy':<10} | {'Wrong':<6} | {'Earliness':<10} | {'Score':<8}")
    print("-" * 68)
    tag_breakdown = {}
    for tag in tags:
        rows = [r for r in agent_results if (tag in r["tags"]) or (tag == "plain" and not r["tags"])]
        if rows:
            t_summ = summarise(rows)
            tag_breakdown[tag] = t_summ
            print(f"{tag:<18} | {t_summ['requests']:<6d} | {t_summ['accuracy']:<10.3f} | {t_summ['wrong_commits']:<6d} | {t_summ['early_share']:<10.1%} | {t_summ['score']:<8.1f}")
    print("=" * 80)

    if agent_fa:
        print(f"\nLast-Word Filter Accuracy ({agent_fa[0]} requests):")
        for k, v in agent_fa[1].items():
            print(f"  {k:12}: {v:.2%}")

    # 6. Save structured output to results/phase1.json
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    payload = {
        "agent": "shelfwalk.agent.Agent",
        "dataset": "dev.jsonl",
        "requests_count": len(requests),
        "shelfwalk_summary": agent_summary,
        "baseline_summary": base_summary,
        "tag_breakdown": tag_breakdown,
        "filter_accuracy": agent_fa[1] if agent_fa else None,
        "detailed_results": agent_results
    }

    with open(RESULTS_FILE, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2)

    print(f"\nStructured results successfully saved to: {RESULTS_FILE}")
    return payload


if __name__ == "__main__":
    run_evaluation()
