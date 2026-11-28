"""Tests for pytextprep/steps/tokenize.py."""

import unittest

from pytextprep import sent_tokenize, word_tokenize


class TestWordTokenize(unittest.TestCase):
    def test_example(self):
        self.assertEqual(
            word_tokenize("State-of-the-art NLP, isn't it?"),
            ["State-of-the-art", "NLP", "isn't", "it"],
        )

    def test_punctuation_dropped(self):
        self.assertEqual(word_tokenize("hello!!"), ["hello"])

    def test_curly_apostrophe_kept_inside_word(self):
        self.assertEqual(word_tokenize("don’t"), ["don’t"])

    def test_edge_hyphen_and_apostrophe_not_at_the_ends(self):
        self.assertEqual(word_tokenize("-hello- 'world'"), ["hello", "world"])


class TestSentTokenize(unittest.TestCase):
    def test_example(self):
        self.assertEqual(
            sent_tokenize("Dr. Ali paid 3.5 EGP. It was cheap!"),
            ["Dr. Ali paid 3.5 EGP.", "It was cheap!"],
        )

    def test_edge_10(self):
        self.assertEqual(
            sent_tokenize("Pi is 3.14. Use e.g. this one!"),
            ["Pi is 3.14.", "Use e.g. this one!"],
        )

    def test_question_and_exclamation(self):
        self.assertEqual(sent_tokenize("Why? Because! Ok."), ["Why?", "Because!", "Ok."])

    def test_abbreviations_do_not_split(self):
        self.assertEqual(
            sent_tokenize("Mr. Smith and Mrs. Jones left. They ran."),
            ["Mr. Smith and Mrs. Jones left.", "They ran."],
        )

    def test_single_sentence(self):
        self.assertEqual(sent_tokenize("Hello world"), ["Hello world"])


if __name__ == "__main__":
    unittest.main()