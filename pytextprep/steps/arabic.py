_DIACRITICS = [*range(0x064B, 0x0653), 0x0670]  # tashkeel
_TATWEEL = 0x0640
from ..registry import register_step
from ..utils import requires_str

_REMOVE = {code: None for code in (*_DIACRITICS, _TATWEEL)}
_LETTER_MAP = {
    ord("أ"): "ا",
    ord("إ"): "ا",
    ord("آ"): "ا",
    ord("ى"): "ي",
}
_BASE_TABLE = {**_REMOVE, **_LETTER_MAP}
_TAA_MARBUTA_TABLE = {**_BASE_TABLE, ord("ة"): "ه"}

@register_step("normalize_arabic")
@requires_str
def normalize_arabic(text: str, taa_marbuta: bool = False) -> str:
    """Normalize Arabic text for matching and NLP.

    Removes tashkeel and tatweel, maps ``أ إ آ`` to ``ا`` and ``ى`` to ``ي``.
    The letter ``ة`` becomes ``ه`` only when ``taa_marbuta=True``.
     Example:
        >>> normalize_arabic("مُحَمَّدٌ")
        'محمد'
        >>> normalize_arabic("أحمد")
        'احمد'
    """
    table = _TAA_MARBUTA_TABLE if taa_marbuta else _BASE_TABLE
    return text.translate(table)