"""A cow standing side-on with its face to the reader."""
from .kit import PAPER, Art, mirrored, poly, stamp

WIDTH = 60


def leg(a, start, end):
    a.stroke(start, end, width=6.4)
    a.stroke(start, end, width=2.4, fill=PAPER)
    a.stroke((end[0] - 1.6, end[1] + .5), (end[0] + 1.6, end[1] + .5), width=3.6)  # hoof


def tail(a, points):
    a.stroke(*points, width=2)
    x, y = points[-1]
    a.oval(x, y, 2.8, 3.6)


# Ears: (left, right), each (how far below the middle of the skull, tilt; positive hangs down).
EARS = {
    'happy': ((-3, -12), (-3, -12)), 'sad': ((4, 38), (4, 38)), 'flat': ((0, 8), (0, 8)),
    'surprised': ((-1, -24), (-1, -24)), 'wink': ((-3, -12), (2, 24)),
    'relaxed': ((-1, -2), (-1, -2)), 'asleep': ((3, 28), (3, 28)),
    'angry': ((1, 18), (1, 18)), 'brave': ((-2, -18), (-2, -18)),
}
HANGING = ((8, 29), (3, 34), (4, 43))
LIMP = ((8, 31), (6, 41), (7, 48))
RAISED = ((9, 28), (3, 22), (4, 13))
TAILS = {
    'happy': HANGING, 'flat': HANGING, 'wink': HANGING, 'sad': LIMP, 'asleep': LIMP,
    'surprised': RAISED, 'brave': RAISED, 'angry': ((9, 28), (4, 19), (8, 12)),
    'relaxed': ((8, 29), (2, 30), (3, 39)),
}
OPEN = ('.##.', '#o##', '####', '####', '.##.')
HALF = ('....', '....', '####', '#o##', '.##.')
EYES = {
    'happy': OPEN, 'brave': OPEN, 'sad': HALF, 'flat': HALF,
    'surprised': ('.##.', '#oo#', '#o##', '#oo#', '.##.'),
    'relaxed': ('.....', '.###.', '##.##', '#...#'),
    'asleep': ('.....', '#...#', '##.##', '.###.'),
    'angry': ('#...', '###.', '####', '.##.', '....'),
}
WINK = ('.....', '.....', '#####', '#####')
BROWS = {  # left brow, mirrored for the right one
    'sad': ('...##', '.###.', '##...'),
    'angry': ('##...', '.###.', '...##'),
    'brave': ('#####', '#####', '.....'),
}
SMILE = ('##....##', '.######.')
MOUTHS = {  # 8 columns
    'happy': SMILE, 'wink': SMILE,
    'sad': ('..####..', '.##..##.', '##....##'),
    'flat': ('.######.', '.######.'),
    'surprised': ('..####..', '.##oo##.', '..####..'),
    'relaxed': ('.#....#.', '..####..'),
    'asleep': ('...##...', '..#..#..', '...##...'),
    'angry': ('########', '#o#oo#o#', '########'),
    'brave': ('......##', '....###.', '.#####..'),
}


def cow_head(a, x, y, mood):
    for s in (-1, 1):  # solid curved horns
        poly(a, [(x + s * dx, y + dy) for dx, dy in
                 ((4, -9), (8.5, -11), (10, -14), (8.5, -18), (13, -15.5), (14, -11), (11, -7), (6, -6))])
    for s, (drop, tilt) in zip((-1, 1), EARS[mood]):
        a.blob((x + s * 14, y + drop, 7, 3.8, s * tilt))
        a.oval(x + s * 15, y + drop + (1 if tilt > 20 else -.3), 3, 1, s * tilt)
    a.blob((x, y, 10.5, 10.5))
    a.blob((x, y + 10, 12.5, 7.5))


def draw(mood, head_down=False):
    """Faces right: body side-on, head turned to the reader. head_down lowers the head."""
    a = Art(WIDTH)
    x, y = 38, 30 if head_down else 22
    tail(a, TAILS[mood])
    for left, bottom in ((11, 50), (17, 49), (26, 49), (31, 50)):
        leg(a, (left, 39), (left, bottom))
    a.blob((21.5, 34, 17, 10.5))
    poly(a, ((11, 29), (18, 26), (22, 32), (18, 38), (12, 35)))  # patch
    cow_head(a, x, y, mood)
    image = a.result()
    for s, column in ((-1, x - 7), (1, x + 3)):
        rows = WINK if mood == 'wink' and s == 1 else EYES.get(mood, OPEN)
        if len(rows[0]) == 5 and s == -1:
            column -= 1
        lower = mood in BROWS
        stamp(image, column, y - 4 + lower, mirrored(rows) if mood == 'angry' and s == 1 else rows)
        if mood in BROWS:
            rows = BROWS[mood]
            stamp(image, x - 6 if s == -1 else x + 1, y - 6, rows if s == -1 else mirrored(rows))
    if mood not in BROWS:
        stamp(image, x - 3, y - 9, ('.####.', '..##..'))  # tuft between the horns
    for left in (x - 8, x + 4):
        stamp(image, left, y + 6, ('.##.', '####', '.##.'))  # nostrils
    stamp(image, x - 4, y + 11, MOUTHS[mood])
    return image


# name: (mood, arguments for draw)
POSES = {
    'standing': ('happy', {}),
    'head down': ('sad', {'head_down': True}),
}
