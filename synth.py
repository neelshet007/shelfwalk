"""
synth.py
--------
Generates 3,000+ synthetic shopping requests grounded in catalogue.csv
in the same format and style as dev.jsonl.

Categories of synthetic data:
1. clean: Natural progressive requests with standard phrasing and closures.
2. mid_request_corrections: Contains mid-stream reversals ("wait, I meant...", "actually make that...").
3. late_constraints: Utterance introduces a late deciding filter ("also in navy", "oh and make it XL").
4. number_formats: Diverse numerical expressions ("2k", "₹2,500", "twenty five hundred", "3.5k").
5. misspellings: Frequent typos in fast typing ("snakers", "hedphones", "tshrt", "kudva", "blck").
6. code_mixed: Hindi-English code-mixed phrases ("kala", "safed", "hazaar", "se kam", "chahiye").

Evaluates the agent against all generated requests and writes results/robustness.csv.
"""

import json
import random
import csv
from pathlib import Path
from typing import List, Dict, Any, Tuple
import pandas as pd

from evaluate import run, summarise, Tools
from shelfwalk.agent import Agent
from search import load_catalogue

HERE = Path(__file__).resolve().parent
CATALOGUE_PATH = HERE / "catalogue.csv"
SYNTH_DATA_PATH = HERE / "results" / "synthetic.jsonl"
ROBUSTNESS_CSV_PATH = HERE / "results" / "robustness.csv"

random.seed(42)

# Load catalogue
df_cat = pd.read_csv(CATALOGUE_PATH)
# Convert NaN to None
CAT_ITEMS = df_cat.where(pd.notnull(df_cat), None).to_dict(orient="records")

# Templates and vocabulary
OPENERS = [
    "I want", "looking for", "show me", "can you find me", "get me",
    "I need", "I'd like", "search for", "please find", "do you have"
]

CLOSERS = [
    "for my brother", "for a wedding", "for daily use", "if available",
    "for my dad", "as a gift", "thanks", "please", "urgent", "asap",
    "nothing too flashy", "if you have it", "need it this week"
]

HINDI_OPENERS = [
    "mujhe chahiye", "bhai dikhao", "ek accha sa", "kripya dikhaye", "de do", "search karo"
]

HINDI_CLOSERS = [
    "chahiye", "milega kya", "dikhao bhai", "urgent hai", "jaldi chahiye", "for wedding"
]

COLOUR_HINDI = {
    "black": "kala", "white": "safed", "blue": "neela", "red": "laal",
    "green": "hara", "yellow": "peela", "navy": "navy blue", "grey": "grey"
}

CATEGORY_SYNONYMS = {
    "running shoes": ["running shoes", "runners", "running sneakers"],
    "sneakers": ["sneakers", "kicks", "casual sneakers"],
    "sandals": ["sandals", "slides", "floaters"],
    "t-shirts": ["t-shirt", "tee", "tshirt", "t shirts"],
    "shirts": ["shirt", "formal shirt", "shirts"],
    "jeans": ["jeans", "denim", "pants"],
    "dresses": ["dress", "frock", "one piece"],
    "kurtas": ["kurta", "kurti", "traditional kurta"],
    "hoodies": ["hoodie", "sweatshirt"],
    "jackets": ["jacket", "winter jacket"],
    "track pants": ["track pants", "joggers", "sweatpants", "trackpants"],
    "backpacks": ["backpack", "bag pack", "bagpack", "rucksack"],
    "caps": ["cap", "baseball cap", "hat"],
    "headphones": ["headphones", "headset", "earphones", "earbuds"],
    "watches": ["watch", "wrist watch", "wristwatch", "timepiece"],
    "wallets": ["wallet", "leather wallet", "pocket purse"]
}

CORRECTION_CONNECTORS = [
    ("wait, I meant", "wait, I mean"),
    ("actually, make that", "actually"),
    ("sorry, meant", "sorry, I meant"),
    ("no wait,", "wait,"),
    ("no, change that to", "rather"),
    ("oops, make it", "oops,")
]


def format_budget_number(price: int) -> str:
    """Format price into varied numerical styles."""
    style = random.choice(["k", "comma", "plain", "words", "currency"])
    if style == "k" and price >= 1000 and price % 500 == 0:
        k_val = price / 1000
        return f"{k_val:g}k"
    elif style == "comma":
        return f"{price:,}"
    elif style == "plain":
        return str(price)
    elif style == "currency":
        return f"₹{price:,}"
    elif style == "words":
        if price == 1000: return "one thousand"
        if price == 1500: return "fifteen hundred"
        if price == 2000: return "two thousand"
        if price == 2500: return "twenty five hundred"
        if price == 3000: return "three thousand"
        if price == 3500: return "thirty five hundred"
        if price == 4000: return "four thousand"
        if price == 5000: return "five thousand"
        return f"{price:,}"
    return str(price)


