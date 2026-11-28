"""PyTextPrep: a pure-Python text preprocessing library.

Example:
    >>> from pytextprep import remove_urls
    >>> remove_urls("see https://example.com now")
    'see now'
"""

from .exceptions import InvalidStepParamsError, PyTextPrepError, UnknownStepError
from .registry import available_steps, register_step
from .steps.arabic import normalize_arabic
from .steps.cleaning import (
    is_emoji,
    lowercase,
    normalize_repeating_chars,
    remove_emails,
    remove_mentions,
    remove_punctuation,
    remove_urls,
)
from .steps.filtering import expand_contractions, remove_stopwords
from .steps.lemmatize import lemmatize
from .steps.tokenize import sent_tokenize, word_tokenize
from .steps.slang import normalize_slang
from .utils import normalize_whitespace

from .pipeline import Pipeline  


__version__ = "0.1.0"

__all__ = [
    "InvalidStepParamsError",
    "Pipeline",
    "PyTextPrepError",
    "UnknownStepError",
    "available_steps",
    "expand_contractions",
    "is_emoji",
    "lemmatize",
    "lowercase",
    "normalize_arabic",
    "normalize_repeating_chars",
    "normalize_whitespace",
    "normalize_slang",
    "register_step",
    "remove_emails",
    "remove_mentions",
    "remove_punctuation",
    "remove_stopwords",
    "remove_urls",
    "sent_tokenize",
    "word_tokenize",
]