"""The pipeline engine: run registered steps in order on any text.

The ``Pipeline`` class holds no cleaning logic. It only looks steps up in
the registry (at build time) and calls them (at run time).

Example:
    >>> pipe = Pipeline([("lowercase", {}), ("remove_punctuation", {})])
    >>> pipe.transform("Hello, World!")
    'hello world'
"""

import inspect
from typing import Any, Callable, Iterable

from .exceptions import InvalidStepParamsError
from .registry import get_step
from .steps.tokenize import word_tokenize
from .utils import requires_str

_ResolvedStep = tuple[str, Callable[..., str], dict[str, Any]]


def _check_params(name: str, func: Callable[..., str], params: dict[str, Any]) -> None:
    """Raise InvalidStepParamsError if ``params`` do not fit ``func``."""
    signature = inspect.signature(func)
    accepted = list(signature.parameters)[1:]  # the first one is the text
    for key in params:
        if key not in accepted:
            raise InvalidStepParamsError(
                f"{name}() got an unexpected parameter {key!r}"
            )
    try:
        signature.bind("", **params)
    except TypeError as error:
        raise InvalidStepParamsError(f"{name}(): {error}") from None


@requires_str
def _run(text: str, steps: list[_ResolvedStep], return_tokens: bool) -> str | list[str]:
    """Apply the resolved steps to ``text`` in order."""
    for _name, func, params in steps:
        text = func(text, **params)
    return word_tokenize(text) if return_tokens else text


class Pipeline:
    """A fixed recipe of cleaning steps that can be run on any text.

    Step names and parameters are checked when the pipeline is built, so
    mistakes fail early instead of in the middle of a run.

    Args:
        steps: A list of ``(step_name, params)`` pairs, run in order.

    Raises:
        UnknownStepError: If a step name is not registered.
        InvalidStepParamsError: If a step gets parameters it does not accept.

    Example:
        >>> pipe = Pipeline([("remove_urls", {}), ("lowercase", {})])
        >>> pipe.transform("Visit https://a.io NOW")
        'visit now'
    """

    def __init__(self, steps: Iterable[tuple[str, dict[str, Any]]]) -> None:
        self._steps: list[_ResolvedStep] = []
        for name, params in steps:
            params = dict(params or {})
            func = get_step(name)
            _check_params(name, func, params)
            self._steps.append((name, func, params))

    @property
    def steps(self) -> list[tuple[str, dict[str, Any]]]:
        """The configured ``(name, params)`` pairs (a copy)."""
        return [(name, dict(params)) for name, _func, params in self._steps]

    def transform(self, text: str, return_tokens: bool = False) -> str | list[str]:
        """Run every step on ``text``.

        Args:
            text: The text to clean.
            return_tokens: If True, return the final result split into words.

        Example:
            >>> Pipeline([("lowercase", {})]).transform("NLP Rocks")
            'nlp rocks'
        """
        return _run(text, self._steps, return_tokens)

    def transform_batch(self, texts: Iterable[str]) -> list[str]:
        """Run the pipeline on many texts, keeping their order.

        Example:
            >>> Pipeline([("lowercase", {})]).transform_batch(["A", "", "B"])
            ['a', '', 'b']
        """
        return [self.transform(text) for text in texts]

    def __repr__(self) -> str:
        if not self._steps:
            return "Pipeline([])"
        lines = [f"    ({name!r}, {params!r})," for name, _func, params in self._steps]
        return "Pipeline([\n" + "\n".join(lines) + "\n])"