"""A natural hare sitting and facing the reader; its ears show the mood."""
import math

from .kit import PAPER, Art, mirrored, stamp

WIDTH = 52


# Ears: (tilt of the left one, tilt of the right one, how far from the middle they grow).
# 0 is straight up, 90 flat to the side, more than 90 hanging down.
EARS = {
    'happy': (14, 14, 6), 'sad': (128, 128, 8), 'flat': (45, 45, 7), 'surprised': (4, 4, 5),
    'wink': (12, 55, 6), 'relaxed': (28, 28, 6), 'asleep': (108, 108, 8), 'angry': (58, 58, 5),
    'brave': (6, 6, 6),
}
# Eyes: (top row, left eye); the right eye is the same pattern, mirrored for 'angry' only.
OPEN = (20, ('.##.', '#o##', '####', '####', '.##.'))
EYES = {
    'happy': OPEN, 'brave': OPEN,
    'sad': (22, ('####', '#o##', '.##.')),
    'flat': (22, ('####', '#o##', '.##.')),
    'surprised': (20, ('.##.', '#oo#', '#o##', '#oo#', '.##.')),
    'relaxed': (21, ('.###.', '##.##', '#...#')),
    'asleep': (21, ('#...#', '##.##', '.###.')),
    'angry': (21, ('#...', '###.', '####', '.##.')),
}
WINK = (22, ('#####', '#####'))
# Brows of the left eye: (left column, top row, pattern), mirrored for the right one.
BROWS = {
    'sad': (18, 18, ('...##', '.###.', '##...')),
    'angry': (18, 17, ('##...', '.###.', '...##')),
    'brave': (18, 17, ('#####', '#####')),
}
SMILE = ('##....##', '.##..##.', '..####..')
MOUTHS = {  # 8 columns, 22 to 29, from row 30
    'happy': SMILE, 'wink': SMILE,
    'relaxed': ('##.##.##', '.##..##.'),
    'sad': ('..####..', '.##..##.', '##....##'),
    'flat': ('.######.', '.######.'),
    'surprised': ('..####..', '.##..##.', '.##..##.', '..####..'),
    'asleep': ('...##...', '..#..#..', '...##...'),
    'angry': ('########', '#o#oo#o#', '#o#oo#o#', '########'),
    'brave': ('......##', '....###.', '.#####..'),
}


def ear(a, x, y, length, angle):
    """A long ear with a black tip, growing from (x, y); angle 0 points up, 90 right."""
    ux, uy = math.sin(math.radians(angle)), -math.cos(math.radians(angle))
    half = length / 2
    a.blob((x + ux * half, y + uy * half, 3.8, half + 1, angle))
    a.oval(x + ux * (length - 3), y + uy * (length - 3), 3, 4, angle)


def draw(mood, left=None, right=None):
    """left and right are where a raised front paw ends: (x from the middle, y)."""
    a = Art(WIDTH)
    tilt_left, tilt_right, root = EARS[mood]
    length = 16 if mood == 'angry' else 17  # angry ears are pinned back, so a little shorter
    ear(a, 26 - root, 19, length, -tilt_left)
    ear(a, 26 + root, 19, length, tilt_right)
    # haunches, then the chest in front of them
    for s in (-1, 1):
        a.blob((26 + s * 8, 43, 6.8, 8))
    a.blob((26, 37, 10, 13))
    a.blob((26, 23.5, 12.5, 12), (26, 29.5, 10, 7))
    for s, paw in ((-1, left), (1, right)):
        a.stroke((26 + s * 6, 50.5), (26 + s * 13, 50.5), width=5)
        a.stroke((26 + s * 7, 50.5), (26 + s * 12, 50.5), width=1.4, fill=PAPER)
        a.stroke((26 + s * 9, 29), (26 + s * 18, 28), width=1)
        if paw is None:  # a raised paw takes the lower whisker's place
            a.stroke((26 + s * 9, 31), (26 + s * 17, 34), width=1)
            a.stroke((26 + s * 3.5, 39), (26 + s * 3.5, 50), width=1.8)
        else:
            a.stroke((26 + s * 9, 39), (26 + s * 15, 41), (26 + s * paw[0], paw[1]), width=3.2)
            a.oval(26 + s * paw[0], paw[1], 3.1, 3.1)
    a.stroke((23, 50), (29, 50), width=2)
    image = a.result()
    for s, column in ((-1, 18), (1, 30)):
        top, rows = WINK if mood == 'wink' and s == 1 else EYES.get(mood, OPEN)
        if s == -1 and len(rows[0]) == 5:
            column -= 1
        stamp(image, column, top, mirrored(rows) if s == 1 and mood == 'angry' else rows)
        if mood in BROWS:
            x, y, rows = BROWS[mood]
            stamp(image, x if s == -1 else WIDTH - x - len(rows[0]), y,
                  rows if s == -1 else mirrored(rows))
    stamp(image, 24, 26, ('####', '.##.', '.##.'))  # nose and split lip
    stamp(image, 22, 30, MOUTHS[mood])
    return image


# name: (mood, arguments for draw)
POSES = {
    'sitting': ('happy', {}),
    'paw raised': ('happy', {'right': (21, 33)}),
    'both paws up': ('happy', {'left': (21, 33), 'right': (21, 33)}),
    'pointing': ('happy', {'right': (22, 39)}),
}
