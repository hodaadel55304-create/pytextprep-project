"""Edge cases 1 and 2: every public function, empty and non-str input."""

import unittest

from pytextprep import (
    expand_contractions,
    lemmatize,
    lowercase,
    normalize_arabic,
    normalize_repeating_chars,
    normalize_whitespace,
    remove_emails,
    remove_mentions,
    remove_punctuation,
    remove_stopwords,
    remove_urls,
    sent_tokenize,
    word_tokenize,
    normalize_slang,
)

TEXT_FUNCTIONS = [
    lowercase, normalize_whitespace, remove_urls, remove_emails, remove_punctuation,
    normalize_repeating_chars, remove_mentions, remove_stopwords, expand_contractions,
    lemmatize, normalize_arabic,normalize_slang,
]
TOKENIZERS = [word_tokenize, sent_tokenize]


class TestEmptyString(unittest.TestCase):
    """Edge case 1."""

    def test_text_functions_return_empty_string(self):
        for func in TEXT_FUNCTIONS:
            with self.subTest(func=func.__name__):
                self.assertEqual(func(""), "")

    def test_tokenizers_return_empty_list(self):
        for func in TOKENIZERS:
            with self.subTest(func=func.__name__):
                self.assertEqual(func(""), [])


class TestNonStrInput(unittest.TestCase):
    """Edge case 2."""

    def test_type_error_names_the_received_type(self):
        for func in TEXT_FUNCTIONS + TOKENIZERS:
            for bad, name in ((None, "NoneType"), (42, "int")):
                with self.subTest(func=func.__name__, bad=bad):
                    with self.assertRaises(TypeError) as ctx:
                        func(bad)
                    self.assertEqual(str(ctx.exception), f"expected str, got {name}")


class TestNoMutation(unittest.TestCase):
    def test_same_input_same_output(self):
        for func in TEXT_FUNCTIONS:
            with self.subTest(func=func.__name__):
                self.assertEqual(func("  Hello, World! 😊 "), func("  Hello, World! 😊 "))


if __name__ == "__main__":
    unittest.main()