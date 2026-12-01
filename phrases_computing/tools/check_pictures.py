"""Check every picture: uv run tools/check_pictures.py [FIRST [LAST]]   (ranks 1 to 200)

Reports missing pictures, pictures without a phrase, text cut with "...", things drawn
over a picture, and drawing problems inside a picture. Exit code 1 if anything is found.
With ranks, only those phrases are checked (and missing pictures listed).
"""
import sys

import common  # noqa: F401  (sets the import path)
import pictures
import renderer as r
from config import load_config
from phrases import load_phrases, screens
from scenes.canvas import SCENES, draw_scene

first = int(sys.argv[1]) if len(sys.argv) > 1 else None
last = int(sys.argv[2]) if len(sys.argv) > 2 else first
only = first
phrases = load_phrases()
positions = {phrase: position for position, (phrase, *_) in enumerate(phrases, start=1)}
wanted = {phrase for phrase, position in positions.items() if only is None or first <= position <= last}
problems = []
for phrase in wanted:
    for number in (1, 2, 3):
        if (phrase, number) not in SCENES:
            problems.append(f'no picture: {phrase} (example {number})')
if only is None:
    problems += [f'picture without a phrase: {phrase} ({number})'
                 for phrase, number in sorted(SCENES) if phrase not in positions]

draw_line = r._draw_line
current = []


def checked_line(draw, y, text, font, x, max_width):
    if draw.textlength(text, font=font) > max_width:
        problems.append(f'{current[0]}: text is cut: {text}')
    draw_line(draw, y, text, font, x, max_width)


r._draw_line = checked_line
screen = r.Renderer(load_config())
box = (screen.picture_left, screen.picture_top, r.SCREEN_WIDTH, r.SCREEN_HEIGHT)
for entry in screens(phrases):
    phrase, number = entry[0], entry[3]
    if phrase not in wanted:
        continue
    current[:] = [f'{phrase} ({number})']
    layers = screen.render(entry)
    picture = pictures.draw_picture(phrase, number)
    if picture is None:
        continue
    problems += [f'{phrase} ({number}): {p}' for p in draw_scene(phrase, number).problems()]
    if any(layer.crop(box).tobytes() != part.tobytes() for layer, part in zip(layers, picture)):
        problems.append(f'picture is overlapped: {phrase} ({number})')
print('\n'.join(problems) or f'OK: {len(wanted)} phrases')
sys.exit(1 if problems else 0)
