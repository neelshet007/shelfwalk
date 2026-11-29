"""
shelfwalk/lexicon.py
--------------------
Vocabularies and synonym mappings built from catalogue.csv and dev.jsonl.

What this file does:
1. Loads canonical categories, colours, brands, and sizes from catalogue.csv.
2. Defines comprehensive synonym maps for categories (e.g. 'runners' -> 'running shoes',
   'slides' -> 'sandals', 'sweatshirt' -> 'hoodies', 'denims' -> 'jeans').
3. Defines colour variations including British/US spelling ('grey'/'gray'), compound
   colours ('navy blue' -> 'navy', 'olive green' -> 'olive'), and Hindi colour words
   ('kaala' -> 'black', 'safed' -> 'white', 'neela' -> 'blue', etc.).
4. Defines size maps for shoe sizes (6-11), waist sizes (28-36), and clothing labels
   ('extra small' -> 'XS', 'small' -> 'S', 'medium' -> 'M', 'large' -> 'L',
    'extra large' -> 'XL', 'double xl' / '2xl' -> 'XXL').

JS Equivalent Comments:
- In JS: Object literals `const MAP = { ... }` are equivalent to Python dictionaries `{ ... }`.
- In JS: Sets `new Set([...])` are equivalent to Python sets `set(...)`.
- In JS: `Object.keys(obj)` is equivalent to `list(dict.keys())`.
"""

import csv
from pathlib import Path

# Path to catalogue.csv (in root directory)
# JS equivalent: path.resolve(__dirname, '..', 'catalogue.csv')
CATALOGUE_PATH = Path(__file__).resolve().parent.parent / "catalogue.csv"


def load_catalogue_vocab(path=CATALOGUE_PATH):
    """
    Extract unique canonical categories, colours, brands, and sizes from catalogue.csv.
    Returns: (categories_set, colours_set, brands_set, sizes_set)
    """
    categories = set()
    colours = set()
    brands = set()
    sizes = set()

    with open(path, newline="", encoding="utf-8") as fh:
        # JS equivalent: csv parsing into array of objects
        reader = csv.DictReader(fh)
        for row in reader:
            if row["category"]:
                categories.add(row["category"].strip().lower())
            if row["colour"]:
                colours.add(row["colour"].strip().lower())
            if row["brand"]:
                brands.add(row["brand"].strip())
            if row["size"]:
                sizes.add(row["size"].strip())

    return categories, colours, brands, sizes


# Load canonical sets
# JS equivalent: const [CATEGORIES, COLOURS, BRANDS, SIZES] = loadCatalogueVocab();
CANONICAL_CATEGORIES, CANONICAL_COLOURS, CANONICAL_BRANDS, CANONICAL_SIZES = load_catalogue_vocab()

