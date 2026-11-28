# PyTextPrep

An open-source Python library that cleans raw text for Natural Language Processing.

- **Pure Python:** Python 3.10+ and the standard library only. Zero runtime dependencies.
- **Two ways to work:** call one cleaning function at a time, or describe a whole recipe once as a `Pipeline` and run it on any number of texts.
- **Easy to extend:** every cleaning function registers itself with one decorator, so a new step never requires editing the `Pipeline` class.

```
In : "I don't like spam emails! Visit https://test.com right NOW."
Out: "not like spam email visit right"
```

## Installation and running

PyTextPrep is used straight from the project folder. No installation and no third-party packages are needed.

```bash
git clone https://github.com/hodaadel55304-create/pytextprep-project.git
cd pytextprep-project
python -c "import pytextprep; print(pytextprep.__version__)"
```

Run all the tests (standard library `unittest` only):

```bash
python -m unittest discover -s tests -v
```

## Quick start

### 1. Functional API

Every registered step is also a plain function you can import and call directly.

```python
from pytextprep import remove_urls, remove_punctuation, normalize_repeating_chars

raw_input = "   Check out https://example.com!! I looove NLP #2026 😊...   "

step1 = remove_urls(raw_input)            # "Check out !! I looove NLP #2026 😊..."
step2 = remove_punctuation(step1)         # "Check out I looove NLP 2026 😊"
step3 = normalize_repeating_chars(step2)

print(step3)
# Check out I love NLP 2026 😊
```

### 2. Pipeline (recommended)

```python
from pytextprep import Pipeline

nlp_pipeline = Pipeline([
    ("remove_urls", {}),
    ("expand_contractions", {}),
    ("remove_punctuation", {"keep_emojis": False}),
    ("remove_stopwords", {"custom_words": ["check"]}),
    ("lowercase", {}),
    ("lemmatize", {}),
])

raw_text = "I don't like spam emails! Visit https://test.com right NOW."
print(nlp_pipeline.transform(raw_text))
# not like spam email visit right
```

The pipeline checks step names and parameters **when it is built**, so mistakes fail early with a helpful message:

```python
Pipeline([("remove_url", {})])
# UnknownStepError: 'remove_url' is not a step. Did you mean 'remove_urls'?

Pipeline([("remove_punctuation", {"keep_emoji": False})])
# InvalidStepParamsError: remove_punctuation() got an unexpected parameter 'keep_emoji'
```

### 3. Arabic text

```python
from pytextprep import Pipeline

arabic = Pipeline([("normalize_arabic", {}), ("remove_punctuation", {})])
print(arabic.transform("أَهْلاً بِكُم في الـــمـعهد!!"))
# اهلا بكم في المعهد
```

### 4. Add your own step

```python
from pytextprep import Pipeline, register_step
from pytextprep.utils import requires_str


@register_step("shout")
@requires_str
def shout(text: str) -> str:
    return text.upper()


print(Pipeline([("shout", {})]).transform("hi"))
# HI
```

## Rules every function follows

- Input must be a `str`. Anything else raises `TypeError: expected str, got int`.
- An empty string returns an empty string (an empty list for tokenizers).
- Functions that remove things replace them with a space, then collapse whitespace and strip the ends, so the output never has double spaces.
- No function changes its argument or any global state. The same input always gives the same output.

## API reference

### Cleaning (`pytextprep/steps/cleaning.py`)

| Function | Parameters | Example | Test module |
| --- | --- | --- | --- |
| `lowercase` | `text` | `"NLP Rocks"` → `"nlp rocks"` | `tests/test_cleaning.py` |
| `normalize_whitespace` | `text` | `"  a\t\tb\n c "` → `"a b c"` | `tests/test_cleaning.py` |
| `remove_urls` | `text, replace_with=""` | `"see www.iti.gov.eg/courses, now"` → `"see , now"` | `tests/test_cleaning.py` |
| `remove_emails` | `text, replace_with=""` | `"mail me: a.b@iti.gov.eg"` → `"mail me:"` | `tests/test_cleaning.py` |
| `remove_punctuation` | `text, keep_emojis=True` | `"stop-words, don't!! 😊"` → `"stop words dont 😊"` | `tests/test_cleaning.py` |
| `normalize_repeating_chars` | `text, keep=1` | `"I looove it, sooo good"` → `"I love it, so good"` | `tests/test_cleaning.py` |
| `remove_mentions` | `text` | `"thanks @iti_student!"` → `"thanks !"` | `tests/test_cleaning.py` |
| `is_emoji` (helper) | `char` | `"😊"` → `True` | `tests/test_cleaning.py` |

### Tokenization and filtering (`tokenize.py`, `filtering.py`)

| Function | Parameters | Example | Test module |
| --- | --- | --- | --- |
| `word_tokenize` | `text` | `"State-of-the-art NLP, isn't it?"` → `["State-of-the-art", "NLP", "isn't", "it"]` | `tests/test_tokenize.py` |
| `sent_tokenize` | `text` | `"Dr. Ali paid 3.5 EGP. It was cheap!"` → `["Dr. Ali paid 3.5 EGP.", "It was cheap!"]` | `tests/test_tokenize.py` |
| `remove_stopwords` | `text, custom_words=None, extra_only=False` | `"This is not a good movie"` → `"not good movie"` | `tests/test_filtering.py` |
| `expand_contractions` | `text` | `"Don't worry, I'm here"` → `"Do not worry, I am here"` | `tests/test_filtering.py` |

