"""Loads the idioms shown on the screen, with their explanations and usage examples."""
from pathlib import Path

import yaml

from cache import cache_key

PHRASES_FILE = Path(__file__).with_name('resources') / 'phrases.yml'
# What each entry holds; the type is not shown on the screen.
FIELDS = ('phrase', 'type', 'explanation', 'examples')
TEXT_FIELDS = ('phrase', 'type', 'explanation')
EXAMPLES = 3  # usage examples of each phrase; the app shows one of them at a time


def _text(value):
    return isinstance(value, str) and bool(value.strip())


def load_phrases(path=PHRASES_FILE):
    """Return the (phrase, explanation, examples) tuples listed in the YAML file.

    examples is a tuple of EXAMPLES different texts. Raises ValueError if there is no
    list, or an entry is incomplete, repeats a phrase, or has the wrong examples.
    """
    path = Path(path)
    with open(path, encoding='utf-8') as file:
        entries = yaml.safe_load(file)
    if not isinstance(entries, list) or not entries:
        raise ValueError(f'{path.name} must hold a list of phrases')

    phrases = []
    keys = set()
    for number, entry in enumerate(entries, start=1):
        if not (isinstance(entry, dict) and set(entry) == set(FIELDS)
                and all(_text(entry[field]) for field in TEXT_FIELDS)):
            raise ValueError(f'{path.name}: entry {number} must have these texts and no others: '
                             f'{", ".join(FIELDS)}')
        examples = entry['examples']
        if not (isinstance(examples, list) and len(examples) == EXAMPLES and all(map(_text, examples))):
            raise ValueError(f'{path.name}: entry {number} needs a list of exactly {EXAMPLES} examples')
        # A text may be written on several lines in the file, but is wrapped by the renderer.
        phrase, explanation = (' '.join(entry[field].split()) for field in ('phrase', 'explanation'))
        examples = tuple(' '.join(example.split()) for example in examples)
        if len({cache_key(example) for example in examples}) != EXAMPLES:
            raise ValueError(f'{path.name}: entry {number} repeats an example')
        key = cache_key(phrase)
        if key in keys:
            raise ValueError(f'{path.name}: entry {number} repeats the phrase "{phrase}"')
        keys.add(key)
        phrases.append((phrase, explanation, examples))
    return phrases


def screens(phrases):
    """Return a (phrase, explanation, example, number) entry for every example of every phrase.

    number is 1 to 3: the example's place in its phrase, which also picks its picture.
    """
    return [(phrase, explanation, example, number)
            for phrase, explanation, examples in phrases
            for number, example in enumerate(examples, start=1)]
