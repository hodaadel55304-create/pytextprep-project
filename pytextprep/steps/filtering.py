from importlib import resources
from .tokenize import word_tokenize
from ..registry import register_step 
from ..utils import requires_str
import re 
_RESOURCES = resources.files("pytextprep.resources")


def _load_stopwords() -> frozenset[str]:
    text = _RESOURCES.joinpath("stopwords_en.txt").read_text(encoding="utf-8")
    return frozenset(line.strip() for line in text.splitlines() if line.strip())


def _load_contractions() -> dict[str, str]:
    text = _RESOURCES.joinpath("contractions_en.tsv").read_text(encoding="utf-8")
    table = {}
    for line in text.splitlines():
        if line.strip():
            short, full = line.split("\t")
            table[short] = full
    return table


STOPWORDS = _load_stopwords()
CONTRACTIONS = _load_contractions()
_NEGATIONS = frozenset({"not", "no", "nor"})
CONTRACTION_RE = re.compile(r"[^\W\d_]+(?:['’][^\W\d_]+)+")

@register_step("remove_stopwords")
@requires_str
def remove_stopwords(text: str,custom_words: list[str] | None = None,extra_only: bool = False,) -> str:
    """Remove stopwords from text (case-insensitive), keeping negations.

    Uses the built-in English list plus ``custom_words``. With
    ``extra_only=True`` only ``custom_words`` are removed. The words
    ``not``, ``no`` and ``nor`` are always kept.

    Example:
        >>> remove_stopwords("This is not a good movie")
        'not good movie'
    """
    extra = {word.casefold() for word in (custom_words or ())}
    to_remove = extra if extra_only else STOPWORDS | extra
    to_remove = to_remove - _NEGATIONS
    kept = [word for word in word_tokenize(text) if word.casefold() not in to_remove]
    return " ".join(kept)



def _expand_match(match: re.Match[str]) -> str:
    word = match.group(0)
    full = CONTRACTIONS.get(word.replace("’", "'").casefold())
    if full is None:
        return word
    if word[0].isupper():
        full = full[0].upper() + full[1:]
    return full

@register_step("expand_contractions")
@requires_str
def expand_contractions(text:str)-> str:
    """Table-driven; handles ' and the curly ’; keeps the capital of the first letter
    Example:
        >>> expand_contractions("Don't worry, I'm here")
        'Do not worry, I am here'
    """
    return CONTRACTION_RE.sub(_expand_match, text)
    
