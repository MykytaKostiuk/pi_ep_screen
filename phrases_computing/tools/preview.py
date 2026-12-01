"""Draw one picture and look at it: uv run tools/preview.py "Take it easy" 2 OUT_DIR

Prints the problems the automatic check finds, and saves two PNGs in OUT_DIR:
  <n>-picture.png  the 150x53 picture enlarged 6 times (black ink, red ink)
  <n>-screen.png   the whole 250x122 screen, enlarged 3 times, as the panel shows it
Open the PNGs with the Read tool to look at them.
"""
import sys
from pathlib import Path

import common  # noqa: F401
from PIL import Image

import pictures
import renderer as r
from config import load_config
from phrases import load_phrases, screens
from scenes.canvas import draw_scene

BLACK, RED_INK, PAPER = (0, 0, 0), (178, 36, 32), (232, 232, 224)


def colour_image(layers, size):
    image = Image.new('RGB', size, PAPER)
    for layer, colour in zip(layers, (BLACK, RED_INK)):
        image.paste(colour, mask=layer.point(lambda v: 255 if v == 0 else 0, '1'))
    return image


def main(phrase, number, out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    phrases = load_phrases()
    entry = next(e for e in screens(phrases) if e[0] == phrase and e[3] == number)
    scene = draw_scene(phrase, number)
    if scene is None:
        print(f'no picture for "{phrase}" example {number}')
    else:
        for problem in scene.problems():
            print(f'PROBLEM: {problem}')
        small = colour_image(pictures.draw_picture(phrase, number), (150, 53))
        small.resize((900, 318), Image.NEAREST).save(out / f'{number}-picture.png')
    cut = []
    draw_line = r._draw_line

    def checked(draw, y, text, font, x, max_width):
        if draw.textlength(text, font=font) > max_width:
            cut.append(text)
        draw_line(draw, y, text, font, x, max_width)

    r._draw_line = checked
    try:
        layers = r.Renderer(load_config()).render(entry)
    finally:
        r._draw_line = draw_line
    for text in cut:
        print(f'PROBLEM: text is cut: {text}')
    screen = colour_image(layers, (r.SCREEN_WIDTH, r.SCREEN_HEIGHT))
    screen.resize((750, 366), Image.NEAREST).save(out / f'{number}-screen.png')
    print(f'saved {out}/{number}-picture.png and {number}-screen.png')


if __name__ == '__main__':
    main(sys.argv[1], int(sys.argv[2]), sys.argv[3])
