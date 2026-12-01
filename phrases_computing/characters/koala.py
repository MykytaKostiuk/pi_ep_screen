"""A koala hugging a tree trunk that fills the whole height."""
import math

from .kit import PAPER, Art, mirrored, stamp

WIDTH = 60


def ear(a, x, y, size):
    """A big round fluffy ear: a ring of tufts round a dark centre."""
    for i in range(10):
        angle = math.tau * i / 10
        a.oval(x + size * math.cos(angle), y + size * math.sin(angle), 2.6, 2.6)
    a.oval(x, y, size, size)
    a.oval(x, y, size - .2, size - .2, fill=PAPER)
    a.oval(x, y, size - 3.4, size - 3.4)


def paw(a, x, y, rx=4.6, ry=3.2):
    a.blob((x, y, rx, ry), line=1.8)
    for dx in (-1.5, 1.5):  # claws
        a.stroke((x + dx, y + ry - 2.2), (x + dx, y + ry - .6), width=1)


# Ears: ((left across, left up), (right across, right up)) from the middle of the head.
EARS = {
    'happy': ((14, 7), (14, 7)), 'sad': ((15.5, 2), (15.5, 2)), 'flat': ((14.5, 4.5), (14.5, 4.5)),
    'surprised': ((13, 8), (13, 8)), 'wink': ((14, 7), (15, 3.5)),
    'relaxed': ((14, 6), (14, 6)), 'asleep': ((15, 3), (15, 3)),
    'angry': ((15.5, 4), (15.5, 4)), 'brave': ((13.5, 8), (13.5, 8)),
}
HEAD_Y = {'happy': 18, 'sad': 20, 'flat': 18, 'surprised': 18, 'wink': 18, 'relaxed': 19,
          'asleep': 21, 'angry': 19, 'brave': 18}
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
    'sad': ('...##', '.####', '###..'),
    'angry': ('###..', '.####', '...##'),
    'brave': ('#####', '#####', '.....'),
}
NOSE = ('..####..', '.#o####.', '.#o####.', '########', '########', '.######.', '..####..')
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


def tree(a):
    """The trunk, with bark marks, and a leafy twig."""
    a.stroke((41, -4), (41, 58), width=13)
    a.stroke((41, -4), (41, 58), width=9, fill=PAPER)
    for top in (4, 14, 33, 45):
        a.stroke((39, top), (39, top + 4), width=1.4)
        a.stroke((44, top + 6), (44, top + 8), width=1.4)
    for lx, ly, angle in ((52, 8, -30), (53, 17, 30)):
        a.stroke((46, 13), (lx, ly), width=1.2)
        a.blob((lx + 1, ly, 4.6, 2.4, angle), line=1.4)


def limb(a, start, end):
    a.stroke(start, end, width=7.4)
    a.stroke(start, end, width=3.8, fill=PAPER)


def draw(mood, wave=False, lean=False):
    """wave lets one arm go of the tree; lean rests the head against the trunk."""
    a = Art(WIDTH)
    x, y = (28, 23) if lean else (24, HEAD_Y[mood])
    tree(a)
    a.blob((22, 39, 12, 12.5))
    arms = [((22, 45), (41, 46))]  # the leg round the trunk
    if not wave:
        arms.append(((24, 33), (42, 32)))
    for start, end in arms:
        limb(a, start, end)
        paw(a, end[0] + 1, end[1], 4.2, 3.4)
    for s, (across, up) in zip((-1, 1), EARS[mood]):
        ear(a, x + s * across, y - up, 7)
    a.blob((x, y, 14, 11.5))
    if wave:  # one arm lets go of the tree and reaches out
        limb(a, (16, 40), (6, 33))
        paw(a, 5, 31, 4.2, 3.6)
    image = a.result()
    for s, column in ((-1, x - 9), (1, x + 5)):
        rows = WINK if mood == 'wink' and s == 1 else EYES.get(mood, OPEN)
        top = y - 2 if mood in BROWS else y - 4  # lower under eyebrows
        stamp(image, column, top, mirrored(rows) if s == 1 and mood == 'angry' else rows)
        if mood in BROWS:
            rows = BROWS[mood]
            stamp(image, column if s == -1 else column - 1, y - 6, rows if s == -1 else mirrored(rows))
    stamp(image, x - 4, y - 3, NOSE)
    stamp(image, x - 4, y + 6, MOUTHS[mood])
    return image


# name: (mood, arguments for draw)
POSES = {
    'hugging': ('happy', {}),
    'waving': ('happy', {'wave': True}),
    'dozing on the tree': ('asleep', {'lean': True}),
}
