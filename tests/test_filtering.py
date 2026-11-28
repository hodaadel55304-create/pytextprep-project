"""Tests for pytextprep/steps/filtering.py."""

import unittest

from pytextprep import expand_contractions, remove_stopwords
from pytextprep.steps.filtering import CONTRACTIONS, STOPWORDS


class TestResources(unittest.TestCase):
    def test_stopword_list_size(self):
        self.assertGreaterEqual(len(STOPWORDS), 120)

    def test_contraction_table_size(self):
        self.assertGreaterEqual(len(CONTRACTIONS), 40)

    def test_words_needed_by_pipeline_example(self):
        for word in ("i", "do", "now"):
            self.assertIn(word, STOPWORDS)
        for word in ("like", "right", "visit"):
            self.assertNotIn(word, STOPWORDS)

    def test_negations_are_not_stopwords(self):
        for word in ("not", "no", "nor"):
            self.assertNotIn(word, STOPWORDS)


class TestRemoveStopwords(unittest.TestCase):
    def test_example(self):
        self.assertEqual(remove_stopwords("This is not a good movie"), "not good movie")

    def test_edge_9_case_insensitive(self):
        self.assertEqual(remove_stopwords("THE end"), "end")

    def test_keeps_original_case_of_kept_words(self):
        self.assertEqual(remove_stopwords("The Big Dog"), "Big Dog")

    def test_custom_words(self):
        self.assertEqual(
            remove_stopwords("This is not a good movie", custom_words=["movie"]),
            "not good",
        )

    def test_extra_only(self):
        self.assertEqual(
            remove_stopwords("This is not a good movie", custom_words=["movie"], extra_only=True),
            "This is not a good",
        )

    def test_negations_always_kept(self):
        self.assertEqual(remove_stopwords("no way", custom_words=["no"]), "no way")
        self.assertEqual(remove_stopwords("not good", custom_words=["not"]), "not good")

    def test_custom_words_not_modified(self):
        custom = ["Movie"]
        remove_stopwords("a movie", custom_words=custom)
        self.assertEqual(custom, ["Movie"])


class TestExpandContractions(unittest.TestCase):
    def test_example(self):
        self.assertEqual(expand_contractions("Don't worry, I'm here"), "Do not worry, I am here")

    def test_cannot_and_will_not(self):
        self.assertEqual(expand_contractions("can't"), "cannot")
        self.assertEqual(expand_contractions("won't"), "will not")

    def test_edge_8_curly_apostrophe(self):
        self.assertEqual(expand_contractions("They’re here"), "They are here")

    def test_unknown_word_unchanged(self):
        self.assertEqual(expand_contractions("John's book"), "John's book")

    def test_keeps_capital_of_first_letter(self):
        self.assertEqual(expand_contractions("Isn't it"), "Is not it")


if __name__ == "__main__":
    unittest.main()