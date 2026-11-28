"""Tests for pytextprep/steps/slang.py."""

import unittest

from pytextprep import Pipeline, normalize_slang
from pytextprep.steps.slang import SLANG


class TestSlangTable(unittest.TestCase):
    def test_table_size(self):
        self.assertGreaterEqual(len(SLANG), 40)


class TestNormalizeSlang(unittest.TestCase):
    def test_example(self):
        self.assertEqual(normalize_slang("u r gr8"), "you are great")

    def test_punctuation_is_kept(self):
        self.assertEqual(normalize_slang("Thx, u r gr8!"), "Thanks, you are great!")

    def test_capital_first_letter_is_kept(self):
        self.assertEqual(normalize_slang("U are here"), "You are here")

    def test_matching_ignores_case(self):
        self.assertEqual(normalize_slang("OMG"), "Oh my god")

    def test_only_whole_words_change(self):
        self.assertEqual(normalize_slang("use bus rural"), "use bus rural")

    def test_unknown_words_unchanged(self):
        self.assertEqual(normalize_slang("hello world"), "hello world")

    def test_custom_table(self):
        table = {"gg": "good game", "wp": "well played"}
        self.assertEqual(normalize_slang("gg wp", table=table), "good game well played")

    def test_custom_table_replaces_builtin(self):
        self.assertEqual(normalize_slang("u gg", table={"gg": "good game"}), "u good game")

    def test_custom_table_is_not_modified(self):
        table = {"GG": "good game"}
        normalize_slang("gg", table=table)
        self.assertEqual(table, {"GG": "good game"})

    def test_table_must_be_a_dict(self):
        with self.assertRaises(TypeError) as ctx:
            normalize_slang("u r gr8", table=["u"])
        self.assertEqual(str(ctx.exception), "table must be a dict, got list")

    def test_works_inside_a_pipeline(self):
        pipeline = Pipeline([("normalize_slang", {}), ("lowercase", {}), ("remove_punctuation", {})])
        self.assertEqual(pipeline.transform("OMG u r gr8!!"), "oh my god you are great")

    def test_pipeline_rejects_wrong_parameter_name(self):
        with self.assertRaises(Exception) as ctx:
            Pipeline([("normalize_slang", {"tabel": {}})])
        self.assertEqual(
            str(ctx.exception),
            "normalize_slang() got an unexpected parameter 'tabel'",
        )


if __name__ == "__main__":
    unittest.main()