def generate_clean_request(item: Dict[str, Any], idx: int) -> Dict[str, Any]:
    """Generates a straightforward query targeting a specific catalogue item."""
    opener = random.choice(OPENERS)
    closer = random.choice(CLOSERS)
    cat_phrase = random.choice(CATEGORY_SYNONYMS.get(item["category"], [item["category"]]))
    
    parts = [opener]
    if item["brand"] and random.random() < 0.8:
        parts.append(f"by {item['brand']}" if random.random() < 0.5 else item["brand"])
    if item["colour"] and random.random() < 0.9:
        parts.append(f"in {item['colour']}")
    parts.append(cat_phrase)
    if item["size"] and random.random() < 0.85:
        size_prefix = "UK" if str(item["size"]).isdigit() else "size"
        parts.append(f"{size_prefix} {item['size']}")
    
    budget = int(item["price"] + random.choice([200, 500, 1000]))
    budget_str = format_budget_number(budget)
    prep = random.choice(["under", "below", "within", "max", "up to"])
    parts.append(f"{prep} {budget_str}")
    parts.append(closer)

    text = " ".join(parts)
    words = text.split()
    return {
        "id": f"syn-clean-{idx:04d}",
        "category_type": "clean",
        "text": text,
        "words": words,
        "target": item["product_id"],
        "filters": {
            "category": item["category"],
            "colour": item["colour"],
            "size": str(item["size"]) if item["size"] else None,
            "brand": item["brand"],
            "max_price": budget
        },
        "tags": ["clean"]
    }


def generate_correction_request(target_item: Dict[str, Any], idx: int) -> Dict[str, Any]:
    """Generates a request with a mid-stream correction on colour, size, or brand."""
    opener = random.choice(OPENERS)
    closer = random.choice(CLOSERS)
    cat_phrase = random.choice(CATEGORY_SYNONYMS.get(target_item["category"], [target_item["category"]]))
    
    # Pick a slot to correct: colour or size or brand
    corr_slot = random.choice(["colour", "size", "brand"])
    conn, _ = random.choice(CORRECTION_CONNECTORS)
    
    parts = [opener]
    if target_item["brand"]:
        if corr_slot == "brand":
            wrong_brand = random.choice(["Strydo", "Pacevo", "Loomsy", "Kudova"])
            if wrong_brand == target_item["brand"]: wrong_brand = "Urbanyx"
            parts.append(f"{wrong_brand}, {conn} from {target_item['brand']}")
        else:
            parts.append(target_item["brand"])

    if target_item["colour"]:
        if corr_slot == "colour":
            wrong_col = "white" if target_item["colour"] != "white" else "black"
            parts.append(f"in {wrong_col}, {conn} {target_item['colour']}")
        else:
            parts.append(f"in {target_item['colour']}")

    parts.append(cat_phrase)

    if target_item["size"]:
        if corr_slot == "size":
            wrong_size = "9" if target_item["size"] != "9" else "8"
            parts.append(f"size {wrong_size}, {conn} size {target_item['size']}")
        else:
            size_prefix = "UK" if str(target_item["size"]).isdigit() else "size"
            parts.append(f"{size_prefix} {target_item['size']}")

    budget = int(target_item["price"] + 500)
    parts.append(f"under {budget}")
    parts.append(closer)

    text = " ".join(parts)
    words = text.split()
    return {
        "id": f"syn-corr-{idx:04d}",
        "category_type": "mid_request_corrections",
        "text": text,
        "words": words,
        "target": target_item["product_id"],
        "filters": {
            "category": target_item["category"],
            "colour": target_item["colour"],
            "size": str(target_item["size"]) if target_item["size"] else None,
            "brand": target_item["brand"],
            "max_price": budget
        },
        "tags": ["correction"]
    }


def generate_late_constraint_request(target_item: Dict[str, Any], idx: int) -> Dict[str, Any]:
    """Generates a request where a late deciding constraint arrives after an addition trigger."""
    opener = random.choice(OPENERS)
    closer = random.choice(CLOSERS)
    cat_phrase = random.choice(CATEGORY_SYNONYMS.get(target_item["category"], [target_item["category"]]))
    
    parts = [opener]
    if target_item["brand"]:
        parts.append(target_item["brand"])
    parts.append(cat_phrase)
    
    if target_item["size"]:
        size_prefix = "UK" if str(target_item["size"]).isdigit() else "size"
        parts.append(f"{size_prefix} {target_item['size']}")

    budget = int(target_item["price"] + 500)
    parts.append(f"under {budget}")
    
    # Late constraint: addition of colour or brand
    connector = random.choice(["also,", "and in", "oh, and make sure it's in", "plus in"])
    if target_item["colour"]:
        parts.append(f"{connector} {target_item['colour']}")
    parts.append(closer)

    text = " ".join(parts)
    words = text.split()
    return {
        "id": f"syn-late-{idx:04d}",
        "category_type": "late_constraints",
        "text": text,
        "words": words,
        "target": target_item["product_id"],
        "filters": {
            "category": target_item["category"],
            "colour": target_item["colour"],
            "size": str(target_item["size"]) if target_item["size"] else None,
            "brand": target_item["brand"],
            "max_price": budget
        },
        "tags": ["late_constraint"]
    }


