"""Shapes and objects shared by the picture modules: houses, buses, hearts, suns and so on."""
import math

from PIL import Image

import characters
from . import props
from .canvas import BIG_FONT, FONT, INK, PAPER, RED, _silhouette


def _slack(s, left, right, y, sag=8):
    """A rope hanging loosely between two posts."""
    s.line((left, y - 8), (left, 51), width=2)
    s.line((right, y - 8), (right, 51), width=2)
    points = [(left + round((right - left) * i / 10), y + round(sag * (1 - ((i - 5) / 5) ** 2))) for i in range(11)]
    s.line(*points, width=2)


def _no(s, x, y, radius=11):
    """A red "forbidden" sign: an open ring with a bar across, so that what is inside stays visible."""
    s.d.ellipse([x - radius, y - radius, x + radius, y + radius], outline=RED, width=3)
    s.line((x - radius + 3, y + radius - 3), (x + radius - 3, y - radius + 3), width=3, fill=RED)


def _stairs(s, left, steps, step_width=16, step_height=8, bottom=52):
    """A staircase going up to the right: its steps are filled blocks."""
    for i in range(steps):
        s.box(left + i * step_width, bottom - (i + 1) * step_height + 1, s.width - 1, bottom, filled=True)


def _stops(s, left, top):
    """Organ stops: four knobs on rods, all pulled out as far as they go."""
    s.box(left, top, left + 14, top + 34, width=2)
    for i in range(4):
        y = top + 5 + i * 8
        s.line((left + 14, y), (left + 36, y), width=2)
        s.circle(left + 40, y, 3, filled=True)


def _two_goals(s, stone_x, first, second):
    """One stone (a solid dot) that reaches two goals, each a box with a word."""
    s.circle(stone_x, 28, 5, filled=True)
    s.arrow((stone_x + 7, 24), (stone_x + 30, 12), width=2)
    s.arrow((stone_x + 7, 32), (stone_x + 30, 44), width=2)
    for y, word in ((4, first), (36, second)):
        s.box(stone_x + 32, y, stone_x + 32 + max(34, s.text_width(word) + 8), y + 16, width=2)
        s.text(stone_x + 36, y + 2, word, FONT)


def _rocker(s, x, bottom=50):
    """A rocking chair about 30 wide and 40 high, with its curved runner on the ground."""
    s.line((x - 10, bottom - 40), (x - 10, bottom - 12), width=2)
    for y in (bottom - 36, bottom - 28, bottom - 20):
        s.line((x - 10, y), (x - 6, y))
    s.line((x - 10, bottom - 14), (x + 12, bottom - 14), width=2)
    s.line((x + 12, bottom - 14), (x + 12, bottom - 6), width=2)
    s.d.arc([x - 18, bottom - 14, x + 20, bottom + 2], 20, 160, fill=INK, width=2)


