"""Custom exceptions for PyTextPrep.

All errors raised by the library inherit from :class:`PyTextPrepError`,
so users can catch every library error with a single ``except`` clause.

Example:
    >>> from pytextprep import Pipeline, PyTextPrepError
    >>> try:
    ...     Pipeline([("remove_url", {})])
    ... except PyTextPrepError as error:
    ...     print(error)
    'remove_url' is not a step. Did you mean 'remove_urls'?
"""


class PyTextPrepError(Exception):
    """Base class for all PyTextPrep errors.

    Example:
        >>> try:
        ...     raise PyTextPrepError("something went wrong")
        ... except PyTextPrepError as err:
        ...     print(err)
        something went wrong
    """


class UnknownStepError(PyTextPrepError):
    """Raised when a pipeline refers to a step name that is not registered.

    Example:
        >>> raise UnknownStepError(
        ...     "'remove_url' is not a step. Did you mean 'remove_urls'?"
        ... )
        Traceback (most recent call last):
            ...
        UnknownStepError: 'remove_url' is not a step. Did you mean 'remove_urls'?
    """


class InvalidStepParamsError(PyTextPrepError):
    """Raised when a step receives parameters its function does not accept.

    Example:
        >>> raise InvalidStepParamsError(
        ...     "remove_punctuation() got an unexpected parameter 'keep_emoji'"
        ... )
        Traceback (most recent call last):
            ...
        InvalidStepParamsError: remove_punctuation() got an unexpected parameter 'keep_emoji'
    """