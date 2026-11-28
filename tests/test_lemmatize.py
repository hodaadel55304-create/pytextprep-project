"""Tests for pytextprep/steps/lemmatize.py."""

import unittest

from pytextprep import lemmatize


class TestLemmatize(unittest.TestCase):
    def test_example(self):
        self.assertEqual(lemmatize("emails studies classes bus"), "email study class bus")

    def test_irregular_forms(self):
        self.assertEqual(lemmatize("children mice went"), "child mouse go")

    def test_irregular_keeps_capital(self):
        self.assertEqual(lemmatize("Children"), "Child")

    def test_es_endings(self):
        self.assertEqual(lemmatize("boxes watches wishes"), "box watch wish")

    def test_words_that_keep_their_s(self):
        self.assertEqual(lemmatize("glass status analysis"), "glass status analysis")

    def test_regular_plural_with_silent_e(self):
        self.assertEqual(lemmatize("houses images"), "house image")

    def test_pipeline_example_words(self):
        self.assertEqual(lemmatize("not like spam emails visit right"), "not like spam email visit right")


if __name__ == "__main__":
    unittest.main()