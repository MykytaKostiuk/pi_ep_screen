"""Lists phrases: uv run tools/assigned.py FIRST [LAST]   (ranks in phrases.yml, 1 to 200)

Shows each phrase with its explanation, its three examples, and which of the three pictures exist.
"""
import sys

from common import block_of  # sets the import path
import pictures  # noqa: F401  (registers the scenes)
from phrases import load_phrases
from scenes.canvas import SCENES

first = int(sys.argv[1])
last = int(sys.argv[2]) if len(sys.argv) > 2 else first
for position, (phrase, explanation, examples) in enumerate(load_phrases(), start=1):
    if not first <= position <= last:
        continue
    have = ''.join(str(n) if (phrase, n) in SCENES else '-' for n in (1, 2, 3))
    print(f'#{position} {phrase}   [pictures 1,2,3: {have}]  (module pictures_{block_of(position):02d})')
    print(f'   meaning: {explanation}')
    for number, example in enumerate(examples, start=1):
        print(f'   example {number}: {example}')
