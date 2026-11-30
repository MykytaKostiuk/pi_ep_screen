"""A stag's head, antlers and neck; ears and neck show the mood."""
from .kit import PAPER, Art, mirrored, stamp

WIDTH = 56
X = 28  # the middle of the neck where it leaves the picture


def antlers(a, x, y):
    """Two branching antlers rising from the top of the head."""
    for s in (-1, 1):
        a.stroke((x + s * 3.5, y - 7), (x + s * 8.5, y - 11.5), (x + s * 12.5, y - 15),
                 (x + s * 12, y - 19.5), width=2.4)
        a.stroke((x + s * 8, y - 11), (x + s * 6.5, y - 17), width=2)
        a.stroke((x + s * 12.5, y - 14.5), (x + s * 18, y - 17), width=2)


# Ears: (left, right), each (distance from the middle, drop, tilt; positive hangs down).
UP, DOWN = (12.5, -3, -18), (12, 3, 34)
EARS = {
    'happy': (UP, UP), 'sad': (DOWN, DOWN), 'flat': ((12.5, 0, 4), (12.5, 0, 4)),
    'surprised': ((12, -5, -38), (12, -5, -38)), 'wink': (UP, (12, 2, 26)),
    'relaxed': ((12.5, -1, -6), (12.5, -1, -6)), 'asleep': ((12, 3, 28), (12, 3, 28)),
    'angry': ((12.5, 1, 16), (12.5, 1, 16)), 'brave': ((12, -4, -30), (12, -4, -30)),
}
# Where the middle of the skull is (across from the centre, down): a tired deer sinks.
HEAD = {'happy': (0, 22), 'sad': (-3, 25), 'flat': (0, 23), 'surprised': (0, 21), 'wink': (0, 22),
        'relaxed': (1, 23), 'asleep': (-5, 27), 'angry': (0, 23), 'brave': (0, 21)}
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
SMILE = ('#....#', '.####.')
MOUTHS = {  # 6 columns
    'happy': SMILE, 'wink': SMILE,
    'sad': ('.####.', '#....#'),
    'flat': ('.####.', '.####.'),
    'surprised': ('..##..', '.#oo#.', '..##..'),
    'relaxed': ('#....#', '.#..#.', '..##..'),
    'asleep': ('..##..',),
    'angry': ('######', '#o##o#', '######'),
    'brave': ('....##', '.###..'),
}


def long_neck(a, points):
    a.stroke(*points, width=16)
    a.stroke(*points, width=12.4, fill=PAPER)


def draw(mood, at=None, base=X, bend=None, join=9):
    """at is the middle of the skull, base where the neck leaves the picture; bend adds a point."""
    a = Art(WIDTH)
    x, y = at or (X + HEAD[mood][0], HEAD[mood][1])
    points = [(base, 59)] + ([bend] if bend else []) + [(x, y + join)]
    long_neck(a, points)
    if not bend:  # fur on the chest, following the lean of the neck
        along = (59 - 47) / (59 - (y + join))
        chest = base + (x - base) * along
        for s in (-1, 1):
            a.stroke((chest + s * 5, 43), (chest, 49), width=1.4)
    antlers(a, x, y)
    for s, (across, drop, tilt) in zip((-1, 1), EARS[mood]):
        a.blob((x + s * (across - 1), y + drop, 6.8, 3.4, s * tilt), line=1.7)
    a.blob((x, y, 8.4, 8.4), (x, y + 7, 6.8, 7.4))
    image = a.result()
    x, y = round(x), round(y)
    lower = mood in BROWS
    for s, column in ((-1, x - 5), (1, x + 1)):
        rows = WINK if mood == 'wink' and s == 1 else EYES.get(mood, OPEN)
        stamp(image, column, y - 3 + lower, mirrored(rows) if s == 1 and mood == 'angry' else rows)
        if lower:
            rows = BROWS[mood]
            stamp(image, column, y - 4, rows if s == -1 else mirrored(rows))
    stamp(image, x - 3, y + 5, NOSE)
    stamp(image, x - 3, y + 9, MOUTHS[mood])
    return image


# name: (mood, arguments for draw)
POSES = {
    'upright': ('happy', {}),
    'leaning left': ('happy', {'at': (21, 23), 'base': 34}),
    'leaning right': ('happy', {'at': (35, 23), 'base': 22}),
    'bending down': ('happy', {'at': (35, 32), 'base': 12, 'bend': (13, 39), 'join': 1}),
}
