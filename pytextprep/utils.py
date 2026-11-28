"""Shared helpers: the ``@requires_str`` decorator and whitespace cleanup."""

import functools
import re
from typing import Any, Callable

from .registry import register_step

WHITESPACE_RE = re.compile(r"\s+")


def requires_str(func: Callable[..., Any]) -> Callable[..., Any]:
    """Raise TypeError if the first argument (the text) is not a str.

    Example:
        >>> @requires_str
        ... def shout(text: str) -> str:
        ...     return text.upper()
        >>> shout(42)
        Traceback (most recent call last):
            ...
        TypeError: expected str, got int
    """

    @functools.wraps(func)
    def wrapper(text: Any, *args: Any, **kwargs: Any) -> Any:
        if not isinstance(text, str):
            raise TypeError(f"expected str, got {type(text).__name__}")
        return func(text, *args, **kwargs)

    return wrapper


@register_step("normalize_whitespace")
@requires_str
def normalize_whitespace(text: str) -> str:
    """Collapse runs of whitespace into one space and strip the ends.

    Example:
        >>> normalize_whitespace("  a\\t\\tb\\n c ")
        'a b c'
    """
    return WHITESPACE_RE.sub(" ", text).strip()