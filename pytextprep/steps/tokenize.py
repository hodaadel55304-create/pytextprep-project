import re
from ..registry import register_step
from ..utils import requires_str
WORD_RE= re.compile(r"\w+(?:['’-]\w+)*")
SENTENCE_BOUNDARY_RE = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9])")
_ABBREVIATIONS = frozenset({"dr.", "mr.", "mrs.", "e.g.", "i.e.", "etc."})
@requires_str
def word_tokenize(text:str)->list:
    return WORD_RE.findall(text)
@requires_str
def sent_tokenize(text:str)->list:
    sentences = []
    start = 0
    for match in SENTENCE_BOUNDARY_RE.finditer(text):
        last_word = text[start:match.start()].split()[-1].casefold()
        if last_word in _ABBREVIATIONS:
            continue
        sentences.append(text[start:match.start()])
        start = match.end()
    sentences.append(text[start:])
    return [s.strip() for s in sentences if s.strip()]
