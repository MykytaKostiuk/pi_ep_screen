"""A dachshund sitting and facing the reader; ears and tail show the mood."""
from .kit import PAPER, Art, mirrored, stamp

WIDTH = 52
X = 26  # the middle of the dog


def paw(a, x, y=50, rx=4.4):
    a.blob((x, y, rx, 2.9), line=1.7)
    a.stroke((x + 1, y), (x + 1, y + 1.6), width=1)


# Ears: (left, right), each (distance from the middle, drop, swing outwards).
HANG, LIMP, PERKED, HALF_UP = (10.5, 4, 14), (10, 8, 4), (11.5, 1.5, 34), (11.5, 3, 28)
EARS = {
    'happy': (HANG, HANG), 'sad': (LIMP, LIMP), 'flat': ((11, 5, 20), (11, 5, 20)),
    'surprised': (PERKED, PERKED), 'wink': (HANG, PERKED), 'relaxed': ((10.5, 5, 16), (10.5, 5, 16)),
    'asleep': (LIMP, LIMP), 'angry': (HALF_UP, HALF_UP), 'brave': (PERKED, PERKED),
}
HEAD_Y = {'happy': 22, 'sad': 24, 'flat': 22, 'surprised': 20, 'wink': 22, 'relaxed': 23,
          'asleep': 25, 'angry': 22, 'brave': 20}
CURLED = ((33, 47), (42, 47), (46, 38))
FLOOR = ((38, 50.5), (49, 50.5))
UP = ((34, 48), (45, 46.5), (49.5, 38))
TAILS = {
    'happy': CURLED, 'wink': CURLED, 'relaxed': CURLED, 'sad': FLOOR, 'flat': FLOOR,
    'asleep': FLOOR, 'surprised': UP, 'angry': UP, 'brave': UP,
}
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
NOSE = ('.####.', '######', '.####.')
TONGUE = ('#..##..#', '.######.', '..#oo#..', '...##...')
MOUTHS = {  # 8 columns; a happy dog shows its tongue
    'happy': TONGUE, 'wink': TONGUE,
    'sad': ('...##...', '..####..', '.#....#.', '#......#'),
    'flat': ('...##...', '.######.', '.######.'),
    'surprised': ('...##...', '..####..', '.##oo##.', '..####..'),
    'relaxed': ('#..##..#', '.##..##.'),
    'asleep': ('...##...', '...##...', '..#..#..', '...##...'),
    'angry': ('...##...', '########', '#o#oo#o#', '########'),
    'brave': ('...##.##', '...####.', '.####...'),
}


def draw(mood, beg=False, wag=False):
    """beg lifts the front paws; wag adds movement lines by the tail."""
    a = Art(WIDTH)
    x, y = X, HEAD_Y[mood]
    a.stroke(*TAILS[mood], width=3.4)
    for s in (-1, 1):
        a.blob((x + s * 7, 44, 6.5, 7))  # haunches
    a.blob((x, 37, 9.5, 13.5))
    for s in (-1, 1):
        if beg:  # sitting up, with the paws hanging in front of the chest
            a.stroke((x + s * 8, 36), (x + s * 4.5, 41), width=6.4)
            a.stroke((x + s * 8, 36), (x + s * 4.5, 41), width=2.6, fill=PAPER)
            paw(a, x + s * 4.5, 42.5, 3.8)
            paw(a, x + s * 8.5)
        else:
            a.stroke((x + s * 3.6, 39), (x + s * 3.6, 49), width=1.8)
            paw(a, x + s * 5.5)
    # the narrow head with its long muzzle, then the long hanging ears
    a.oval(x, y, 11.4, 11.4, fill=PAPER)
    a.blob((x, y - 1, 10, 10.5), (x, y + 6.5, 7.6, 7.5))
    for s, (across, drop, swing) in zip((-1, 1), EARS[mood]):
        a.oval(x + s * (across + .8), y + drop, 4.2, 10.5, -s * swing)
    if wag:
        for left, row in ((47, 31), (48.5, 35.5)):  # the tail wags
            a.stroke((left, row), (left + 3, row - 2.5), width=1.1)
    image = a.result()
    for s, column in ((-1, x - 6), (1, x + 2)):
        rows = WINK if mood == 'wink' and s == 1 else EYES.get(mood, OPEN)
        top = y - 4 if mood in BROWS else y - 5
        if mood in BROWS:
            column += -s
        stamp(image, column, top, mirrored(rows) if s == 1 and mood == 'angry' else rows)
        if mood in BROWS:
            rows = BROWS[mood]
            stamp(image, column, y - 7, rows if s == -1 else mirrored(rows))
    stamp(image, x - 3, y + 2, NOSE)
    stamp(image, x - 4, y + 5, MOUTHS[mood])
    return image


# name: (mood, arguments for draw)
POSES = {
    'sitting': ('happy', {}),
    'begging': ('happy', {'beg': True}),
    'wagging its tail': ('brave', {'wag': True}),
}
