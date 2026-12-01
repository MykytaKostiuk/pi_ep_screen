"""Compare every mood and pose of every character with the saved baseline.

uv run tools/check_characters.py          report existing looks that changed (new poses are fine)
uv run tools/check_characters.py --save   write a new baseline (only the lead does this)
"""
import hashlib
import json
import sys
from pathlib import Path

import common  # noqa: F401
import characters

BASELINE = Path(__file__).with_name('characters_baseline.json')


def current():
    result = {}
    for name in characters.NAMES:
        for mood in characters.MOODS:
            result[f'{name}/mood/{mood}'] = _hash(characters.draw(name, mood))
        for pose in characters.poses(name):
            result[f'{name}/pose/{pose}'] = _hash(characters.draw(name, pose=pose))
            result[f'{name}/pose/{pose}/mirrored'] = _hash(characters.draw(name, pose=pose, mirrored=True))
        result[f'{name}/mirrored'] = _hash(characters.draw(name, mirrored=True))
    return result


def _hash(image):
    return hashlib.md5(image.convert('L').tobytes()).hexdigest()


if __name__ == '__main__':
    now = current()
    if '--save' in sys.argv:
        BASELINE.write_text(json.dumps(now, indent=0, sort_keys=True))
        print(f'saved {len(now)} looks')
        sys.exit(0)
    before = json.loads(BASELINE.read_text())
    changed = [key for key in before if now.get(key) != before[key]]
    added = [key for key in now if key not in before and not key.endswith('/mirrored')]
    print('CHANGED (must stay as approved): ' + ', '.join(changed) if changed else 'no existing look changed')
    print(f'new poses: {len(added)}' + ''.join(f'\n  {key}' for key in added))
    sys.exit(1 if changed else 0)