def _pine(s, x, bottom, size):
    """A fir tree with its trunk on (x, bottom)."""
    s.box(x - 1, bottom - 4, x, bottom, filled=True)
    for i in range(3):
        top = bottom - 4 - size + i * (size // 3)
        half = size // 3 + 3 + i * 2
        s.polygon([(x, top), (x - half, top + size // 2), (x + half, top + size // 2)], filled=True)


def _wall(s, left, right, top=0, bottom=51):
    """A brick wall: a box with courses of bricks, so that it reads as a building corner."""
    s.box(left, top, right, bottom, width=2)
    for row, y in enumerate(range(top + 6, bottom, 6)):
        s.line((left, y), (right, y))
        for x in range(left + 4 + (row % 2) * 6, right, 12):
            s.line((x, y), (x, y - 5))


def _suitcase(s, left, top):
    """A suitcase 26 wide and 18 high below its handle."""
    s.d.arc([left + 8, top - 6, left + 18, top + 4], 180, 360, fill=INK, width=2)
    s.box(left, top, left + 25, top + 17, width=2)
    s.line((left + 12, top), (left + 12, top + 17))


def _umbrella(s, x, y, radius=16, colour=RED):
    """An open umbrella with its top at y: a solid canopy and a handle."""
    s.d.pieslice([x - radius, y, x + radius, y + radius * 2], 180, 360, fill=colour)
    s.line((x, y + radius), (x, y + radius + 16), width=2)


def _pot(s, left, top, width=36, height=22, steam=True):
    """A cooking pot with two handles and steam above it."""
    s.box(left, top, left + width, top + height, width=2)
    s.line((left - 5, top + 4), (left, top + 4), width=2)
    s.line((left + width, top + 4), (left + width + 5, top + 4), width=2)
    if steam:
        for x in range(left + 8, left + width - 4, 10):
            s.line((x, top - 3), (x + 2, top - 8), (x, top - 13))


def _plug(s, x, y, flip=False):
    """A plug pointing right (or left if flip) with its cord, about 18 wide."""
    d = -1 if flip else 1
    s.box(min(x, x + d * 12), y - 5, max(x, x + d * 12), y + 5, filled=True)
    for dy in (-3, 3):
        s.line((x + d * 12, y + dy), (x + d * 18, y + dy), width=2)
    s.line((x, y), (x - d * 14, y + 6), (x - d * 22, y + 4), width=2)


def _battery(s, left, top, level, colour=INK):
    """A battery 30 wide and 16 high with 0 to 4 bars in it."""
    s.box(left, top, left + 29, top + 15, width=2)
    s.box(left + 30, top + 5, left + 32, top + 10, filled=True)
    for i in range(level):
        s.box(left + 4 + i * 6, top + 4, left + 8 + i * 6, top + 11, filled=True, colour=colour)


def _grey(s, left, top, right, bottom, text=''):
    """A box that is neither black nor white: filled with thin diagonal lines."""
    s.box(left, top, right, bottom, width=2)
    for k in range(left - (bottom - top), right, 4):
        x1, y1, x2, y2 = k, bottom - 1, k + (bottom - top), top + 1
        if x1 < left + 1:
            y1 -= left + 1 - x1
            x1 = left + 1
        if x2 > right - 1:
            y2 += x2 - (right - 1)
            x2 = right - 1
        if x1 < x2 and y1 > y2:
            s.line((x1, y1), (x2, y2))
    if text:
        width = s.text_width(text, BIG_FONT) + 4
        cx, cy = (left + right) // 2, (top + bottom) // 2
        s.d.rectangle([cx - width // 2, cy - 8, cx + width // 2, cy + 8], fill=PAPER)
        s.center(cx, cy - 8, text, BIG_FONT)


def _bell(s, x, top):
    """A bell with ringing marks, about 22 wide and 22 high."""
    s.polygon([(x - 4, top + 2), (x + 4, top + 2), (x + 11, top + 18), (x - 11, top + 18)], width=2)
    s.circle(x, top + 21, 2, filled=True)
    s.line((x - 17, top + 6), (x - 14, top + 10), width=1)
    s.line((x + 17, top + 6), (x + 14, top + 10), width=1)


def _hard_hat(s, x, y):
    """A hard hat about 28 wide and 14 high with its top at y."""
    s.d.pieslice([x - 14, y, x + 14, y + 28], 180, 360, fill=INK)
    s.line((x - 17, y + 14), (x + 17, y + 14), width=3)
    s.line((x, y), (x, y + 6), width=2, fill=PAPER)


def _hourglass(s, x, y, colour=INK):
    """An hourglass, 16 wide and 24 high, with its top at y."""
    s.polygon([(x - 8, y), (x + 8, y), (x, y + 12)], width=2)
    s.polygon([(x - 8, y + 24), (x + 8, y + 24), (x, y + 12)], width=2)
    s.line((x - 10, y), (x + 10, y), width=2)
    s.line((x - 10, y + 24), (x + 10, y + 24), width=2)
    s.polygon([(x - 3, y + 22), (x + 3, y + 22), (x, y + 16)], filled=True, colour=colour)


def _curtain(s, left, right):
    """A stage curtain: folds from the top, wider at the bottom."""
    for x in range(left, right, 4):
        s.line((x, 0), (x + (1 if left == 0 else -1), 52))


def _scale(s, x, top, tilt=0):
    """Scales: a post at x, with a beam that tilts by tilt pixels (left side lower if positive)."""
    s.line((x, top + 4), (x, top + 30), width=2)
    s.line((x - 14, top + 30), (x + 14, top + 30), width=3)
    s.line((x - 14, top + 4 + tilt), (x + 14, top + 4 - tilt), width=2)
    for side, drop in ((-14, tilt), (14, -tilt)):
        px = x + side
        s.line((px, top + 4 + drop), (px - 6, top + 14 + drop))
        s.line((px, top + 4 + drop), (px + 6, top + 14 + drop))
        s.line((px - 7, top + 14 + drop), (px + 7, top + 14 + drop), width=2)


def _squiggle(s, left, right, y):
    """A long wavy line, for a long story."""
    points = []
    for i, x in enumerate(range(left, right, 4)):
        points.append((x, y + (-5 if i % 2 else 5)))
    s.line(*points)


def _ball(s, x, y, radius=9):
    """A football: a circle with a dark patch in the middle."""
    s.circle(x, y, radius, width=2)
    s.polygon([(x, y - 4), (x + 4, y - 1), (x + 2, y + 4), (x - 2, y + 4), (x - 4, y - 1)], filled=True)


def _nutshell(s, x, y):
    """A nutshell, 38 wide, with its zigzag opening, around (x, y)."""
    s.d.ellipse([x - 19, y - 13, x + 19, y + 13], outline=INK, fill=PAPER, width=2)
    s.line((x - 17, y), (x - 9, y - 4), (x - 1, y + 4), (x + 7, y - 4), (x + 17, y), width=1)


def _plane(s, x, y, size=20):
    """A plane seen from above, nose to the right, about 2 * size wide."""
    s.line((x - size, y), (x + size, y), width=3)
    s.polygon([(x - 2, y), (x - size // 2, y - size // 2 - 2), (x + 2, y)], filled=True)
    s.polygon([(x - 2, y), (x - size // 2, y + size // 2 + 2), (x + 2, y)], filled=True)
    s.polygon([(x - size, y), (x - size - 4, y - 5), (x - size + 4, y)], filled=True)


def _knot(s, x, y):
    """A knot of rope: two loops crossing, with ends."""
    s.d.ellipse([x - 16, y - 9, x + 2, y + 9], outline=INK, width=3)
    s.d.ellipse([x - 2, y - 9, x + 16, y + 9], outline=INK, width=3)
    s.line((x - 24, y + 12), (x - 12, y + 4), width=3)
    s.line((x + 24, y + 12), (x + 12, y + 4), width=3)


def _bus(s, left, top):
    """A bus from the side, 62 wide and 24 high."""
    s.box(left, top, left + 61, top + 20, width=2)
    for x in range(left + 5, left + 55, 14):
        s.box(x, top + 4, x + 9, top + 11, width=1)
    for x in (left + 12, left + 48):
        s.circle(x, top + 21, 4, filled=True)


def _sun(s, x, y, radius, colour=INK, rays=True):
    """A sun with short rays around it."""
    s.circle(x, y, radius, filled=True, colour=colour)
    if rays:
        for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (-1, -1), (1, -1), (-1, 1)):
            scale = 0.7 if dx and dy else 1
            s.line((x + round(dx * (radius + 3) * scale), y + round(dy * (radius + 3) * scale)),
                   (x + round(dx * (radius + 6) * scale), y + round(dy * (radius + 6) * scale)))


def _boat(s, left, right, y):
    """A boat hull with its rim at y; the white inside covers what is behind it."""
    s.polygon([(left, y), (right, y), (right - 10, y + 12), (left + 10, y + 12)], width=2)


def _pressed_clock(s, x, y, radius=11):
    """A clock squeezed between two arrows: pressed for time."""
    s.clock(x, y, radius, (0, -radius + 3))
    s.arrow((x - radius - 14, y), (x - radius - 3, y), width=2)
    s.arrow((x + radius + 14, y), (x + radius + 3, y), width=2)


def _house(s, left, top, width=44):
    """A house with a door, from top to the ground (52)."""
    s.polygon([(left - 3, top + 14), (left + width // 2, top), (left + width + 3, top + 14)], width=2)
    s.box(left, top + 14, left + width, 51, width=2)
    s.box(left + width // 2 - 4, 36, left + width // 2 + 4, 51, filled=True)


def _key(s, left, top):
    """A key 24 wide and 9 high."""
    s.circle(left + 4, top + 4, 4, width=2)
    s.line((left + 8, top + 4), (left + 23, top + 4), width=2)
    s.line((left + 18, top + 4), (left + 18, top + 8))
    s.line((left + 22, top + 4), (left + 22, top + 8))


def _scissors(s, x, y):
    """Scissors cutting to the right, about 16 wide."""
    s.line((x, y - 5), (x + 16, y + 2), width=2)
    s.line((x, y + 5), (x + 16, y - 2), width=2)
    s.circle(x - 1, y - 6, 3)
    s.circle(x - 1, y + 6, 3)


def _phone(s, left, top, width=14, height=24):
    """A smartphone: a rounded rectangle with a screen."""
    s.d.rounded_rectangle([left, top, left + width, top + height], radius=3, outline=INK, fill=PAPER, width=2)
    s.line((left + 3, top + 4), (left + width - 3, top + 4))
    s.circle(left + width // 2, top + height - 3, 1)


def _spider(s, x, y):
    """A spider hanging on a thread from the top of the picture."""
    s.line((x, 0), (x, y - 3))
    s.circle(x, y, 3, filled=True)
    for dy in (-2, 0, 2, 4):
        s.line((x - 2, y + dy // 2), (x - 8, y + dy - 2))
        s.line((x + 2, y + dy // 2), (x + 8, y + dy - 2))


def _eye(s, x, y, closed=False):
    """An eye 26 wide, open or closed (a curved line with lashes)."""
    if closed:
        s.d.arc([x - 13, y - 8, x + 13, y + 8], 20, 160, fill=INK, width=2)
        for dx in (-8, 0, 8):
            s.line((x + dx, y + 6), (x + dx, y + 9))
    else:
        s.d.ellipse([x - 13, y - 7, x + 13, y + 7], outline=INK, fill=PAPER, width=2)
        s.circle(x, y, 4, filled=True)


def _heart(s, x, y, size, colour=RED):
    """A solid heart, 2 * size wide, with its top edge at y and its point at y + 2 * size."""
    s.circle(x - size // 2, y + size // 2, size // 2 + 1, filled=True, colour=colour)
    s.circle(x + size // 2, y + size // 2, size // 2 + 1, filled=True, colour=colour)
    s.polygon([(x - size - 1, y + size // 2 + 2), (x + size + 1, y + size // 2 + 2), (x, y + 2 * size)],
              filled=True, colour=colour)


def _countdown(s, x, y, numbers):
    """A few boxes with numbers counting down, the last one in red."""
    for i, number in enumerate(numbers):
        left = x + i * 18
        s.box(left, y, left + 14, y + 16, width=2, colour=RED if i == len(numbers) - 1 else INK)
        s.center(left + 8, y + 2, str(number), FONT)


def _tree(s, x, bottom=51, height=40):
    """A round-topped tree with its trunk on (x, bottom)."""
    s.line((x, bottom), (x, bottom - height // 2), width=4)
    s.d.ellipse([x - 14, bottom - height, x + 14, bottom - height // 2 + 6], outline=INK, fill=PAPER, width=2)


def _coin_stack(s, x, bottom, count):
    """A stack of coins, 26 wide, each 5 high."""
    for i in range(count):
        s.d.ellipse([x - 13, bottom - 6 - i * 5, x + 13, bottom - i * 5], outline=INK, fill=PAPER, width=1)


def _leaf(s, x, y, length=30, width=14):
    """A solid leaf with a light midrib, from its stem at (x, y) up to the right."""
    pts = []
    for i in range(0, 11):
        t = i / 10
        pts.append((x + length * t * 0.87 + width * 0.3 * math.sin(math.pi * t) * 0.5,
                    y - length * t * 0.5 - width * math.sin(math.pi * t) * 0.6))
    for i in range(10, -1, -1):
        t = i / 10
        pts.append((x + length * t * 0.87 - width * 0.3 * math.sin(math.pi * t) * 0.5,
                    y - length * t * 0.5 + width * math.sin(math.pi * t) * 0.6))
    s.polygon([(round(a), round(b)) for a, b in pts], filled=True)
    s.line((x, y), (round(x + length * 0.82), round(y - length * 0.46)), fill=PAPER)
    s.line((x - 4, y + 4), (x, y), width=2)


def _rising_sun(s, x, y, radius=14):
    """A half sun on the horizon at y, with rays."""
    s.d.pieslice([x - radius, y - radius, x + radius, y + radius], 180, 360, fill=RED)
    for dx, dy in ((-1, 0), (-1, -1), (0, -1), (1, -1), (1, 0)):
        s.line((x + dx * (radius + 3), y + dy * (radius + 3) - 1), (x + dx * (radius + 8), y + dy * (radius + 8) - 1))
    s.line((x - radius - 12, y), (x + radius + 12, y), width=2)


def _red_paw(s, x, y):
    """A red hand with four fingers and a thumb, about 14 wide: the hand of someone caught in the act."""
    s.circle(x, y + 7, 6, filled=True, colour=RED)
    for dx in (-6, -2, 2, 6):
        s.line((x + dx, y + 5), (x + dx, y - 3), width=3, fill=RED)
    s.line((x + 5, y + 8), (x + 11, y + 2), width=3, fill=RED)


def _shirt(s, x, y):
    """A T-shirt, 30 wide and 26 high, top left at (x, y)."""
    s.polygon([(x + 8, y), (x + 22, y), (x + 30, y + 8), (x + 25, y + 12), (x + 22, y + 9), (x + 22, y + 26),
               (x + 8, y + 26), (x + 8, y + 9), (x + 5, y + 12), (x, y + 8)], width=2)


def _sailing(s, x, y):
    """A ship with a sail, about 34 wide, its hull on y."""
    s.polygon([(x - 16, y), (x + 16, y), (x + 8, y + 9), (x - 8, y + 9)], filled=True)
    s.line((x, y), (x, y - 24), width=2)
    s.polygon([(x + 2, y - 24), (x + 2, y - 4), (x + 16, y - 4)], width=2)


def props_star(s, x, y):
    props.star(s, x, y, RED)


def _notes(s, x, y):
    """Two musical notes joined by a beam, about 16 wide."""
    s.circle(x, y + 12, 3, filled=True)
    s.circle(x + 12, y + 10, 3, filled=True)
    s.line((x + 3, y + 12), (x + 3, y), width=2)
    s.line((x + 15, y + 10), (x + 15, y - 2), width=2)
    s.line((x + 3, y), (x + 15, y - 2), width=3)


def _rain(s, x, y, count, step=7, length=6):
    """Slanted rain drops, count of them in a row, from (x, y)."""
    for i in range(count):
        s.line((x + i * step, y), (x + i * step - 2, y + length))


def _hat(s, x, y, colour=INK):
    """A hat with a brim, 24 wide and 12 high, its top at y."""
    s.d.pieslice([x - 7, y, x + 7, y + 14], 180, 360, fill=colour)
    s.box(x - 7, y + 7, x + 7, y + 8, filled=True, colour=colour)
    s.line((x - 12, y + 10), (x + 12, y + 10), width=3, fill=colour)


def _sold(s, x, y):
    """A red board on a post reading SOLD, 30 wide."""
    s.line((x, y + 12), (x, y + 38), width=2)
    s.box(x - 15, y, x + 15, y + 14, filled=True, colour=RED)
    s.center(x, y + 1, 'SOLD', FONT, fill=PAPER)


def _heart_red(s, x, y, size):
    from .pictures_01 import _heart
    _heart(s, x, y, size)


def _barn_wifi(s, x, y):
    """A wifi sign: three arcs over a dot, about 24 wide, bottom at y."""
    for r in (6, 12, 18):
        s.d.arc([x - r, y - r, x + r, y + r], 225, 315, fill=RED, width=3)
    s.circle(x, y, 2, filled=True, colour=RED)


def _heart_small(s, x, y):
    s.circle(x - 2, y, 2, filled=True, colour=RED)
    s.circle(x + 2, y, 2, filled=True, colour=RED)
    s.polygon([(x - 4, y + 1), (x + 4, y + 1), (x, y + 6)], filled=True, colour=RED)


def _grapes(s, x, y, colour=RED):
    """A bunch of grapes about 14 wide hanging from (x, y)."""
    s.line((x, y - 8), (x, y))
    for row, count in enumerate((3, 2, 1)):
        for i in range(count):
            s.circle(x - (count - 1) * 3 + i * 6, y + 3 + row * 5, 3, filled=True, colour=colour)


def _ticket(s, left, top, text):
    """A ticket 40 wide and 20 high with a notch on each side."""
    s.box(left, top, left + 40, top + 20, width=2)
    s.circle(left, top + 10, 3, filled=False)
    s.circle(left + 40, top + 10, 3, filled=False)
    s.d.rectangle([left - 3, top + 7, left, top + 13], fill=PAPER)
    s.d.rectangle([left + 40, top + 7, left + 43, top + 13], fill=PAPER)
    s.center(left + 20, top + 4, text, FONT)


def _train_1(s, left, top):
    """A train car 44 wide and 22 high with windows and wheels."""
    s.d.rounded_rectangle([left, top, left + 44, top + 18], radius=4, outline=INK, fill=PAPER, width=2)
    for x in (left + 6, left + 18, left + 30):
        s.box(x, top + 4, x + 7, top + 9)
    for x in (left + 10, left + 34):
        s.circle(x, top + 20, 3, filled=True)


def _vine(s, left, right, y):
    """A wavy vine across the picture with grapes hanging from it."""
    s.line(*[(x, y + (1 if (x // 8) % 2 else -1)) for x in range(left, right, 4)], width=2)


def _ring(s, x, y, radius, width=3, colour=RED):
    """An open ring, so that what is inside stays visible."""
    s.d.ellipse([x - radius, y - radius, x + radius, y + radius], outline=colour, width=width)


def _cloud_1(s, x, y, width=34):
    """A cloud 'width' wide whose flat bottom is at y + 10."""
    s.d.ellipse([x, y + 2, x + width // 2 + 4, y + 10], outline=INK, fill=PAPER, width=2)
    s.d.ellipse([x + width // 2 - 4, y + 2, x + width, y + 10], outline=INK, fill=PAPER, width=2)
    s.d.ellipse([x + 6, y - 4, x + width - 8, y + 8], outline=INK, fill=PAPER, width=2)
    s.d.rectangle([x + 8, y + 5, x + width - 8, y + 8], fill=PAPER)


def _back_arrow(s, x, y, radius):
    """A red arc over a clock, with the arrow head at its left end: back in time."""
    s.d.arc([x - radius, y - radius, x + radius, y + radius], 200, 340, fill=RED, width=3)
    a = math.radians(200)
    px, py = x + radius * math.cos(a), y + radius * math.sin(a)
    ux, uy = math.sin(a), -math.cos(a)
    s.d.polygon([(px + 7 * ux, py + 7 * uy), (px - 5 * uy, py + 5 * ux), (px + 5 * uy, py - 5 * ux)], fill=RED)


def _bunting(s, left, right, y):
    """A string of small flags from left to right, sagging in the middle."""
    s.line((left, y), ((left + right) // 2, y + 4), (right, y))
    for x in range(left + 6, right - 4, 10):
        sag = 4 - abs((x - (left + right) // 2)) * 4 // max((right - left) // 2, 1)
        s.polygon([(x - 3, y + sag), (x + 3, y + sag), (x, y + sag + 8)], filled=True)


def _bolt(s, x, y, height=22, colour=RED):
    """A lightning bolt (thunder) with its top at y, about height * 0.5 wide."""
    w = height // 2
    s.polygon([(x + w // 2, y), (x - w // 2, y + height * 6 // 10), (x, y + height * 6 // 10),
               (x - w // 3, y + height), (x + w // 2 + 2, y + height * 4 // 10), (x + 2, y + height * 4 // 10)],
              filled=True, colour=colour)


def _easel(s, left, top, sheet=True):
    """A drawing board on legs, 34 wide, with a sheet on it."""
    s.line((left + 17, top + 26), (left + 4, 51), width=2)
    s.line((left + 17, top + 26), (left + 30, 51), width=2)
    s.box(left, top, left + 34, top + 26, width=2)
    if sheet:
        s.line((left + 6, top + 8), (left + 24, top + 8))
        s.line((left + 6, top + 14), (left + 28, top + 14))
        s.line((left + 6, top + 20), (left + 18, top + 20))


def _book(s, x, y):
    """A closed book lying flat, 30 wide, with its top at y."""
    s.box(x, y, x + 30, y + 10, width=2)
    s.line((x + 3, y + 4), (x + 27, y + 4))
    s.line((x + 3, y + 7), (x + 27, y + 7))


def _trident(s, x, top, height=30):
    """A red pitchfork standing on the ground at x."""
    s.line((x, top + 6), (x, top + height), width=3, fill=RED)
    s.line((x - 5, top), (x - 5, top + 8), (x + 5, top + 8), (x + 5, top), width=2, fill=RED)
    s.line((x, top - 1), (x, top + 8), width=2, fill=RED)


def _cup_1(s, x, top):
    """A coffee cup 20 wide with steam."""
    s.box(x, top, x + 18, top + 14, width=2)
    s.d.arc([x + 14, top + 2, x + 24, top + 11], 270, 90, fill=INK, width=2)
    s.line((x - 2, top + 17), (x + 20, top + 17), width=2)
    for dx in (5, 12):
        s.line((x + dx, top - 2), (x + dx + 2, top - 6), (x + dx, top - 10))


def _bang(s, x, y, height=12):
    """A red exclamation bar with its dot."""
    s.line((x, y), (x, y + height - 6), width=3, fill=RED)
    s.circle(x, y + height, 1, filled=True, colour=RED)


def _bars(s, left, heights, line_y, base=51):
    """Bars standing on the base line; each one is filled if it reaches the red line at line_y."""
    for i, h in enumerate(heights):
        x = left + i * 13
        reaches = base - h <= line_y
        s.box(x, base - h, x + 9, base, filled=reaches, width=2)
    s.line((left - 4, line_y), (left + len(heights) * 13, line_y), width=2, fill=RED)


def _loaf(s, x, y, width=30):
    """A loaf of bread with cuts."""
    s.d.rounded_rectangle([x, y, x + width, y + 12], radius=5, outline=INK, fill=PAPER, width=2)
    for dx in range(8, width - 4, 8):
        s.line((x + dx, y + 2), (x + dx - 3, y + 8))


def _apple(s, x, y, bad=False):
    """An apple 14 wide (red and solid when bad, with a worm hole)."""
    if bad:
        s.circle(x, y, 7, filled=True, colour=RED)
        s.circle(x + 2, y + 1, 1, filled=True, colour=PAPER)
        s.circle(x + 2, y + 1, 1, filled=True, colour=PAPER)
    else:
        s.circle(x, y, 7, width=2)
    s.line((x, y - 7), (x + 2, y - 11), width=2)


def _fish(s, x, y, colour=RED):
    """A solid fish about 22 wide, nose to the right, with a white eye."""
    s.d.ellipse([x - 10, y - 6, x + 8, y + 6], fill=colour)
    s.polygon([(x - 8, y), (x - 16, y - 6), (x - 16, y + 6)], filled=True, colour=colour)
    s.d.point((x + 4, y - 2), fill=PAPER)


def _trophy(s, x, top):
    """A trophy cup 22 wide and 28 high."""
    s.polygon([(x - 11, top), (x + 11, top), (x + 7, top + 14), (x - 7, top + 14)], filled=True)
    s.d.arc([x - 17, top + 1, x - 7, top + 11], 90, 270, fill=INK, width=2)
    s.d.arc([x + 7, top + 1, x + 17, top + 11], 270, 90, fill=INK, width=2)
    s.line((x, top + 14), (x, top + 22), width=3)
    s.box(x - 8, top + 22, x + 8, top + 27, filled=True)


def _burst(s, x, y, inner=5, outer=12, colour=RED):
    """A solid red explosion: a spiky star centred on (x, y)."""
    points = []
    for i in range(16):
        angle = i * math.pi / 8
        radius = outer if i % 2 == 0 else inner
        points.append((x + round(radius * math.cos(angle)), y + round(radius * math.sin(angle))))
    s.polygon(points, filled=True, colour=colour)


def _sheep(s, x, bottom, black=False):
    """A sheep about 26 wide and 18 high, facing left; black when black is set."""
    fill = INK if black else PAPER
    for dx, dy, r in ((-4, -9, 6), (4, -9, 6), (0, -12, 6), (-8, -4, 5), (8, -4, 5)):
        s.circle(x + dx, bottom + dy, r, filled=black, width=2)
    s.d.ellipse([x - 8, bottom - 14, x + 8, bottom - 3], fill=fill)
    s.circle(x - 13, bottom - 10, 4, filled=True)
    s.line((x - 5, bottom - 3), (x - 5, bottom), width=2)
    s.line((x + 5, bottom - 3), (x + 5, bottom), width=2)


def _dark(s, left, top, right, bottom):
    """A dark patch: a filled box."""
    s.box(left, top, right, bottom, filled=True)


def _bridge(s, left, right, y):
    """A small bridge over a river: an arch with the water under it."""
    s.d.arc([left, y - 10, right, y + 14], 180, 360, fill=INK, width=2)
    s.line((left - 8, y + 2), (right + 8, y + 2), width=2)
    for x in range(left - 8, right + 8, 8):
        s.d.arc([x, y + 8, x + 8, y + 14], 180, 360, fill=INK)


def _cup_2(s, x, top):
    """A trophy cup 28 wide and 20 high."""
    s.polygon([(x - 8, top), (x + 8, top), (x + 6, top + 10), (x - 6, top + 10)], width=2)
    s.d.arc([x - 14, top + 1, x - 5, top + 8], 90, 270, fill=INK, width=2)
    s.d.arc([x + 5, top + 1, x + 14, top + 8], 270, 90, fill=INK, width=2)
    s.line((x, top + 10), (x, top + 16), width=2)
    s.box(x - 6, top + 16, x + 6, top + 19, filled=True)


def _gear(s, x, y, radius, colour=INK):
    """A cog wheel."""
    for k in range(8):
        a = k * math.pi / 4
        s.line((x + round(radius * math.cos(a)), y + round(radius * math.sin(a))),
               (x + round((radius + 3) * math.cos(a)), y + round((radius + 3) * math.sin(a))),
               width=3, fill=colour)
    s.circle(x, y, radius, width=3, colour=colour)
    s.circle(x, y, 2, filled=True, colour=colour)


def _books(s, left, bottom, count=3, width=34):
    """A stack of books, each 7 high."""
    for i in range(count):
        top = bottom - 7 * (i + 1)
        shift = (i % 2) * 3
        s.box(left + shift, top, left + shift + width, top + 7, width=2)
        s.line((left + shift + 5, top + 3), (left + shift + 12, top + 3))


def _cloud_2(s, x, y):
    """A cloud about 44 wide."""
    for dx, dy, r in ((-12, 3, 8), (0, -2, 10), (13, 3, 8)):
        s.circle(x + dx, y + dy, r, filled=True)
    s.box(x - 12, y + 3, x + 13, y + 11, filled=True)


def _train_2(s, left, top):
    """A little steam train, 52 wide and 28 high."""
    s.box(left, top + 6, left + 51, top + 22, width=2)
    s.box(left + 30, top, left + 51, top + 6, width=2)
    s.box(left + 4, top, left + 9, top + 6, filled=True)
    for x in (left + 36, left + 44):
        s.box(x, top + 10, x + 4, top + 15)
    for x in (left + 9, left + 26, left + 42):
        s.circle(x, top + 24, 3, filled=True)


def _target(s, x, y, radius):
    """A target with a red bullseye."""
    s.circle(x, y, radius, width=2)
    s.circle(x, y, radius * 2 // 3)
    s.circle(x, y, max(radius // 3, 2), filled=True, colour=RED)


def _potato(s, x, y, colour=RED):
    """A hot potato, 28 wide and 18 high, with steam."""
    s.d.ellipse([x - 14, y - 9, x + 14, y + 9], fill=colour)
    for dx, dy in ((-5, -2), (4, 2), (7, -4)):
        s.circle(x + dx, y + dy, 1, filled=True, colour=PAPER)
    for dx in (-6, 2, 9):
        s.line((x + dx, y - 12), (x + dx + 2, y - 16), (x + dx, y - 20))


def _tower(s, left, top, width=24):
    """An ivory tower from top to the ground, with a window and a pennant."""
    s.box(left, top, left + width, 51, width=2)
    for x in range(left, left + width - 3, 8):
        s.box(x, top - 4, x + 4, top, filled=True)
    s.box(left + width // 2 - 3, top + 8, left + width // 2 + 3, top + 16, width=1)
    s.line((left + width // 2, top - 4), (left + width // 2, top - 12))
    s.polygon([(left + width // 2, top - 12), (left + width // 2 + 8, top - 9), (left + width // 2, top - 6)],
              filled=True, colour=RED)


def _flag(s, x, top, bottom=51):
    """A pole with a red flag."""
    s.line((x, top), (x, bottom), width=2)
    s.polygon([(x, top), (x + 18, top + 4), (x, top + 12)], filled=True, colour=RED)


def _castle(s, left, top, width=26):
    """A small fort with battlements and a flag."""
    s.box(left, top, left + width, 51, width=2)
    for x in range(left, left + width - 3, 8):
        s.box(x, top - 4, x + 4, top, filled=True)
    s.box(left + width // 2 - 3, 38, left + width // 2 + 3, 51, filled=True)
    s.line((left + width // 2, top - 4), (left + width // 2, top - 14))
    s.polygon([(left + width // 2, top - 14), (left + width // 2 + 9, top - 11), (left + width // 2, top - 8)],
              filled=True, colour=RED)


def _tilted(s, name, mood, pose, angle, cx, cy):
    """A character turned by angle degrees (counter-clockwise) around its centre, centred on (cx, cy)."""
    art = characters.draw(name, mood, pose).convert('L')
    first, top, last, bottom = art.point(lambda v: 255 if v != PAPER else 0).getbbox()
    art = art.crop((first, top, last, bottom))
    art = art.rotate(angle, resample=Image.NEAREST, expand=True, fillcolor=PAPER)
    mask = _silhouette(art)
    s.image.paste(art, (round(cx - art.width / 2), round(cy - art.height / 2)), mask)


def _cross(s, x, y, size=6):
    """A solid red cross."""
    s.cross(x, y, size, 3)
    s.line((x - size, y - size), (x + size, y + size), width=3, fill=RED)
    s.line((x - size, y + size), (x + size, y - size), width=3, fill=RED)


def _bird(s, x, y, flip):
    """A bird standing on a branch, facing left if flip."""
    d = -1 if flip else 1
    s.d.ellipse([x - 8, y - 14, x + 8, y], fill=INK)
    s.circle(x + 6 * d, y - 17, 5, filled=True)
    s.d.polygon([(x + 10 * d, y - 19), (x + 16 * d, y - 16), (x + 10 * d, y - 14)], fill=INK)
    s.line((x - 6 * d, y - 4), (x - 16 * d, y + 1), width=3)
    s.line((x - 2, y), (x - 2, y + 4))
    s.line((x + 3, y), (x + 3, y + 4))


def _dashed_arc(s, box, start, end, step=22, dash=12):
    for angle in range(start, end, step):
        s.d.arc(box, angle, min(angle + dash, end), fill=INK, width=1)


def _dashed(s, a, b, dash=3, gap=3):
    length = max(math.dist(a, b), 1)
    step = 0.0
    while step < length:
        end = min(step + dash, length)
        s.line((round(a[0] + (b[0] - a[0]) * step / length), round(a[1] + (b[1] - a[1]) * step / length)),
               (round(a[0] + (b[0] - a[0]) * end / length), round(a[1] + (b[1] - a[1]) * end / length)))
        step += dash + gap


def _cloud_3(s, x, y, width=44, height=16):
    """A cloud with its middle at (x, y)."""
    parts = [(x - width // 2, y - height // 4, x - width // 6, y + height // 2),
             (x - width // 3, y - height // 2, x + width // 8, y + height // 2),
             (x - width // 12, y - height // 2 - 2, x + width // 3, y + height // 2),
             (x + width // 6, y - height // 4, x + width // 2, y + height // 2)]
    for a, b, c, e in parts:
        s.d.ellipse([a, b, c, e], fill=INK)
    for a, b, c, e in parts:
        s.d.ellipse([a + 2, b + 2, c - 2, e - 2], fill=PAPER)
    for a, b, c, e in parts:
        s.d.ellipse([a + 2, b + 2, c - 2, e - 2], fill=PAPER)
    s.d.rectangle([x - width // 2 + 6, y + height // 4, x + width // 2 - 6, y + height // 2 - 2], fill=PAPER)
    s.line((x - width // 2 + 6, y + height // 2), (x + width // 2 - 6, y + height // 2), width=2)


def _red_question(s, x, y):
    """A big red question mark, its top at y."""
    s.d.arc([x - 6, y, x + 6, y + 12], 180, 90, fill=RED, width=3)
    s.line((x, y + 12), (x, y + 15), width=3, fill=RED)
    s.box(x - 1, y + 19, x + 1, y + 21, filled=True, colour=RED)


def _vase(s, x, top):
    """A vase with its middle at x, 26 high."""
    s.polygon([(x - 5, top), (x + 5, top), (x + 5, top + 6), (x + 13, top + 14), (x + 8, top + 26),
               (x - 8, top + 26), (x - 13, top + 14), (x - 5, top + 6)], width=3)


def _red_plug(s, x, y, flip=False):
    """A plug like _plug, with a red body."""
    d = -1 if flip else 1
    s.box(min(x, x + d * 12), y - 5, max(x, x + d * 12), y + 5, filled=True, colour=RED)
    for dy in (-3, 3):
        s.line((x + d * 12, y + dy), (x + d * 18, y + dy), width=2)


def _question(s, x, y, size=8, colour=RED):
    """A thick drawn question mark, centred on x, top at y."""
    s.d.arc([x - size, y, x + size, y + 2 * size - 2], 180, 80, fill=colour, width=3)
    s.line((x, y + 2 * size - 2), (x, y + 2 * size + 3), width=3, fill=colour)
    s.box(x - 1, y + 2 * size + 7, x + 1, y + 2 * size + 9, filled=True, colour=colour)


def _star(s, x, y, radius, colour=RED):
    """A solid five-pointed star."""
    points = []
    for i in range(10):
        angle = -math.pi / 2 + i * math.pi / 5
        r = radius if i % 2 == 0 else radius * 0.45
        points.append((x + r * math.cos(angle), y + r * math.sin(angle)))
    s.d.polygon(points, fill=colour)


def _ghost(s, left, top, w=26, h=34):
    """A white sheet ghost with two eyes and a wavy hem."""
    s.d.arc([left, top, left + w, top + w], 180, 360, fill=INK, width=2)
    s.line((left, top + w // 2), (left, top + h))
    s.line((left + w, top + w // 2), (left + w, top + h))
    pts = [(left, top + h)]
    for i in range(1, 5):
        pts.append((left + i * w // 4, top + h - 4 if i % 2 else top + h))
    s.line(*pts, width=1)
    for dx in (8, 18):
        s.circle(left + dx, top + 13, 2, filled=True)


def _bone(s, x, y, w=18):
    """A red bone lying at (x, y), centred."""
    s.line((x - w // 2, y), (x + w // 2, y), width=3, fill=RED)
    for dx in (-w // 2, w // 2):
        for dy in (-2, 2):
            s.circle(x + dx, y + dy, 2, filled=True, colour=RED)


def _rock(s, x, bottom, w=22, h=14, lift=0):
    """A rounded, bumpy rock sitting on bottom (raised by lift), centred on x."""
    b = bottom - lift
    pts = [(x - w // 2, b), (x - w // 2 - 1, b - h // 2), (x - w // 4, b - h + 3), (x - 2, b - h),
           (x + w // 4, b - h + 2), (x + w // 2, b - h // 2), (x + w // 2 - 1, b)]
    s.polygon(pts, width=2)
    s.line((x - 3, b - h // 2), (x + 1, b - h // 2 + 3))


def _crack(s, x, y, r):
    s.line((x - 2, y - r + 1), (x + 3, y - r // 2), (x - 3, y), (x + 3, y + r // 2), (x - 1, y + r - 1),
           width=2, fill=RED)


def _lamb(s, x, bottom, black=False, right=False):
    """A small sheep about 22 wide and 14 high, facing left (or right); black when black is set."""
    sign = 1 if right else -1
    for dx, dy, r in ((-4, -10, 4), (3, -10, 4), (-1, -12, 4), (-7, -6, 3), (7, -6, 3)):
        s.circle(x + dx, bottom + dy, r, filled=black, width=1)
    s.d.ellipse([x - 7, bottom - 13, x + 7, bottom - 5], fill=INK if black else PAPER)
    s.circle(x + sign * 11, bottom - 10, 3, filled=True)
    s.line((x - 4, bottom - 5), (x - 4, bottom), width=2)
    s.line((x + 4, bottom - 5), (x + 4, bottom), width=2)


def _bruise(s, x, y, rx, ry):
    """A bruise: a red patch with a dark centre."""
    s.d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=RED)
    s.d.ellipse([x - rx // 2, y - ry // 2, x + rx // 2, y + ry // 2], fill=INK)


def _wait_snail(s, x, bottom):
    """A big snail about 44 wide, facing right."""
    s.line((x - 22, bottom), (x + 16, bottom), width=3)
    s.line((x + 16, bottom), (x + 20, bottom - 10), width=3)
    s.circle(x - 4, bottom - 13, 12, width=3)
    s.circle(x - 4, bottom - 13, 6, width=2)
    s.line((x + 19, bottom - 12), (x + 19, bottom - 20), width=2)
    s.line((x + 24, bottom - 12), (x + 27, bottom - 20), width=2)
