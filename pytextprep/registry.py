"""Registry that maps step names to the functions that implement them.
Example:
    >>> @register_step("shout")
    ... def shout(text: str) -> str:
    ...     return text.upper()
    >>> get_step("shout")("hi")
    'HI'
"""

import difflib
from typing import Callable

from .exceptions import PyTextPrepError, UnknownStepError

StepFunction = Callable[..., str]

_REGISTRY: dict[str, StepFunction] = {}


def register_step(name: str) -> Callable[[StepFunction], StepFunction]:
    """Register a function as a pipeline step under ``name``.

    The function is returned unchanged, so it can still be called directly.
    Example:
        >>> @register_step("lowercase_demo")
        ... def lowercase_demo(text: str) -> str:
        ...     return text.casefold()
    """

    def decorator(func: StepFunction) -> StepFunction:
        if name in _REGISTRY:
            raise PyTextPrepError(f"step {name!r} is already registered")
        _REGISTRY[name] = func
        return func

    return decorator


def get_step(name: str) -> StepFunction:
    """Return the function registered under ``name``.

    Raises:
        UnknownStepError: If no step has that name. The message suggests
            the closest registered name when there is one.
    Example:
        >>> get_step("remove_url")
        Traceback (most recent call last):
            ...
        UnknownStepError: 'remove_url' is not a step. Did you mean 'remove_urls'?
    """
    try:
        return _REGISTRY[name]
    except KeyError:
        message = f"{name!r} is not a step."
        matches = difflib.get_close_matches(name, _REGISTRY, n=1)
        if matches:
            message += f" Did you mean {matches[0]!r}?"
        raise UnknownStepError(message) from None


def available_steps() -> list[str]:
    """Return the sorted names of all registered steps.
    Example:
        >>> "remove_urls" in available_steps()
        True
    """
    return sorted(_REGISTRY)