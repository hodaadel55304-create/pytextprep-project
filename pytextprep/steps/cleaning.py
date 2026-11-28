"""Basic cleaning and normalization steps (group 1).

Example:
    >>> remove_urls("see https://example.com now")
    'see now'
"""

import re

from ..registry import register_step
from ..utils import normalize_whitespace, requires_str

URL_RE = re.compile(r"(?:https?://|www\.)\S*[^\s.,!?;:)]")
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
APOSTROPHE_RE = re.compile(r"['’]")
REPEATED_CHAR_RE = re.compile(r"([^\W\d_])\1{2,}")
MENTION_RE = re.compile(r"(?<!\w)@\w+")

_EMOJI_RANGES = ((0x1F300, 0x1FAFF), (0x2600, 0x27BF))
_EMOJI_EXTRAS = {0xFE0F, 0x200D}  # variation selector, joiner


def is_emoji(char: str) -> bool:
    """Return True if a single character is an emoji (or an emoji helper char).

    Example:
        >>> is_emoji("😊")
        True
        >>> is_emoji("a")
        False
    """
    code = ord(char)
    if code in _EMOJI_EXTRAS:
        return True
    return any(low <= code <= high for low, high in _EMOJI_RANGES)


@register_step("lowercase")
@requires_str
def lowercase(text: str) -> str:
    """Lowercase text using ``str.casefold()``.

    Example:
        >>> lowercase("NLP Rocks")
        'nlp rocks'
    """
    return text.casefold()


@register_step("remove_urls")
@requires_str
def remove_urls(text: str, replace_with: str = "") -> str:
    """Remove ``http://``, ``https://`` and ``www.`` links.

    Trailing ``. , ! ? ; : )`` stays outside the URL.

    Example:
        >>> remove_urls("see www.iti.gov.eg/courses, now")
        'see , now'
    """
    return normalize_whitespace(URL_RE.sub(replace_with, text))


@register_step("remove_emails")
@requires_str
def remove_emails(text: str, replace_with: str = "") -> str:
    """Remove ``name@domain.tld`` email addresses.

    Example:
        >>> remove_emails("mail me: a.b@iti.gov.eg")
        'mail me:'
    """
    return normalize_whitespace(EMAIL_RE.sub(replace_with, text))


@register_step("remove_punctuation")
@requires_str
def remove_punctuation(text: str, keep_emojis: bool = True) -> str:
    """Delete apostrophes and turn other punctuation or symbols into spaces.

    Emojis survive unless ``keep_emojis=False``.

    Example:
        >>> remove_punctuation("stop-words, don't!! 😊")
        'stop words dont 😊'
    """
    text = APOSTROPHE_RE.sub("", text)
    result = []
    for char in text:
        if is_emoji(char):
            result.append(char if keep_emojis else " ")
        elif char == "_" or not (char.isalnum() or char.isspace()):
            result.append(" ")
        else:
            result.append(char)
    return normalize_whitespace("".join(result))


@register_step("normalize_repeating_chars")
@requires_str
def normalize_repeating_chars(text: str, keep: int = 1) -> str:
    """Shorten letters repeated 3+ times in a row to ``keep`` copies.

    Doubled letters such as the "oo" in "good" are left alone.

    Example:
        >>> normalize_repeating_chars("I looove it, sooo good")
        'I love it, so good'
    """
    return REPEATED_CHAR_RE.sub(lambda match: match.group(1) * keep, text)


@register_step("remove_mentions")
@requires_str
def remove_mentions(text: str) -> str:
    """Remove ``@user`` handles but not email addresses.

    Example:
        >>> remove_mentions("thanks @iti_student!")
        'thanks !'
    """
    return normalize_whitespace(MENTION_RE.sub(" ", text))