from .tokenize import word_tokenize
from ..registry import register_step
from ..utils import requires_str

_IRREGULAR = {
    # irregular plurals
    "children": "child", "mice": "mouse", "men": "man", "women": "woman",
    "feet": "foot", "teeth": "tooth", "geese": "goose", "people": "person",
    "lives": "life", "wives": "wife", "knives": "knife", "leaves": "leaf",
    "movies": "movie", "cookies": "cookie",
    # irregular verbs
    "went": "go", "gone": "go", "goes": "go", "does": "do", "did": "do",
    "done": "do", "has": "have", "had": "have", "was": "be", "were": "be",
    "been": "be", "ate": "eat", "eaten": "eat", "saw": "see", "seen": "see",
    "took": "take", "taken": "take", "ran": "run", "came": "come",
    "made": "make", "said": "say", "got": "get", "gave": "give",
    "given": "give", "wrote": "write", "written": "write",
}
_INVARIANT = frozenset({"news", "series", "species", "this", "his", "gas", "yes", "lens"})
_ES_ENDINGS = ("sses", "xes", "zzes", "ches", "shes")
_NO_PLAIN_S = ("ss", "us", "is")
_MIN_PLAIN_S_LENGTH = 4


def _lemmatize_word(word: str) -> str:
    lower = word.casefold()
    if lower in _IRREGULAR:
        lemma = _IRREGULAR[lower]
        return lemma.capitalize() if word[0].isupper() else lemma
    if lower in _INVARIANT:
        return word
    if lower.endswith("ies") and len(lower) > 4:
        return word[:-3] + "y"
    if lower.endswith(_ES_ENDINGS):
        return word[:-2]
    if (
        lower.endswith("s")
        and not lower.endswith(_NO_PLAIN_S)
        and len(lower) >= _MIN_PLAIN_S_LENGTH
    ):
        return word[:-1]
    return word

@register_step("lemmatize")
@requires_str
def lemmatize(text: str) -> str:
    """Reduce words to a base form with simple rules.

    An irregular-forms dictionary is checked first (``children`` -> ``child``,
    ``went`` -> ``go``), then plural rules (``studies`` -> ``study``,
    ``classes`` -> ``class``, ``emails`` -> ``email``). Words ending in
    ``ss``, ``us`` or ``is`` are left alone.
    Example:
        >>> lemmatize("emails studies classes bus")
        'email study class bus'
    """
    return " ".join(_lemmatize_word(word) for word in word_tokenize(text))