def generate_number_formats_request(target_item: Dict[str, Any], idx: int) -> Dict[str, Any]:
    """Generates a request with diverse numerical formats."""
    opener = random.choice(OPENERS)
    closer = random.choice(CLOSERS)
    cat_phrase = random.choice(CATEGORY_SYNONYMS.get(target_item["category"], [target_item["category"]]))
    
    parts = [opener]
    if target_item["brand"]: parts.append(target_item["brand"])
    if target_item["colour"]: parts.append(f"in {target_item['colour']}")
    parts.append(cat_phrase)
    
    if target_item["size"]:
        size_str = str(target_item["size"])
        size_format = random.choice(["digit", "word", "prefixed"])
        if size_str == "8" and size_format == "word": size_val = "eight"
        elif size_str == "9" and size_format == "word": size_val = "nine"
        elif size_str == "10" and size_format == "word": size_val = "ten"
        else: size_val = size_str
        parts.append(f"size {size_val}")

    budget = int(target_item["price"] + random.choice([200, 500, 1000]))
    budget_repr = format_budget_number(budget)
    prep = random.choice(["max ₹", "under rs ", "budget of ", "within ", "not more than "])
    parts.append(f"{prep}{budget_repr}")
    parts.append(closer)

    text = " ".join(parts)
    words = text.split()
    return {
        "id": f"syn-num-{idx:04d}",
        "category_type": "number_formats",
        "text": text,
        "words": words,
        "target": target_item["product_id"],
        "filters": {
            "category": target_item["category"],
            "colour": target_item["colour"],
            "size": str(target_item["size"]) if target_item["size"] else None,
            "brand": target_item["brand"],
            "max_price": budget
        },
        "tags": ["number_formats"]
    }


def generate_misspellings_request(target_item: Dict[str, Any], idx: int) -> Dict[str, Any]:
    """Generates requests containing common mobile / keyboard misspellings."""
    opener = random.choice(OPENERS)
    closer = random.choice(CLOSERS)
    
    typo_map = {
        "sneakers": "snakers", "running shoes": "runing shoes", "headphones": "hedphones",
        "t-shirts": "tshrt", "sandals": "sandls", "black": "blck", "white": "whie",
        "navy": "naavy", "size": "sice"
    }
    
    raw_cat = target_item["category"]
    cat_phrase = typo_map.get(raw_cat, raw_cat)
    
    parts = [opener]
    if target_item["brand"]: parts.append(target_item["brand"])
    col = target_item["colour"]
    if col:
        parts.append(f"in {typo_map.get(col, col)}")
    parts.append(cat_phrase)
    
    if target_item["size"]:
        parts.append(f"size {target_item['size']}")

    budget = int(target_item["price"] + 500)
    parts.append(f"under {budget}")
    parts.append(closer)

    text = " ".join(parts)
    words = text.split()
    return {
        "id": f"syn-typo-{idx:04d}",
        "category_type": "misspellings",
        "text": text,
        "words": words,
        "target": target_item["product_id"],
        "filters": {
            "category": target_item["category"],
            "colour": target_item["colour"],
            "size": str(target_item["size"]) if target_item["size"] else None,
            "brand": target_item["brand"],
            "max_price": budget
        },
        "tags": ["misspellings"]
    }


def generate_code_mixed_request(target_item: Dict[str, Any], idx: int) -> Dict[str, Any]:
    """Generates Hindi-English code-mixed shopping requests."""
    opener = random.choice(HINDI_OPENERS)
    closer = random.choice(HINDI_CLOSERS)
    cat_phrase = random.choice(CATEGORY_SYNONYMS.get(target_item["category"], [target_item["category"]]))
    
    parts = [opener]
    if target_item["brand"]: parts.append(target_item["brand"])
    
    col = target_item["colour"]
    if col and col in COLOUR_HINDI and random.random() < 0.8:
        parts.append(COLOUR_HINDI[col])
    elif col:
        parts.append(f"in {col}")
        
    parts.append(cat_phrase)
    
    if target_item["size"]:
        parts.append(f"size {target_item['size']}")

    # Hindi budget: e.g. "do hazar se kam", "₹2000 ke andar"
    budget = int(target_item["price"] + 500)
    if budget == 2000: b_str = "do hazar"
    elif budget == 2500: b_str = "dhayi hazar"
    elif budget == 3000: b_str = "teen hazar"
    elif budget == 3500: b_str = "saadhe teen hazar"
    elif budget == 4000: b_str = "chaar hazar"
    elif budget == 5000: b_str = "paanch hazar"
    else: b_str = f"{budget}"

    parts.append(f"{b_str} se kam")
    parts.append(closer)

    text = " ".join(parts)
    words = text.split()
    return {
        "id": f"syn-hindi-{idx:04d}",
        "category_type": "code_mixed",
        "text": text,
        "words": words,
        "target": target_item["product_id"],
        "filters": {
            "category": target_item["category"],
            "colour": target_item["colour"],
            "size": str(target_item["size"]) if target_item["size"] else None,
            "brand": target_item["brand"],
            "max_price": budget
        },
        "tags": ["code_mixed"]
    }


