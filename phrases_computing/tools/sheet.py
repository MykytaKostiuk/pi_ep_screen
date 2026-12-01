"""One contact sheet of the screens of some phrases: uv run tools/sheet.py FIRST LAST OUT.png

Each phrase is a row of its three screens (2x), so that pictures and examples can be judged together.
"""
import sys

import common  # noqa: F401
from PIL import Image, ImageDraw

import renderer as r
from config import load_config
from phrases import load_phrases, screens
from preview import colour_image

first, last, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
phrases = load_phrases()
renderer = r.Renderer(load_config())
by_phrase = {}
for entry in screens(phrases):
    by_phrase.setdefault(entry[0], []).append(entry)
rows = [(position, phrase) for position, (phrase, *_) in enumerate(phrases, start=1) if first <= position <= last]
width, height, gap = 500, 244, 6
sheet = Image.new('RGB', (3 * width + 4 * gap, len(rows) * (height + gap) + gap), (90, 90, 90))
for row, (position, phrase) in enumerate(rows):
    for column, entry in enumerate(by_phrase[phrase]):
        image = colour_image(renderer.render(entry), (r.SCREEN_WIDTH, r.SCREEN_HEIGHT)).resize((width, height), Image.NEAREST)
        sheet.paste(image, (gap + column * (width + gap), gap + row * (height + gap)))
    ImageDraw.Draw(sheet).text((8, gap + row * (height + gap) + 232), f'#{position}', fill=(255, 255, 0))
sheet.save(out)
print(f'{len(rows)} phrases -> {out}')
