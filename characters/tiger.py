"""A natural tiger sitting and facing the reader; ears and ringed tail show the mood."""
import math

from .kit import PAPER, Art, mirrored, poly, stamp

WIDTH = 56
X, Y = 28, 22  # the middle of the head


def tail(a, points, width=6.5):
    """A thick ringed tail with a black tip."""
    a.stroke(*points, width=width)
    a.stroke(*points, width=width - 3.8, fill=PAPER)
    travelled = 3
    for (ax, ay), (bx, by) in zip(points, points[1:]):
        length = math.hypot(bx - ax, by - ay)
        ux, uy = (bx - ax) / length, (by - ay) / length
        while travelled < length:
            x, y = ax + ux * travelled, ay + uy * travelled
            half = width / 2 - .8
            a.stroke((x - uy * half, y + ux * half), (x + uy * half, y - ux * half), width=1.8)
            travelled += 5.5
        travelled -= length
    (ax, ay), (bx, by) = points[-2:]
    back = min(3 / math.hypot(bx - ax, by - ay), 1)
    a.stroke((bx - (bx - ax) * back, by - (by - ay) * back), (bx, by), width=width - .3)


def paw(a, x, y, rx=4.8, ry=3.2):
    a.blob((x, y, rx, ry), line=1.8)
    a.stroke((x, y), (x, y + ry - 1), width=1)


# Ears: ((left across, left up), (right across, right up)) from the middle of the head.
EARS = {
    'happy': ((11.5, 11), (11.5, 11)), 'sad': ((15, 6), (15, 6)), 'flat': ((13.5, 9), (13.5, 9)),
    'surprised': ((10, 13), (10, 13)), 'wink': ((11.5, 11), (14.5, 7.5)),
    'relaxed': ((12.5, 10), (12.5, 10)), 'asleep': ((14, 7.5), (14, 7.5)),
    'angry': ((15, 7.5), (15, 7.5)), 'brave': ((10.5, 12.5), (10.5, 12.5)),
}
CURLED = ((36, 49), (44, 50), (49, 45), (49.5, 39), (46.5, 36))
FLOOR = ((36, 47), (43, 49), (52, 47.5))
UP = ((36, 47), (45, 47.5), (50, 42), (50.5, 31.5))
WRAPPED = ((38, 47), (45, 50), (35, 51.5), (23, 51.5))
TAILS = {
    'happy': CURLED, 'wink': CURLED, 'relaxed': CURLED, 'sad': FLOOR, 'flat': FLOOR,
    'asleep': WRAPPED, 'surprised': UP, 'angry': UP, 'brave': UP,
}
OPEN = ('.###.', '#o###', '#####', '#####', '.###.')
HALF = ('.....', '.....', '#####', '#o###', '.###.')
EYES = {
    'happy': OPEN, 'brave': OPEN, 'sad': HALF, 'flat': HALF,
    'surprised': ('.###.', '#ooo#', '#o#o#', '#ooo#', '.###.'),
    'relaxed': ('.....', '.###.', '##.##', '#...#', '.....'),
    'asleep': ('.....', '#...#', '##.##', '.###.', '.....'),
    'angry': ('##...', '####.', '#o###', '#####', '.###.'),
}
WINK = ('.....', '.....', '#####', '#####', '.....')
# Brows of the left eye; they take the place of the two side stripes on the forehead.
BROWS = {
    'sad': ('...##', '.###.', '##...'),
    'angry': ('##...', '.###.', '...##'),
    'brave': ('#####', '#####', '.....'),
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
    x, y = X, Y
    tail(a, FLOOR if left or right else TAILS[mood])
    for s in (-1, 1):
        a.blob((x + s * 6.5, 43, 6.4, 8))  # narrow hips
    a.blob((x, 37, 10, 12.5))
    for s, raised in ((-1, left), (1, right)):
        poly(a, ((x + s * 10.5, 33.5), (x + s * 11, 37.5), (x + s * 5.5, 37)))  # shoulder stripe
        poly(a, ((x + s * 13, 41.5), (x + s * 13, 46), (x + s * 7, 44.5)))  # hip stripe
        if not raised:
            a.stroke((x + s * 3.8, 38), (x + s * 3.8, 50), width=1.8)
        paw(a, x + s * 5.8, 50)
        if raised:
            a.stroke((x + s * 8, 39), (x + s * 15, 42), (x + s * raised[0], raised[1]), width=3.4)
            if grip:
                a.blob((x + s * raised[0], raised[1], 4.4, 4.2), line=1.7)
                a.stroke((x + s * raised[0], raised[1]), (x + s * (raised[0] + 3), raised[1]), width=1)
            else:
                a.oval(x + s * raised[0], raised[1], 3.2, 3)
    for s, (across, up) in zip((-1, 1), EARS[mood]):
        a.oval(x + s * across, y - up, 5.8, 5.8)
        a.oval(x + s * across, y - up, 2, 2, fill=PAPER)
    a.blob((x, y, 15, 11.5))
    poly(a, ((x - 3, y - 11.5), (x + 3, y - 11.5), (x, y - 3)))  # forehead stripe
    for s, raised in ((-1, left), (1, right)):
        if mood not in BROWS:
            poly(a, ((x + s * 4.5, y - 11), (x + s * 9.5, y - 9), (x + s * 4, y - 5.5)))
        poly(a, ((x + s * 15, y - 5), (x + s * 15, y - .5), (x + s * 9.5, y - 1)))  # cheeks
        poly(a, ((x + s * 14.5, y + 2), (x + s * 12.5, y + 6.5), (x + s * 8.5, y + 2.5)))
        if not raised:
            a.stroke((x + s * 9, y + 6), (x + s * 19, y + 8), width=1)  # whisker
    image = a.result()
    for s, column in ((-1, x - 9), (1, x + 4)):
        rows = WINK if mood == 'wink' and s == 1 else EYES.get(mood, OPEN)
        stamp(image, column, y - 4, mirrored(rows) if s == 1 and mood == 'angry' else rows)
        if mood in BROWS:
            rows = BROWS[mood]
            stamp(image, column, y - 7, rows if s == -1 else mirrored(rows))
    stamp(image, x - 3, y + 2, ('######', '.####.', '..##..'))  # nose
    stamp(image, x - 4, y + 6, MOUTHS[mood])
    return image


# name: (mood, arguments for draw)
POSES = {
    'sitting': ('happy', {}),
    'paw raised': ('happy', {'left': (21, 34)}),
    'both paws up': ('happy', {'left': (21, 34), 'right': (21, 34)}),
    'pointing': ('happy', {'left': (23, 40)}),
    'carrying': ('happy', {'left': (21, 42), 'grip': True}),
}
