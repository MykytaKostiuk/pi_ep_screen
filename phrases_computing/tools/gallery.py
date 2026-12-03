"""Pictures only, many on one sheet: uv run tools/gallery.py LIST.json OUT_PREFIX

LIST.json holds [[function name, old, new], ...] as written by a rebalance, or [[phrase, number], ...].
Pictures are 2x with a caption; 24 to a sheet.
"""
import json
import sys

import common  # noqa: F401
from PIL import Image, ImageDraw

import pictures
from preview import colour_image
from scenes import canvas

items = json.load(open(sys.argv[1]))
by_name = {function.__name__: key for key, function in canvas.SCENES.items()}
keys = []
for item in items:
    key = by_name.get(item[0]) if isinstance(item[0], str) and item[0] in by_name else tuple(item[:2])
    if key in canvas.SCENES:
        keys.append((key, item))
cell_w, cell_h = 312, 132
columns, per_sheet = 4, 24
for sheet_number in range(0, len(keys), per_sheet):
    part = keys[sheet_number:sheet_number + per_sheet]
    rows = (len(part) + columns - 1) // columns
    sheet = Image.new('RGB', (columns * cell_w, rows * cell_h), (90, 90, 90))
    draw = ImageDraw.Draw(sheet)
    for index, ((phrase, number), item) in enumerate(part):
        picture = colour_image(pictures.draw_picture(phrase, number), (150, 53)).resize((300, 106), Image.NEAREST)
        x, y = (index % columns) * cell_w + 6, (index // columns) * cell_h + 4
        sheet.paste(picture, (x, y + 14))
        label = f'{phrase[:26]} {number}' + (f'  {item[1]}>{item[2]}' if len(item) > 2 else '')
        draw.text((x, y), label, fill=(255, 255, 0))
    sheet.save(f'{sys.argv[2]}{sheet_number // per_sheet + 1}.png')
print(len(keys), 'pictures')
