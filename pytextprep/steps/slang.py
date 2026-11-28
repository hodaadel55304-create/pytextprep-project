"""Slang normalization: expand chat abbreviations such as ``u r gr8``.

Example:
    >>> normalize_slang("u r gr8")
    'you are great'
"""

import re
from importlib import resources

from ..registry import register_step
from ..utils import requires_str

WORD_RE = re.compile(r"\w+")


def _load_slang() -> dict[str, str]:
    path = resources.files("pytextprep.resources").joinpath("slang_en.tsv")
    table = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            short, full = line.split("\t")
            table[short] = full
    return table


SLANG = _load_slang()


@register_step("normalize_slang")
@requires_str
def normalize_slang(text: str, table: dict[str, str] | None = None) -> str:
    """Replace whole-word slang with its full form.

    Uses the built-in table, or ``table`` (your own ``{slang: full form}``
    dict) when given. Matching ignores case, only whole words are replaced
    (``u`` never changes ``use``), punctuation is kept, and a capital first
    letter is kept (``U`` becomes ``You``).

    Args:
        text: The text to normalize.
        table: Optional custom table. It replaces the built-in one.

    Raises:
        TypeError: If ``table`` is not a dict.

    Example:
        >>> normalize_slang("Thx, u r gr8!")
        'Thanks, you are great!'
        >>> normalize_slang("gg wp", table={"gg": "good game", "wp": "well played"})
        'good game well played'
    """
    if table is None:
        lookup = SLANG
    elif isinstance(table, dict):
        lookup = {key.casefold(): value for key, value in table.items()}
    else:
        raise TypeError(f"table must be a dict, got {type(table).__name__}")

    def expand(match: re.Match[str]) -> str:
        word = match.group(0)
        full = lookup.get(word.casefold())
        if full is None:
            return word
        return full[0].upper() + full[1:] if word[0].isupper() else full

    return WORD_RE.sub(expand, text)