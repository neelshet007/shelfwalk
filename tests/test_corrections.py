"""
tests/test_corrections.py
-------------------------
Unit tests for shelfwalk.corrections.CorrectionStateMachine
using REAL patterns from dev.jsonl.
"""

import unittest
from shelfwalk.corrections import CorrectionStateMachine


class TestCorrections(unittest.TestCase):

    def setUp(self):
        self.sm = CorrectionStateMachine()

    def _feed(self, text):
        words = text.split()
        status = None
        for i in range(1, len(words) + 1):
            status = self.sm.step(words[:i])
        return status

    def test_real_size_correction_dev0003(self):
        # dev-0003: "show me maroon size M, oops, XS Tanaro kurta max 1500 for a wedding"
        status = self._feed("show me maroon size M, oops, XS Tanaro kurta max 1500 for a wedding")
        slots = status["slots"]
        self.assertEqual(slots["size"], "XS")
        self.assertEqual(slots["colour"], "maroon")
        self.assertEqual(slots["brand"], "Tanaro")
        self.assertEqual(slots["category"], "kurtas")
        self.assertEqual(slots["budget_max"], 1500)
        self.assertGreaterEqual(status["corrections_count"], 1)

    def test_real_colour_correction_dev0017(self):
        # dev-0017: "hey, do you have any black oops, grey size M hooded sweatshirt by Urbanyx, for under 1.1k for the gym"
        status = self._feed("hey, do you have any black oops, grey size M hooded sweatshirt by Urbanyx, for under 1.1k for the gym")
        slots = status["slots"]
        self.assertEqual(slots["colour"], "grey")
        self.assertEqual(slots["size"], "M")
        self.assertEqual(slots["brand"], "Urbanyx")
        self.assertEqual(slots["category"], "hoodies")
        self.assertEqual(slots["budget_max"], 1100)
        self.assertGreaterEqual(status["corrections_count"], 1)

    def test_real_shoe_size_correction_dev0031(self):
        # dev-0031: "can you find me Urbanyx slides in black size 8 UK, sorry, size 7 UK budget 700"
        status = self._feed("can you find me Urbanyx slides in black size 8 UK, sorry, size 7 UK budget 700")
        slots = status["slots"]
        self.assertEqual(slots["size"], "7")
        self.assertEqual(slots["colour"], "black")
        self.assertEqual(slots["brand"], "Urbanyx")
        self.assertEqual(slots["category"], "sandals")
        self.assertEqual(slots["budget_max"], 700)
        self.assertGreaterEqual(status["corrections_count"], 1)

    def test_real_clothing_size_correction_dev0034(self):
        # dev-0034: "I'm looking for jacket double XL, I mean size XL, from Urbanyx, in brown, less than 2,000 if you have it"
        status = self._feed("I'm looking for jacket double XL, I mean size XL, from Urbanyx, in brown, less than 2,000 if you have it")
        slots = status["slots"]
        self.assertEqual(slots["size"], "XL")
        self.assertEqual(slots["colour"], "brown")
        self.assertEqual(slots["brand"], "Urbanyx")
        self.assertEqual(slots["category"], "jackets")
        self.assertEqual(slots["budget_max"], 2000)
        self.assertGreaterEqual(status["corrections_count"], 1)

    def test_real_brand_correction_dev0079(self):
        # dev-0079: "black rucksack up to 1,500, from Zentrail, sorry, from Urbanyx"
        status = self._feed("black rucksack up to 1,500, from Zentrail, sorry, from Urbanyx")
        slots = status["slots"]
        self.assertEqual(slots["brand"], "Urbanyx")
        self.assertEqual(slots["colour"], "black")
        self.assertEqual(slots["category"], "backpacks")
        self.assertEqual(slots["budget_max"], 1500)
        self.assertGreaterEqual(status["corrections_count"], 1)

    def test_real_hindi_correction_dev0130(self):
        # dev-0130: "bhaiya, dikhao Strydo hoodie in navy, nahi, in olive green, size M below 1.5k dikhao na"
        status = self._feed("bhaiya, dikhao Strydo hoodie in navy, nahi, in olive green, size M below 1.5k dikhao na")
        slots = status["slots"]
        self.assertEqual(slots["colour"], "olive")
        self.assertEqual(slots["brand"], "Strydo")
        self.assertEqual(slots["category"], "hoodies")
        self.assertEqual(slots["size"], "M")
        self.assertEqual(slots["budget_max"], 1500)
        self.assertGreaterEqual(status["corrections_count"], 1)

    def test_real_category_correction_dev0214(self):
        # dev-0214: "hi, I want navy Loomsy shirt size M, max 2,300, no, change that to dress"
        status = self._feed("hi, I want navy Loomsy shirt size M, max 2,300, no, change that to dress")
        slots = status["slots"]
        self.assertEqual(slots["category"], "dresses")
        self.assertEqual(slots["colour"], "navy")
        self.assertEqual(slots["brand"], "Loomsy")
        self.assertEqual(slots["size"], "M")
        self.assertEqual(slots["budget_max"], 2300)
        self.assertGreaterEqual(status["corrections_count"], 1)

    def test_late_constraint_addition(self):
        # Late constraint: "show me Sonquil headphones under 7,500, also, in blue for my brother"
        status = self._feed("show me Sonquil headphones under 7,500, also, in blue for my brother")
        slots = status["slots"]
        self.assertEqual(slots["brand"], "Sonquil")
        self.assertEqual(slots["category"], "headphones")
        self.assertEqual(slots["budget_max"], 7500)
        self.assertEqual(slots["colour"], "blue")
        self.assertGreaterEqual(status["late_constraints_count"], 1)


if __name__ == "__main__":
    unittest.main()