### Advanced features (group 3)

| Function | Parameters | Example | Test module |
| --- | --- | --- | --- |
| `lemmatize` | `text` | `"emails studies classes bus"` → `"email study class bus"` | `tests/test_lemmatize.py` |
| `normalize_arabic` | `text, taa_marbuta=False` | `"مُحَمَّدٌ"` → `"محمد"` | `tests/test_arabic.py` |
| `normalize_slang` | `text, table=None` | `"Thx, u r gr8!"` → `"Thanks, you are great!"` | `tests/test_slang.py` |

### Pipeline engine and registry

| Name | Parameters | What it does | Test module |
| --- | --- | --- | --- |
| `Pipeline` | `steps` (list of `(name, params)`) | Validates steps at build time, runs them in order | `tests/test_pipeline.py` |
| `Pipeline.transform` | `text, return_tokens=False` | Runs every step; `return_tokens=True` returns a list of words | `tests/test_pipeline.py` |
| `Pipeline.transform_batch` | `texts` | Runs the pipeline on many texts, keeping the order | `tests/test_pipeline.py` |
| `Pipeline.steps` | none | The configured `(name, params)` pairs (a copy) | `tests/test_pipeline.py` |
| `register_step` | `name` | Decorator that registers a function as a step | `tests/test_registry.py` |
| `available_steps` | none | Sorted names of all registered steps | `tests/test_registry.py` |
| `PyTextPrepError`, `UnknownStepError`, `InvalidStepParamsError` | message | The library's exceptions | `tests/test_pipeline.py`, `tests/test_registry.py` |

The `TypeError` rule and the empty-string rule are checked for every public function in `tests/test_edge_cases.py`.

## Group 3 features I chose and why

- **`lemmatize`:** reducing words to a base form (`emails` → `email`) is one of the most common NLP steps, and it makes the pipeline example produce clean output. It is rule-based: an irregular-forms dictionary first (`children` → `child`, `went` → `go`), then plural rules.
- **`normalize_arabic`:** Arabic has many spelling variants of the same word (with or without diacritics, different forms of alef). Normalizing them makes matching and counting reliable, and it shows the library is not English-only.
- **`normalize_slang`:** social media and chat text is full of abbreviations (`u`, `r`, `gr8`, `idk`) that hurt later steps such as stopword removal. The slang table is a data file (`resources/slang_en.tsv`), and users can pass their own table.

Extra functions beyond the required ones: `remove_mentions` and the `is_emoji` helper.

## Project layout

```
pytextprep-project/
├── pytextprep/
│   ├── __init__.py        # public API
│   ├── registry.py        # register_step, get_step, available_steps
│   ├── pipeline.py        # Pipeline
│   ├── exceptions.py      # custom errors
│   ├── utils.py           # @requires_str, normalize_whitespace
│   ├── steps/             # one module per group of steps
│   └── resources/         # stopwords, contractions, slang (data files)
├── tests/                 # unittest suite
├── README.md
└── LICENSE
```

`Pipeline` contains no cleaning logic. It only looks steps up in the registry and calls them. Adding a new step means writing one decorated function in `steps/`.

## Known limitations

- **Language:** the stopword list, contraction table and slang table are English. Arabic support covers normalization only (no Arabic stopwords or Arabic-aware tokenizer).
- **`remove_urls`:** only `http://`, `https://` and `www.` links are removed. A bare domain such as `example.com` is left alone.
- **`remove_emails`:** uses a simple pattern and does not cover every valid address form.
- **`remove_punctuation`:** turns `#` and `@` into spaces, so hashtags and handles lose their symbol. Emoji detection uses code-point ranges (U+1F300–U+1FAFF, U+2600–U+27BF), so it misses some symbols such as flags.
- **`normalize_repeating_chars`:** works on letters only and is case-sensitive (`SoOo` is not shortened). It cannot know the original spelling: `tooo` becomes `to` with `keep=1`, so use `keep=2` to get `too`.
- **`word_tokenize`:** drops punctuation, so `3.14` becomes `["3", "14"]`, and `snake_case` stays one word.
- **`sent_tokenize`:** a sentence must be followed by a capital letter or a digit, and only `Dr.`, `Mr.`, `Mrs.`, `e.g.`, `i.e.` and `etc.` are treated as abbreviations.
- **`remove_stopwords`:** drops punctuation (it tokenizes first), and the negations `not`, `no` and `nor` are always kept, even if listed in `custom_words`.
- **`expand_contractions`:** ambiguous forms use the common reading (`he's` → `he is`, `i'd` → `i would`). Words not in the table, such as `John's`, are left unchanged. `DON'T` becomes `Do not`.
- **`lemmatize`:** rule-based and simple. It handles plurals and a small list of irregular words, not verb endings like `-ing` or `-ed`, and some words come out wrong (`buses` → `buse`).
- **`normalize_arabic`:** mapping `ى` to `ي` merges some different words (`على` becomes `علي`), as the specification requires.
- **`normalize_slang`:** the built-in table has 47 entries and matches whole words only, so forms like `w/` are not handled.

## License

MIT. See [LICENSE](LICENSE).