"""Shared by the red characters (cherry and beetroot): leaves, shines and faces."""
import math

from .kit import PAPER, mirrored, poly, stamp

# Moods in which stalks and leaves droop, or stand up.
LOW, KEEN = ('sad', 'asleep'), ('surprised', 'angry', 'brave')

# White faces with black pupils. Patterns are the left side; angry eyes and brows are mirrored on the right.
OPEN = ('.oo.', 'oo#o', 'o##o', '.oo.')
HALF = ('....', 'oooo', 'o##o', '.oo.')
EYES = {
    'happy': OPEN, 'brave': OPEN, 'sad': HALF, 'flat': HALF,
    'surprised': ('.oooo.', 'oooooo', 'oo##oo', 'oo##oo', 'oooooo', '.oooo.'),
    'relaxed': ('....', '.oo.', 'o..o'),
    'asleep': ('....', 'o..o', '.oo.'),
    'angry': ('o...', 'ooo.', 'o##o', '.oo.'),
}
WINK = ('....', '.oo.', 'o..o')
BROWS = {
    'sad': ('..oo', 'oo..'),
    'angry': ('oo..', '..oo'),
    'brave': ('ooo.', '...o'),
}
SMILE = ('o....o', '.oooo.')
MOUTHS = {  # 6 columns
    'happy': SMILE, 'wink': SMILE,
    'sad': ('.oooo.', 'o....o'),
    'flat': ('.oooo.',),
    'surprised': ('..oo..', '.o##o.', '..oo..'),
    'relaxed': ('o....o', '.o..o.', '..oo..'),
    'asleep': ('..oo..',),
    'angry': ('.oooo.', 'oooooo', 'o....o'),
    'brave': ('....oo', '.ooo..'),
}
ZZZ = ('#####', '...#.', '..#..', '.#...', '#####')


def face(image, x, y, mood, apart):
    """x is the first column right of the middle, y the eyes' middle row, apart their distance from x."""
    for side, centre in ((-1, x - apart), (1, x + apart)):
        rows = WINK if mood == 'wink' and side == 1 else EYES.get(mood, OPEN)
        if side == 1 and mood == 'angry':
            rows = mirrored(rows)
        stamp(image, centre - len(rows[0]) // 2, y - (3 if mood == 'surprised' else 2), rows)
        if mood in BROWS:
            brow = BROWS[mood]
            stamp(image, centre - 2, y - 4, brow if side == -1 else mirrored(brow))
    stamp(image, x - 3, y + 5, MOUTHS[mood])


def letters(image, spots, flipped):
    """A sleeper's z letters at (left, top) spots; in a mirrored picture they move but still read."""
    for left, top in spots:
        stamp(image, image.width - left - len(ZZZ[0]) if flipped else left, top, ZZZ)


def shine(a, x, y, rx, ry, start, end):
    """A pale curve along an oval, from angle start to end."""
    angles = [math.radians(start + (end - start) * i / 8) for i in range(9)]
    a.stroke(*[(x + rx * math.cos(t), y + ry * math.sin(t)) for t in angles], width=1.9, fill=PAPER)


def leaf(a, start, end, width, rib=PAPER):
    """A pointed black leaf with a midrib."""
    (ax, ay), (bx, by) = start, end
    length = math.hypot(bx - ax, by - ay)
    ux, uy = (bx - ax) / length, (by - ay) / length
    steps = [i / 10 for i in range(11)]
    sides = [[(ax + ux * length * t - uy * s * width * math.sin(math.pi * t),
               ay + uy * length * t + ux * s * width * math.sin(math.pi * t)) for t in steps] for s in (1, -1)]
    poly(a, sides[0] + sides[1][::-1])
    a.stroke((ax + ux, ay + uy), (ax + ux * length * .72, ay + uy * length * .72), width=1.2, fill=rib)