def generate_synthetic_dataset(n_total: int = 3000) -> List[Dict[str, Any]]:
    """Generates n_total synthetic shopping requests balanced across 6 categories."""
    generators = [
        ("clean", generate_clean_request),
        ("mid_request_corrections", generate_correction_request),
        ("late_constraints", generate_late_constraint_request),
        ("number_formats", generate_number_formats_request),
        ("misspellings", generate_misspellings_request),
        ("code_mixed", generate_code_mixed_request)
    ]
    
    per_cat = n_total // len(generators)
    dataset = []
    global_idx = 1
    
    for cat_name, gen_fn in generators:
        # Sample items with replacement
        sampled_items = random.choices(CAT_ITEMS, k=per_cat)
        for item in sampled_items:
            req = gen_fn(item, global_idx)
            dataset.append(req)
            global_idx += 1

    # Save to jsonl
    SYNTH_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(SYNTH_DATA_PATH, "w", encoding="utf-8") as fh:
        for r in dataset:
            fh.write(json.dumps(r) + "\n")
            
    print(f"Generated {len(dataset)} synthetic requests saved to {SYNTH_DATA_PATH}")
    return dataset


def evaluate_robustness(dataset: List[Dict[str, Any]]):
    """Evaluates Agent on synthetic dataset and generates robustness.csv."""
    print("\nRunning Agent evaluation across all synthetic categories...")
    results, _ = run(Agent, dataset)
    
    # Group results by category_type
    cat_results = {}
    for req, res in zip(dataset, results):
        cat = req["category_type"]
        if cat not in cat_results:
            cat_results[cat] = []
        cat_results[cat].append(res)

    summary_rows = []
    print("\n" + "=" * 95)
    print(f"{'Category':<26} | {'N':<5} | {'Accuracy':<9} | {'Wrong':<6} | {'Earliness':<16} | {'Score'}")
    print("-" * 95)

    for cat, res_list in cat_results.items():
        s = summarise(res_list)
        n = s["requests"]
        acc = f"{s['accuracy']*100:.1f}%"
        wrong = s["wrong_commits"]
        earliness = f"{s['early_words']:.2f} ({s['early_share']*100:.1f}%)"
        score = f"{s['score']:.1f}"
        
        summary_rows.append({
            "category": cat,
            "requests": n,
            "accuracy": acc,
            "wrong_commits": wrong,
            "early_words": f"{s['early_words']:.2f}",
            "early_share": f"{s['early_share']*100:.1f}%",
            "score": score
        })
        print(f"{cat:<26} | {n:<5} | {acc:<9} | {wrong:<6} | {earliness:<16} | {score}")

    # Total row
    s_tot = summarise(results)
    total_row = {
        "category": "ALL_CATEGORIES",
        "requests": s_tot["requests"],
        "accuracy": f"{s_tot['accuracy']*100:.1f}%",
        "wrong_commits": s_tot["wrong_commits"],
        "early_words": f"{s_tot['early_words']:.2f}",
        "early_share": f"{s_tot['early_share']*100:.1f}%",
        "score": f"{s_tot['score']:.1f}"
    }
    summary_rows.append(total_row)
    print("-" * 95)
    print(f"{'OVERALL TOTAL':<26} | {s_tot['requests']:<5} | {s_tot['accuracy']*100:.1f}%    | {s_tot['wrong_commits']:<6} | {s_tot['early_words']:.2f} ({s_tot['early_share']*100:.1f}%) | {s_tot['score']:.1f}")
    print("=" * 95)

    # Write robustness.csv
    ROBUSTNESS_CSV_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(ROBUSTNESS_CSV_PATH, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=["category", "requests", "accuracy", "wrong_commits", "early_words", "early_share", "score"])
        writer.writeheader()
        writer.writerows(summary_rows)

    print(f"\nRobustness evaluation saved to {ROBUSTNESS_CSV_PATH}")


if __name__ == "__main__":
    dataset = generate_synthetic_dataset(3000)
    evaluate_robustness(dataset)
