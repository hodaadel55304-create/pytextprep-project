"""Tests for pytextprep/pipeline.py."""

import unittest

from pytextprep import InvalidStepParamsError, Pipeline, UnknownStepError

RAW = "I don't like spam emails! Visit https://test.com right NOW."


def _example_2_steps(with_lemmatize=True):
    steps = [
        ("remove_urls", {}),
        ("expand_contractions", {}),
        ("remove_punctuation", {"keep_emojis": False}),
        ("remove_stopwords", {"custom_words": ["check"]}),
        ("lowercase", {}),
    ]
    if with_lemmatize:
        steps.append(("lemmatize", {}))
    return steps


class TestPipelineExamples(unittest.TestCase):
    def test_example_2(self):
        self.assertEqual(Pipeline(_example_2_steps()).transform(RAW), "not like spam email visit right")

    def test_example_2_without_lemmatize(self):
        self.assertEqual(
            Pipeline(_example_2_steps(with_lemmatize=False)).transform(RAW),
            "not like spam emails visit right",
        )

    def test_example_3_arabic(self):
        arabic = Pipeline([("normalize_arabic", {}), ("remove_punctuation", {})])
        self.assertEqual(arabic.transform("أَهْلاً بِكُم في الـــمـعهد!!"), "اهلا بكم في المعهد")


class TestPipelineErrors(unittest.TestCase):
    def test_edge_13_unknown_step(self):
        with self.assertRaises(UnknownStepError) as ctx:
            Pipeline([("remove_url", {})])
        self.assertEqual(
            str(ctx.exception),
            "'remove_url' is not a step. Did you mean 'remove_urls'?",
        )

    def test_invalid_params_fail_at_build_time(self):
        with self.assertRaises(InvalidStepParamsError) as ctx:
            Pipeline([("remove_punctuation", {"keep_emoji": False})])
        self.assertIn("keep_emoji", str(ctx.exception))
        self.assertEqual(
            str(ctx.exception),
            "remove_punctuation() got an unexpected parameter 'keep_emoji'",
        )

    def test_text_cannot_be_passed_as_a_param(self):
        with self.assertRaises(InvalidStepParamsError):
            Pipeline([("lowercase", {"text": "x"})])

    def test_transform_rejects_non_str(self):
        pipeline = Pipeline([("lowercase", {})])
        for bad in (None, 42):
            with self.subTest(bad=bad):
                with self.assertRaises(TypeError):
                    pipeline.transform(bad)


class TestPipelineBehaviour(unittest.TestCase):
    def test_edge_12_empty_pipeline_changes_nothing(self):
        self.assertEqual(Pipeline([]).transform("  Hi  "), "  Hi  ")

    def test_edge_14_transform_batch(self):
        pipeline = Pipeline([("lowercase", {})])
        self.assertEqual(pipeline.transform_batch(["A", "", "B"]), ["a", "", "b"])

    def test_edge_15_no_hidden_state(self):
        pipeline = Pipeline(_example_2_steps())
        self.assertEqual(pipeline.transform(RAW), pipeline.transform(RAW))

    def test_return_tokens(self):
        pipeline = Pipeline(_example_2_steps())
        self.assertEqual(
            pipeline.transform(RAW, return_tokens=True),
            ["not", "like", "spam", "email", "visit", "right"],
        )

    def test_steps_property_and_repr(self):
        steps = [("lowercase", {}), ("remove_punctuation", {"keep_emojis": False})]
        pipeline = Pipeline(steps)
        self.assertEqual(pipeline.steps, steps)
        text = repr(pipeline)
        self.assertIn("lowercase", text)
        self.assertIn("keep_emojis", text)

    def test_steps_is_a_copy(self):
        pipeline = Pipeline([("lowercase", {})])
        pipeline.steps.append(("remove_urls", {}))
        self.assertEqual(pipeline.steps, [("lowercase", {})])

    def test_input_params_are_not_shared(self):
        params = {"keep_emojis": False}
        pipeline = Pipeline([("remove_punctuation", params)])
        params["keep_emojis"] = True
        self.assertEqual(pipeline.transform("hi 😊"), "hi")


if __name__ == "__main__":
    unittest.main()