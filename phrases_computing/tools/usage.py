"""How often each character is used: uv run tools/usage.py

Counts the pictures (each example of each phrase) that use each character, and lists the pictures in
which the same character appears twice. Pictures not drawn yet are skipped.
"""
from collections import Counter

import common  # noqa: F401  (sets the import path)
import pictures  # noqa: F401  (registers the scenes)
import characters
from scenes import canvas

used = Counter()
twice = []
for (phrase, number), function in sorted(canvas.SCENES.items()):
    names = []
    original = canvas.Scene.add

    def add(self, name, *args, **kwargs):
        names.append(name)
        return original(self, name, *args, **kwargs)

    canvas.Scene.add = add
    try:
        function(canvas.Scene())
    finally:
        canvas.Scene.add = original
    for name in set(names):
        used[name] += 1
    if len(names) != len(set(names)):
        twice.append(f'{phrase} ({number}): {names}')
total = len(canvas.SCENES)
print(f'{total} pictures, {sum(used.values())} character uses')
for name in characters.NAMES:
    print(f'  {name:11} {used[name]}')
print('same character twice:' if twice else 'no picture repeats a character')
print('\n'.join(twice))