# ---------------------------------------------------------------------------
# CATEGORY SYNONYMS & PLURALS
# Maps colloquial and shopping terms to the exact catalogue category name.
# ---------------------------------------------------------------------------
CATEGORY_SYNONYMS = {
    # running shoes
    "running shoes": "running shoes",
    "running shoe": "running shoes",
    "runing shoes": "running shoes",
    "runing shoe": "running shoes",
    "running sneakers": "running shoes",
    "jogging shoes": "running shoes",
    "jogging shoe": "running shoes",
    "runners": "running shoes",
    "runner": "running shoes",
    "running": "running shoes",

    # sneakers
    "casual sneakers": "sneakers",
    "casual sneaker": "sneakers",
    "casual shoes": "sneakers",
    "casual shoe": "sneakers",
    "sneakers": "sneakers",
    "sneaker": "sneakers",
    "kicks": "sneakers",
    "snakers": "sneakers",
    "sneeker": "sneakers",
    "sneekers": "sneakers",

    # sandals
    "slides": "sandals",
    "slide": "sandals",
    "floaters": "sandals",
    "floater": "sandals",
    "sandals": "sandals",
    "sandal": "sandals",
    "sandls": "sandals",
    "slippers": "sandals",
    "slipper": "sandals",
    "chappal": "sandals",
    "chappals": "sandals",

    # hoodies
    "hooded sweatshirt": "hoodies",
    "hooded sweatshirts": "hoodies",
    "hoodies": "hoodies",
    "hoodie": "hoodies",
    "sweatshirt": "hoodies",
    "sweatshirts": "hoodies",

    # t-shirts
    "t-shirts": "t-shirts",
    "t-shirt": "t-shirts",
    "t shirts": "t-shirts",
    "t shirt": "t-shirts",
    "tshirts": "t-shirts",
    "tshirt": "t-shirts",
    "tshrt": "t-shirts",
    "tees": "t-shirts",
    "tee": "t-shirts",

    # shirts
    "formal shirt": "shirts",
    "formal shirts": "shirts",
    "casual shirt": "shirts",
    "casual shirts": "shirts",
    "shirts": "shirts",
    "shirt": "shirts",

    # track pants
    "track pants": "track pants",
    "track pant": "track pants",
    "trackpants": "track pants",
    "trackpant": "track pants",
    "joggers": "track pants",
    "jogger": "track pants",
    "sweatpants": "track pants",

    # backpacks
    "bag pack": "backpacks",
    "bag packs": "backpacks",
    "bagpack": "backpacks",
    "bagpacks": "backpacks",
    "backpacks": "backpacks",
    "backpack": "backpacks",
    "rucksack": "backpacks",
    "rucksacks": "backpacks",
    "bag": "backpacks",
    "bags": "backpacks",

    # watches
    "wrist watch": "watches",
    "wrist watches": "watches",
    "wristwatch": "watches",
    "wristwatches": "watches",
    "watches": "watches",
    "watch": "watches",
    "timepiece": "watches",

    # headphones
    "headphones": "headphones",
    "headphone": "headphones",
    "hedphones": "headphones",
    "headfones": "headphones",
    "headset": "headphones",
    "headsets": "headphones",
    "earphones": "headphones",
    "earphone": "headphones",
    "earbuds": "headphones",
    "earbud": "headphones",

    # kurtas
    "kurtas": "kurtas",
    "kurta": "kurtas",
    "kurti": "kurtas",
    "kurtis": "kurtas",

    # dresses
    "dresses": "dresses",
    "dress": "dresses",
    "frock": "dresses",
    "frocks": "dresses",

    # jackets
    "jackets": "jackets",
    "jacket": "jackets",
    "coat": "jackets",
    "coats": "jackets",
    "blazer": "jackets",
    "blazers": "jackets",

    # jeans
    "pair of jeans": "jeans",
    "denims": "jeans",
    "denim": "jeans",
    "jeans": "jeans",
    "jean": "jeans",

    # caps
    "caps": "caps",
    "cap": "caps",
    "hat": "caps",
    "hats": "caps",

    # wallets
    "wallets": "wallets",
    "wallet": "wallets",
    "purse": "wallets",
    "purses": "wallets"
}

# ---------------------------------------------------------------------------
# COLOUR SYNONYMS & HINDI WORDS
# ---------------------------------------------------------------------------
COLOUR_MAP = {
    # Compounds (must be matched before single colours)
    "navy blue": "navy",
    "olive green": "olive",

    # Standard English & Typos
    "navy": "navy",
    "naavy": "navy",
    "olive": "olive",
    "black": "black",
    "blck": "black",
    "white": "white",
    "whie": "white",
    "blue": "blue",
    "bleu": "blue",
    "grey": "grey",
    "gray": "grey",
    "maroon": "maroon",
    "red": "red",
    "beige": "beige",
    "pink": "pink",
    "brown": "brown",
    "green": "green",
    "yellow": "yellow",
    "silver": "silver",
    "tan": "tan",
    "gold": "gold",
    "golden": "gold",

    # Hindi / Hinglish terms found in real queries
    "kaala": "black",
    "kala": "black",
    "safed": "white",
    "neela": "blue",
    "nila": "blue",
    "slaty": "grey",
    "laal": "red",
    "lal": "red",
    "gulabi": "pink",
    "bhura": "brown",
    "bhoora": "brown",
    "hara": "green",
    "peela": "yellow",
    "pila": "yellow",
    "chaandi": "silver",
    "chandi": "silver",
    "sunhera": "gold"
}

