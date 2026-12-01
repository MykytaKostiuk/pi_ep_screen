"""A daisy in the grass; its head and leaves droop or lift with the mood."""
import math

from .kit import PAPER, Art, mirrored, poly, stamp

WIDTH = 52


def stem(a, x, y):
    a.stroke((22, 54), (21.5, 42), (23, 36), (x, y + 8), width=3.4)


# The flower head hangs to one side when tired or sad, and stands tall otherwise.
HEAD = {'happy': (24, 19), 'sad': (31, 25), 'flat': (24, 20), 'surprised': (24, 19),
        'wink': (24, 19), 'relaxed': (26, 20), 'asleep': (32, 26), 'angry': (24, 20),
        'brave': (24, 19)}
# How far the leaves lift; negative numbers droop.
RISE = {'happy': 5, 'sad': -2, 'flat': 1, 'surprised': 9, 'wink': 5, 'relaxed': 3,
        'asleep': -2, 'angry': 7, 'brave': 8}
OPEN = ('.##.', '#o##', '####', '.##.')
HALF = ('....', '####', '#o##', '.##.')
EYES = {
    'happy': OPEN, 'brave': OPEN, 'sad': HALF, 'flat': HALF,
    'surprised': ('.##.', '#oo#', '#oo#', '.##.'),
    'relaxed': ('.##.', '####', '#..#'),
    'asleep': ('#..#', '####', '.##.'),
    'angry': ('#...', '###.', '####', '.##.'),
}
WINK = ('....', '####', '####')
BROWS = {  # left brow, mirrored for the right one
    'sad': ('..##', '##..'),
    'angry': ('##..', '..##'),
    'brave': ('####', '....'),
}
SMILE = ('##....##', '.##..##.', '..####..')
MOUTHS = {  # 8 columns
    'happy': SMILE, 'wink': SMILE,
    'sad': ('..####..', '.##..##.', '##....##'),
    'flat': ('.######.', '.######.'),
    'surprised': ('..####..', '..#oo#..', '..####..'),
    'relaxed': ('.#....#.', '..####..'),
    'asleep': ('...##...', '..#..#..', '...##...'),
    'angry': ('########', '#o#oo#o#', '########'),
    'brave': ('......##', '....###.', '.####...'),
}


def face(image, x, y, mood, top):
    """top: the eyes' first row, from the middle of the head."""
    lower = mood in BROWS
    for s, column in ((-1, x - 6), (1, x + 2)):
        rows = WINK if mood == 'wink' and s == 1 else EYES.get(mood, OPEN)
        stamp(image, column, y + top + lower, mirrored(rows) if s == 1 and mood == 'angry' else rows)
        if lower:
            rows = BROWS[mood]
            stamp(image, column, y + top - 2, rows if s == -1 else mirrored(rows))
    stamp(image, x - 4, y + top + 6, MOUTHS[mood])


def leaf(a, side, mood, base_y, length):
    """A leaf with a midrib."""
    bx, tx, ty = 22, 22 + side * length, base_y - RISE[mood]
    dx, dy = tx - bx, ty - base_y
    size = math.hypot(dx, dy)
    nx, ny = -dy / size, dx / size
    upper, lower = [], []
    for i in range(9):
        t = i / 8
        half = 6 * math.sin(math.pi * t)
        upper.append((bx + dx * t + nx * half, base_y + dy * t + ny * half))
        lower.append((bx + dx * t - nx * half, base_y + dy * t - ny * half))
    outer = upper + lower[::-1]
    poly(a, outer)
    mx, my = (bx + tx) / 2, (base_y + ty) / 2
    poly(a, [(mx + (px - mx) * .62, my + (py - my) * .52) for px, py in outer], PAPER)
    a.stroke((bx, base_y), (bx + dx * .7, base_y + dy * .7), width=1.1)


def draw(mood):
    a = Art(WIDTH)
    x, y = HEAD[mood]
    a.stroke((1, 52.4), (47, 52.4), width=1.6)  # ground with two tufts of grass
    for tuft in (7, 40):
        for lean, height in ((-2.5, 4.5), (0, 6), (2.5, 4)):
            a.stroke((tuft, 52), (tuft + lean, 52 - height), width=1.2)
    stem(a, x, y)
    for side in (-1, 1):
        leaf(a, side, mood, 46.5, 19)
    wilting = mood in ('sad', 'asleep')
    for i in range(10):  # ten petals; the lower ones hang longer when the flower wilts
        angle = 36 * i + 18
        dx, dy = math.cos(math.radians(angle)), math.sin(math.radians(angle))
        reach = 13 + (1.5 * dy if wilting else 0) + (.4 if mood == 'surprised' else 0)
        a.blob((x + reach * dx, y + reach * dy, 5.6, 3.8, angle), line=1.7)
    a.blob((x, y, 11, 11))
    image = a.result()
    face(image, x, y, mood, -4)
    return image


# name: (mood, arguments for draw)
POSES = {
    'standing': ('happy', {}),
}
