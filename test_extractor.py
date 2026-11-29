"""
test_extractor.py
-----------------
Unit tests for filter_extractor.py.
Verifies filter extraction for English, Hindi-English code-mixed,
corrections, incomplete values, and edge cases.
"""

import unittest
from filter_extractor import extract_filters, is_incomplete


class TestFilterExtractor(unittest.TestCase):

    def test_basic_english(self):
        query = "hi, I want Loomsy navy blue casual sneakers within forty five hundred, size 7 if you have it"
        f = extract_filters(query)
        self.assertEqual(f["brand"], "Loomsy")
        self.assertEqual(f["colour"], "navy")
        self.assertEqual(f["category"], "sneakers")
        self.assertEqual(f["size"], "7")
        self.assertEqual(f["max_price"], 4500)

    def test_synonyms(self):
        # "slides" -> sandals
        f1 = extract_filters("show me olive Urbanyx size 6 UK slides not more than seven hundred")
        self.assertEqual(f1["category"], "sandals")
        self.assertEqual(f1["colour"], "olive")
        self.assertEqual(f1["size"], "6")
        self.assertEqual(f1["brand"], "Urbanyx")
        self.assertEqual(f1["max_price"], 700)

        # "floaters" -> sandals, "0.8k" -> 800
        f2 = extract_filters("I need black size 9 UK floaters by Strydo less than 0.8k for the gym")
        self.assertEqual(f2["category"], "sandals")
        self.assertEqual(f2["colour"], "black")
        self.assertEqual(f2["size"], "9")
        self.assertEqual(f2["brand"], "Strydo")
        self.assertEqual(f2["max_price"], 800)

        # "hooded sweatshirt" -> hoodies
        f3 = extract_filters("Urbanyx olive green hooded sweatshirt small below one thousand five hundred")
        self.assertEqual(f3["category"], "hoodies")
        self.assertEqual(f3["colour"], "olive")
        self.assertEqual(f3["size"], "S")
        self.assertEqual(f3["brand"], "Urbanyx")
        self.assertEqual(f3["max_price"], 1500)

        # "pair of jeans" -> jeans, "34 waist" -> 34
        f4 = extract_filters("I need Tanaro pair of jeans up to fifteen hundred, in black, size 34")
        self.assertEqual(f4["category"], "jeans")
        self.assertEqual(f4["colour"], "black")
        self.assertEqual(f4["size"], "34")
        self.assertEqual(f4["brand"], "Tanaro")
        self.assertEqual(f4["max_price"], 1500)

    def test_corrections(self):
        # Size correction: M -> XS
        f1 = extract_filters("show me maroon size M, oops, XS Tanaro kurta max 1500")
        self.assertEqual(f1["size"], "XS")
        self.assertEqual(f1["colour"], "maroon")
        self.assertEqual(f1["brand"], "Tanaro")

        # Colour correction: black -> grey
        f2 = extract_filters("black oops, grey size M hooded sweatshirt by Urbanyx, for under 1.1k")
        self.assertEqual(f2["colour"], "grey")
        self.assertEqual(f2["size"], "M")
        self.assertEqual(f2["max_price"], 1100)

        # Brand correction: Horavo -> Tikkra
        f3 = extract_filters("Horavo, matlab Tikkra wrist watch in brown five thousand tak")
        self.assertEqual(f3["brand"], "Tikkra")
        self.assertEqual(f3["category"], "watches")
        self.assertEqual(f3["max_price"], 5000)

    def test_hindi_and_code_mixed(self):
        # Hindi numbers and terms
        f1 = extract_filters("mujhe like kaala Urbanyx jacket budget saadhe teen hazaar, M size milega?")
        self.assertEqual(f1["colour"], "black")
        self.assertEqual(f1["brand"], "Urbanyx")
        self.assertEqual(f1["category"], "jackets")
        self.assertEqual(f1["size"], "M")
        self.assertEqual(f1["max_price"], 3500)

        # "das number" -> size 10
        f2 = extract_filters("mere liye blue jogging shoes budget Rs. 4000, das number milega?")
        self.assertEqual(f2["colour"], "blue")
        self.assertEqual(f2["category"], "running shoes")
        self.assertEqual(f2["size"], "10")
        self.assertEqual(f2["max_price"], 4000)

    def test_is_incomplete(self):
        # Incomplete budget
        self.assertTrue(is_incomplete("show me shoes under"))
        self.assertTrue(is_incomplete("black running shoes under two"))
        self.assertTrue(is_incomplete("shirts below forty"))
        
        # Incomplete size
        self.assertTrue(is_incomplete("white shirt size"))
        self.assertTrue(is_incomplete("blue jeans waist"))

        # Incomplete correction
        self.assertTrue(is_incomplete("black shoes oops"))
        self.assertTrue(is_incomplete("size 8 sorry"))

        # Complete sentences
        self.assertFalse(is_incomplete("black shoes size 9 under two thousand"))
        self.assertFalse(is_incomplete("blue jeans 32 waist"))


if __name__ == "__main__":
    unittest.main()
