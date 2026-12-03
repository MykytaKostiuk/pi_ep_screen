"""A natural cat sitting and facing the reader; ears and tail show the mood."""
import math

from .kit import PAPER, Art, mirrored, poly, stamp

WIDTH = 52
X = 26  # the middle of the cat


def head(a, x, y):
    """The wide head with a ruff of fur on each cheek."""
    for s in (-1, 1):  # cheek fur
        poly(a, ((x + s * 11, y - 1), (x + s * 17.5, y + 7), (x + s * 8, y + 9)))
        poly(a, ((x + s * 10, y + 2), (x + s * 14, y + 5.5), (x + s * 8, y + 7)), PAPER)
    a.blob((x, y, 14, 11))


# Ear tips, from the middle of the head: ((left across, left up), (right across, right up)).
EARS = {
    'happy': ((13, 19), (13, 19)), 'sad': ((21, 7), (21, 7)), 'flat': ((18, 13), (18, 13)),
    'surprised': ((10, 22), (10, 22)), 'wink': ((13, 19), (19, 11)),
    'relaxed': ((15, 17), (15, 17)), 'asleep': ((19, 10), (19, 10)),
    'angry': ((20, 10), (20, 10)), 'brave': ((10, 21), (10, 21)),
}
UP_TAIL = ((33, 49), (41, 50), (45.5, 46.5), (46.5, 41.5), (45, 38))
FLOOR_TAIL = ((34, 49), (40, 50.5), (48, 50.5))
PUFFED_TAIL = ((33, 47), (40, 47), (45.5, 43), (46.5, 39))
WRAPPED_TAIL = ((35, 47), (42, 50), (32, 51.5), (22, 51.5))
TAILS = {  # (points, width)
    'happy': (UP_TAIL, 6), 'wink': (UP_TAIL, 6), 'relaxed': (UP_TAIL, 6),
    'brave': (((33, 49), (43, 49), (48, 43), (48, 37)), 6),
    'sad': (FLOOR_TAIL, 6), 'flat': (FLOOR_TAIL, 6), 'asleep': (WRAPPED_TAIL, 6),
    'surprised': (PUFFED_TAIL, 8), 'angry': (PUFFED_TAIL, 8),
}
# Left eye; the right one is the same, mirrored when angry. A slit pupil makes it a cat's eye.
OPEN = ('.####.', '#o##o#', '#o##o#', '#o##o#', '.####.')
HALF = ('......', '......', '######', '#o##o#', '.####.')
EYES = {
    'happy': OPEN, 'brave': OPEN, 'sad': HALF, 'flat': HALF,
    'surprised': ('.####.', '#oooo#', '#o##o#', '#oooo#', '.####.'),
    'relaxed': ('......', '.####.', '##..##', '#....#', '......'),
    'asleep': ('......', '#....#', '##..##', '.####.', '......'),
    'angry': ('##....', '####..', '#o###.', '#o##o#', '.####.'),
}
WINK = ('......', '......', '######', '######', '......')
# Brows of the left eye; they take the place of the forehead stripes.
BROWS = {
    'sad': ('....##', '..###.', '###...'),
    'angry': ('##....', '.###..', '...###'),
    'brave': ('######', '######'),
}
SMILE = ('#..##..#', '.##..##.')
MOUTHS = {  # 8 columns
    'happy': SMILE, 'wink': SMILE, 'relaxed': SMILE,
    'sad': ('..####..', '.#....#.', '#......#'),
    'flat': ('.######.', '.######.'),
    'surprised': ('..####..', '.##oo##.', '..####..'),
    'asleep': ('...##...', '..#..#..', '...##...'),
    'angry': ('########', '#o#oo#o#', '########'),
    'brave': ('......##', '....###.', '.#####..'),
}


def draw(mood, left=None, right=None, grip=False):
    """left and right are where a raised front paw ends: (x from the middle, y).

    grip draws that end as an open paw, to hold something with.
    """
    a = Art(WIDTH)
    points, width = TAILS[mood]
    if right or left:
        points, width = FLOOR_TAIL, 6  # out of the way of a raised paw
    a.stroke(*points, width=width)
    a.stroke(*points, width=width - 3.8, fill=PAPER)
    (ax, ay), (bx, by) = points[-2:]
    back = min(3.5 / math.hypot(bx - ax, by - ay), 1)
    a.stroke((bx - (bx - ax) * back, by - (by - ay) * back), (bx, by), width=width - .5)
    for s, (across, up) in zip((-1, 1), EARS[mood]):
        corners = ((X + s * 13.5, 22), (X + s * across, 23 - up), (X + s * 2, 14))
        poly(a, corners)
        cx, cy = (sum(c) / 3 for c in zip(*corners))
        poly(a, [(cx + (px - cx) * .45, cy + (py - cy) * .45) for px, py in corners], PAPER)
    for s in (-1, 1):
        a.blob((X + s * 6.5, 43, 6, 8))  # narrow hips
    a.blob((X, 37, 9.5, 12.5))
    for s, paw in ((-1, left), (1, right)):
        if paw is None:
            a.stroke((X + s * 3.5, 38), (X + s * 3.5, 50), width=1.8)
        a.blob((X + s * 5.5, 50, 4.6, 3), line=1.8)
        if paw:
            a.stroke((X + s * 8, 39), (X + s * 15, 41), (X + s * paw[0], paw[1]), width=3.2)
            if grip:
                a.blob((X + s * paw[0], paw[1], 4.2, 4), line=1.7)
                a.stroke((X + s * paw[0], paw[1]), (X + s * (paw[0] + 3), paw[1]), width=1)
            else:
                a.oval(X + s * paw[0], paw[1], 3.1, 3.1)
    head(a, X, 23)
    for s, paw in ((-1, left), (1, right)):
        a.stroke((X + s * 8, 27), (X + s * 21, 24), width=1)
        if paw is None:  # a raised paw takes the lower whisker's place
            a.stroke((X + s * 8, 29), (X + s * 20, 32), width=1)
    image = a.result()
    for s, column in ((-1, X - 9), (1, X + 3)):
        rows = WINK if mood == 'wink' and s == 1 else EYES.get(mood, OPEN)
        stamp(image, column, 19, mirrored(rows) if s == 1 and mood == 'angry' else rows)
        if mood in BROWS:
            rows = BROWS[mood]
            stamp(image, column, 16, rows if s == -1 else mirrored(rows))
    if mood not in BROWS:
        stamp(image, X - 3, 14, ('#.##.#', '..##..'))  # forehead stripes
    stamp(image, X - 2, 26, ('####', '.##.'))  # nose
    stamp(image, X - 4, 29, MOUTHS[mood])
    return image


# name: (mood, arguments for draw)
POSES = {
    'sitting': ('happy', {}),
    'paw raised': ('happy', {'left': (21, 33)}),
    'both paws up': ('happy', {'left': (21, 33), 'right': (21, 33)}),
    'pointing': ('happy', {'left': (22, 39)}),
    'carrying': ('happy', {'left': (20, 42), 'grip': True}),
}
