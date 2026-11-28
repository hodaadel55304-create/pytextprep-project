"""Tests for pytextprep/steps/cleaning.py (and normalize_whitespace)."""

import unittest

from pytextprep import (
    is_emoji,
    lowercase,
    normalize_repeating_chars,
    normalize_whitespace,
    remove_emails,
    remove_mentions,
    remove_punctuation,
    remove_urls,
)


class TestLowercase(unittest.TestCase):
    def test_example(self):
        self.assertEqual(lowercase("NLP Rocks"), "nlp rocks")

    def test_uses_casefold(self):
        self.assertEqual(lowercase("Straße"), "strasse")


class TestNormalizeWhitespace(unittest.TestCase):
    def test_example(self):
        self.assertEqual(normalize_whitespace("  a\t\tb\n c "), "a b c")

    def test_only_whitespace(self):
        self.assertEqual(normalize_whitespace(" \t\n "), "")


class TestRemoveUrls(unittest.TestCase):
    def test_example(self):
        self.assertEqual(remove_urls("see www.iti.gov.eg/courses, now"), "see , now")

    def test_edge_3_final_dot_is_not_part_of_url(self):
        self.assertEqual(remove_urls("go to https://a.io/x?y=1."), "go to .")

    def test_edge_4_broken_url_unchanged(self):
        self.assertEqual(remove_urls("not a url: http:/broken"), "not a url: http:/broken")

    def test_http_and_https(self):
        self.assertEqual(remove_urls("a http://x.com b https://y.com c"), "a b c")

    def test_closing_parenthesis_stays_outside(self):
        self.assertEqual(remove_urls("(see https://a.io)"), "(see )")

    def test_replace_with(self):
        self.assertEqual(remove_urls("see https://a.io now", replace_with="URL"), "see URL now")


class TestRemoveEmails(unittest.TestCase):
    def test_example(self):
        self.assertEqual(remove_emails("mail me: a.b@iti.gov.eg"), "mail me:")

    def test_edge_5(self):
        self.assertEqual(remove_emails("write to ali@iti.gov.eg today"), "write to today")

    def test_mentions_are_not_emails(self):
        self.assertEqual(remove_emails("thanks @iti_student!"), "thanks @iti_student!")

    def test_replace_with(self):
        self.assertEqual(remove_emails("a@b.com hi", replace_with="EMAIL"), "EMAIL hi")


class TestRemovePunctuation(unittest.TestCase):
    def test_example(self):
        self.assertEqual(remove_punctuation("stop-words, don't!! 😊"), "stop words dont 😊")

    def test_edge_11_apostrophes_deleted(self):
        self.assertEqual(remove_punctuation("rock'n'roll!!"), "rocknroll")

    def test_curly_apostrophe_deleted(self):
        self.assertEqual(remove_punctuation("don’t"), "dont")

    def test_keep_emojis_false(self):
        self.assertEqual(remove_punctuation("hi 😊!", keep_emojis=False), "hi")

    def test_underscore_becomes_space(self):
        self.assertEqual(remove_punctuation("a_b"), "a b")

    def test_arabic_letters_survive(self):
        self.assertEqual(remove_punctuation("اهلا، بكم!"), "اهلا بكم")


class TestIsEmoji(unittest.TestCase):
    def test_emoji(self):
        self.assertTrue(is_emoji("😊"))
        self.assertTrue(is_emoji("🔥"))

    def test_helper_characters(self):
        self.assertTrue(is_emoji("\ufe0f"))
        self.assertTrue(is_emoji("\u200d"))

    def test_not_emoji(self):
        self.assertFalse(is_emoji("a"))
        self.assertFalse(is_emoji("!"))


class TestNormalizeRepeatingChars(unittest.TestCase):
    def test_example(self):
        self.assertEqual(normalize_repeating_chars("I looove it, sooo good"), "I love it, so good")

    def test_edge_6_doubles_unchanged(self):
        self.assertEqual(normalize_repeating_chars("good book"), "good book")

    def test_edge_7_keep_two(self):
        self.assertEqual(normalize_repeating_chars("sooo", keep=2), "soo")

    def test_digits_unchanged(self):
        self.assertEqual(normalize_repeating_chars("1000"), "1000")


class TestRemoveMentions(unittest.TestCase):
    def test_example(self):
        self.assertEqual(remove_mentions("thanks @iti_student!"), "thanks !")

    def test_email_is_not_a_mention(self):
        self.assertEqual(remove_mentions("mail ali@iti.gov.eg"), "mail ali@iti.gov.eg")

    def test_several_mentions(self):
        self.assertEqual(remove_mentions("@a hi @b"), "hi")


class TestFunctionalApiExample(unittest.TestCase):
    def test_example_1(self):
        raw = "   Check out https://example.com!! I looove NLP #2026 😊...   "
        step1 = remove_urls(raw)
        self.assertEqual(step1, "Check out !! I looove NLP #2026 😊...")
        step2 = remove_punctuation(step1)
        self.assertEqual(step2, "Check out I looove NLP 2026 😊")
        self.assertEqual(normalize_repeating_chars(step2), "Check out I love NLP 2026 😊")


if __name__ == "__main__":
    unittest.main()