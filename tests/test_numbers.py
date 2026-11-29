"""
tests/test_numbers.py
---------------------
Unit tests for shelfwalk.numbers.parse_number.
Verifies parsing of digits, k suffixes, English number words,
Hindi phrases, and incomplete dangling fragments.
"""

import unittest
from shelfwalk.numbers import parse_number, NumberResult


class TestNumbers(unittest.TestCase):

    def test_pure_digits_and_commas(self):
        # Digits and commas
        res = parse_number("2000")
        self.assertEqual(res, NumberResult(value=2000, is_complete=True))

        res = parse_number("2,000")
        self.assertEqual(res, NumberResult(value=2000, is_complete=True))

        res = parse_number("₹2,000")
        self.assertEqual(res, NumberResult(value=2000, is_complete=True))

        res = parse_number("Rs. 4000")
        self.assertEqual(res, NumberResult(value=4000, is_complete=True))

        res = parse_number("3500 rupees")
        self.assertEqual(res, NumberResult(value=3500, is_complete=True))

    def test_k_multiplier(self):
        res = parse_number("2k")
        self.assertEqual(res, NumberResult(value=2000, is_complete=True))

        res = parse_number("0.8k")
        self.assertEqual(res, NumberResult(value=800, is_complete=True))

        res = parse_number("1.5k")
        self.assertEqual(res, NumberResult(value=1500, is_complete=True))

        res = parse_number("3.7k")
        self.assertEqual(res, NumberResult(value=3700, is_complete=True))

    def test_english_number_words(self):
        res = parse_number("two thousand")
        self.assertEqual(res, NumberResult(value=2000, is_complete=True))

        res = parse_number("twenty five hundred")
        self.assertEqual(res, NumberResult(value=2500, is_complete=True))

        res = parse_number("forty five hundred")
        self.assertEqual(res, NumberResult(value=4500, is_complete=True))

        res = parse_number("seven hundred")
        self.assertEqual(res, NumberResult(value=700, is_complete=True))

        res = parse_number("one thousand five hundred")
        self.assertEqual(res, NumberResult(value=1500, is_complete=True))

    def test_hindi_number_words(self):
        res = parse_number("saadhe teen hazaar")
        self.assertEqual(res, NumberResult(value=3500, is_complete=True))

        res = parse_number("dedh hazaar")
        self.assertEqual(res, NumberResult(value=1500, is_complete=True))

        res = parse_number("do hazaar")
        self.assertEqual(res, NumberResult(value=2000, is_complete=True))

        res = parse_number("pandrah sau")
        self.assertEqual(res, NumberResult(value=1500, is_complete=True))

    def test_incomplete_dangling_fragments(self):
        # Standalone dangling fragments without multipliers
        res = parse_number("two")
        self.assertEqual(res.is_complete, False)

        res = parse_number("twenty")
        self.assertEqual(res.is_complete, False)

        res = parse_number("saadhe")
        self.assertEqual(res.is_complete, False)

        res = parse_number("forty five")
        self.assertEqual(res.is_complete, False)

        res = parse_number("2")
        self.assertEqual(res.is_complete, False)


if __name__ == "__main__":
    unittest.main()
