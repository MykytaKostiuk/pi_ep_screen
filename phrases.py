"""Loads the idioms shown on the screen, with their explanations and usage examples."""
from pathlib import Path

import yaml

from cache import cache_key

PHRASES_FILE = Path(__file__).with_name('resources') / 'phrases.yml'
# What each entry holds, and what of that the screen shows.
FIELDS = ('phrase', 'type', 'explanation', 'example')
SHOWN_FIELDS = ('phrase', 'explanation', 'example')


def load_phrases(path=PHRASES_FILE):
    """Return the (phrase, explanation, example) tuples listed in the YAML file.

    Raises ValueError if there is no list, or an entry is incomplete or repeats a phrase.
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
                and all(isinstance(text, str) and text.strip() for text in entry.values())):
            raise ValueError(f'{path.name}: entry {number} must have these texts and no others: '
                             f'{", ".join(FIELDS)}')
        # A text may be written on several lines in the file, but is wrapped by the renderer.
        phrase = tuple(' '.join(entry[field].split()) for field in SHOWN_FIELDS)
        key = cache_key(phrase[0])
        if key in keys:
            raise ValueError(f'{path.name}: entry {number} repeats the phrase "{phrase[0]}"')
        keys.add(key)
        phrases.append(phrase)
    return phrases
