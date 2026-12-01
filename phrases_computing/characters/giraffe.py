"""A giraffe's head and long neck; ears and neck show the mood."""
import math

from .kit import PAPER, Art, mirrored, poly, stamp

WIDTH = 56
X = 28  # the middle of the neck where it leaves the picture


def patch(a, x, y, size):
    """An irregular many-cornered patch."""
    corners = ((-1, -.5), (-.2, -1), (.9, -.6), (1, .4), (.2, 1), (-.8, .6))
    poly(a, [(x + dx * size, y + dy * size) for dx, dy in corners])


# Ears: (left, right), each (how far below the middle of the skull, tilt; positive hangs down).
EARS = {
    'happy': ((-3, -18), (-3, -18)), 'sad': ((3, 34), (3, 34)), 'flat': ((-1, 6), (-1, 6)),
    'surprised': ((-4, -34), (-4, -34)), 'wink': ((-3, -18), (1, 22)),
    'relaxed': ((-2, -4), (-2, -4)), 'asleep': ((2, 28), (2, 28)),
    'angry': ((0, 16), (0, 16)), 'brave': ((-4, -26), (-4, -26)),
}
# Where the middle of the skull is: a proud neck reaches high, a tired one sinks.
HEAD = {'happy': (0, 13), 'sad': (-3, 17), 'flat': (0, 14), 'surprised': (0, 12), 'wink': (0, 13),
        'relaxed': (1, 14), 'asleep': (-6, 22), 'angry': (0, 15), 'brave': (0, 12)}
OPEN = ('.##.', '#o##', '####', '.##.')
HALF = ('....', '####', '#o##', '.##.')
EYES = {
    'happy': OPEN, 'brave': OPEN, 'sad': HALF, 'flat': HALF,
    'surprised': ('.##.', '#oo#', '#oo#', '.##.'),
    'relaxed': ('....', '.##.', '#..#'),
    'asleep': ('....', '#..#', '.##.'),
    'angry': ('#...', '###.', '####', '.##.'),
}
WINK = ('....', '####', '####')
BROWS = {  # left brow, mirrored for the right one
    'sad': ('..##', '##..'),
    'angry': ('##..', '..##'),
    'brave': ('####', '....'),
}
SMILE = ('##....##', '.######.')
MOUTHS = {  # 8 columns
    'happy': SMILE, 'wink': SMILE,
    'sad': ('.######.', '##....##'),
    'flat': ('.######.', '.######.'),
    'surprised': ('..####..', '..#oo#..', '..####..'),
    'relaxed': ('.#....#.', '..####..'),
    'asleep': ('...##...', '..#..#..', '...##...'),
    'angry': ('########', '#o#oo#o#', '########'),
    'brave': ('......##', '.#####..'),
}


def long_neck(a, points):
    """points run from below the picture up to the head; patches alternate along the way."""
    a.stroke(*points, width=15)
    a.stroke(*points, width=11.2, fill=PAPER)
    travelled, side = 3.0, -1
    for (ax, ay), (bx, by) in zip(points, points[1:]):
        length = math.hypot(bx - ax, by - ay)
        ux, uy = (bx - ax) / length, (by - ay) / length
        while travelled < length - 6:
            patch(a, ax + ux * travelled - uy * side * 3, ay + uy * travelled + ux * side * 3, 3.4)
            travelled, side = travelled + 7, -side
        travelled = max(travelled - length, 0)


def draw(mood, at=None, neck=None, join=11):
    """at is the middle of the skull; neck gives the points below it, from the bottom up."""
    a = Art(WIDTH)
    x, y = at or (X + HEAD[mood][0], HEAD[mood][1])
    long_neck(a, (neck or [(X, 57)]) + [(x, y + join)])
    for s in (-1, 1):  # two knobbed horns
        a.stroke((x + s * 3.5, y - 6), (x + s * 5, y - 9.5), width=2)
        a.oval(x + s * 5, y - 9.3, 2.2, 1.9)
    for s, (drop, tilt) in zip((-1, 1), EARS[mood]):
        a.blob((x + s * 12.5, y + drop, 6.2, 3.2, s * tilt), line=1.8)
    a.blob((x, y, 8.6, 8.2))
    a.blob((x, y + 9, 10, 6))
    image = a.result()
    x, y = round(x), round(y)
    for s, column in ((-1, x - 5), (1, x + 1)):
        rows = WINK if mood == 'wink' and s == 1 else EYES.get(mood, OPEN)
        top = y - 1 if mood in BROWS else y - 2
        stamp(image, column, top, mirrored(rows) if mood == 'angry' and s == 1 else rows)
        if mood in BROWS:
            rows = BROWS[mood]
            stamp(image, column, y - 4, rows if s == -1 else mirrored(rows))
    for left in (x - 5, x + 3):
        stamp(image, left, y + 7, ('##', '##'))  # nostrils
    stamp(image, x - 4, y + 10, MOUTHS[mood])
    return image


# name: (mood, arguments for draw)
POSES = {
    'upright': ('happy', {}),
    'leaning left': ('happy', {'at': (19, 15), 'neck': [(34, 57), (30, 44)]}),
    'leaning right': ('happy', {'at': (37, 15), 'neck': [(22, 57), (26, 44)]}),
    'bending down': ('happy', {'at': (37, 29), 'neck': [(10, 57), (11, 33), (21, 28)], 'join': 3}),
}
