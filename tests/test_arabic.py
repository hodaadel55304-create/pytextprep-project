"""Tests for pytextprep/steps/arabic.py."""

import unittest

from pytextprep import normalize_arabic


class TestNormalizeArabic(unittest.TestCase):
    def test_removes_tashkeel(self):
        self.assertEqual(normalize_arabic("مُحَمَّدٌ"), "محمد")

    def test_alef_variants(self):
        self.assertEqual(normalize_arabic("أحمد"), "احمد")
        self.assertEqual(normalize_arabic("إسلام آمن"), "اسلام امن")

    def test_removes_tatweel(self):
        self.assertEqual(normalize_arabic("كبيـــر"), "كبير")

    def test_alef_maqsura_to_yaa(self):
        self.assertEqual(normalize_arabic("على"), "علي")

    def test_taa_marbuta_off_by_default(self):
        self.assertEqual(normalize_arabic("مدرسة"), "مدرسة")

    def test_taa_marbuta_on(self):
        self.assertEqual(normalize_arabic("مدرسة", taa_marbuta=True), "مدرسه")

    def test_english_unchanged(self):
        self.assertEqual(normalize_arabic("Hello"), "Hello")


if __name__ == "__main__":
    unittest.main()