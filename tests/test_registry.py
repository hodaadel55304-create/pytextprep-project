"""Tests for pytextprep/registry.py."""

import unittest

from pytextprep import PyTextPrepError, UnknownStepError, available_steps, register_step
from pytextprep import registry


class TestRegistry(unittest.TestCase):
    def tearDown(self):
        registry._REGISTRY.pop("_demo_step", None)

    def test_register_and_get(self):
        @register_step("_demo_step")
        def demo(text: str) -> str:
            return text.upper()

        self.assertIs(registry.get_step("_demo_step"), demo)
        self.assertEqual(demo("a"), "A")  # the function still works directly
        self.assertIn("_demo_step", available_steps())

    def test_duplicate_name_is_rejected(self):
        register_step("_demo_step")(lambda text: text)
        with self.assertRaises(PyTextPrepError):
            register_step("_demo_step")(lambda text: text)

    def test_unknown_step_suggests_close_name(self):
        with self.assertRaises(UnknownStepError) as ctx:
            registry.get_step("remove_url")
        self.assertIn("remove_urls", str(ctx.exception))

    def test_unknown_step_without_suggestion(self):
        with self.assertRaises(UnknownStepError) as ctx:
            registry.get_step("zzzzzzzz")
        self.assertNotIn("Did you mean", str(ctx.exception))

    def test_all_expected_steps_are_registered(self):
        expected = {
            "expand_contractions", "lemmatize", "lowercase", "normalize_arabic",
            "normalize_repeating_chars", "normalize_whitespace", "remove_emails",
            "remove_mentions", "remove_punctuation", "remove_stopwords", "remove_urls",
        }
        self.assertTrue(expected.issubset(set(available_steps())))


if __name__ == "__main__":
    unittest.main()