# ---------------------------------------------------------------------------
# SIZE MAPS (Shoe, Waist, Clothing)
# ---------------------------------------------------------------------------
CLOTHING_SIZE_MAP = {
    "extra small": "XS",
    "xs": "XS",
    "excess": "XS",
    "axes": "XS",
    "axis": "XS",
    "ax s": "XS",
    "small": "S",
    "chhota": "S",
    "medium": "M",
    "large": "L",
    "bada": "L",
    "extra large": "XL",
    "xl": "XL",
    "excel": "XL",
    "double xl": "XXL",
    "double extra large": "XXL",
    "2xl": "XXL",
    "xxl": "XXL"
}

# English number words for shoe and waist sizes
NUMBER_WORDS = {
    "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
    "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
    "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15,
    "sixteen": 16, "seventeen": 17, "eighteen": 18, "nineteen": 19,
    "twenty": 20, "thirty": 30, "forty": 40, "fifty": 50,
    "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90
}

# Hindi number words
HINDI_NUMBERS = {
    "ek": 1, "do": 2, "teen": 3, "chaar": 4, "char": 4, "paanch": 5, "panch": 5,
    "chhe": 6, "saat": 7, "aath": 8, "nau": 9, "das": 10,
    "gyarah": 11, "barah": 12, "pandrah": 15, "solah": 16,
    "satrah": 17, "atharah": 18, "unnees": 19, "bees": 20
}

# ---------------------------------------------------------------------------
# BRANDS & COMMON SPEECH PHONETICS
# ---------------------------------------------------------------------------
BRANDS = [
    "Audora", "Carrafel", "Horavo", "Kesar Loom", "Kudova", "Ledgerly",
    "Loomsy", "Mehrin", "Northweft", "Pacevo", "Packwise", "Sonquil",
    "Strydo", "Tanaro", "Tikkra", "Urbanyx", "Wavlo", "Zentrail"
]

BRAND_SYNONYMS = {
    # Tanaro
    "tanaro": "Tanaro",
    "tenero": "Tanaro",
    "tenaro": "Tanaro",
    "tanro": "Tanaro",

    # Sonquil
    "sonquil": "Sonquil",
    "songquill": "Sonquil",
    "sunquill": "Sonquil",

    # Urbanyx
    "urbanyx": "Urbanyx",
    "urbanix": "Urbanyx",

    # Strydo
    "strydo": "Strydo",
    "strido": "Strydo",

    # Loomsy
    "loomsy": "Loomsy",
    "lumsy": "Loomsy",

    # Pacevo
    "pacevo": "Pacevo",
    "pasevo": "Pacevo",

    # Zentrail
    "zentrail": "Zentrail",
    "zen trail": "Zentrail",

    # Carrafel
    "carrafel": "Carrafel",
    "carafel": "Carrafel",

    # Kudova
    "kudova": "Kudova",
    "kudowa": "Kudova",

    # Northweft
    "northweft": "Northweft",
    "north weft": "Northweft",

    # Kesar Loom
    "kesar loom": "Kesar Loom",
    "kesarloom": "Kesar Loom",
    "caesar loom": "Kesar Loom",

    # Others
    "audora": "Audora",
    "horavo": "Horavo",
    "ledgerly": "Ledgerly",
    "mehrin": "Mehrin",
    "packwise": "Packwise",
    "tikkra": "Tikkra",
    "wavlo": "Wavlo"
}

# ---------------------------------------------------------------------------
# CORRECTION MARKERS
# Words signaling the user is correcting an earlier stated attribute.
# ---------------------------------------------------------------------------
CORRECTION_MARKERS = [
    "oops", "sorry", "wait", "wet", "weight", "i meant", "meant", "no wait",
    "no change that to", "change that to", "make that",
    "actually", "or rather", "rather", "nahi", "matlab", "no no", "instead"
]

# ---------------------------------------------------------------------------
# CLOSING / COMPLETION TRIGGERS
# Signals that product attribute narrowing has concluded and user has pivoted
# to conversational context/filler.
# ---------------------------------------------------------------------------
CLOSING_TRIGGERS = (
    "for", "if", "as", "need", "nothing", "thanks", "thank",
    "please", "chahiye", "milega", "dikhao", "hai", "urgent", "asap"
)
