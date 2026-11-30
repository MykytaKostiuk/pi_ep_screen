"""An eagle perched on a branch, facing the reader; its wings show the mood."""
import math

from PIL import ImageDraw

from .kit import PAPER, Art, mirrored, poly, stamp

WIDTH = 56
X = 28  # the middle of the eagle


def head(a, x, y):
    """The white head, ending in a ragged ruff of feathers over the dark body."""
    ruff = [(x - 12, y + 3)]
    for i, dx in enumerate(range(-12, 13, 3)):
        ruff.append((x + dx, y + (15 if i % 2 else 10.5) - abs(dx) * .22))
    ruff.append((x + 12, y + 3))
    poly(a, [(px, py + (1.6 if 0 < i < len(ruff) - 1 else 0)) for i, (px, py) in enumerate(ruff)])
    a.blob((x, y, 12, 11.5))
    poly(a, ruff, PAPER)
    for s in (-1, 1):
        a.stroke((x + s * 11, y - 1), (x + s * 12, y + 5), (x + s * 11.5, y + 12), width=2)


def talons(image, centre, bottom):
    rows = ('...###...', '..#ooo#..', '.#oo#oo#.', '#o#o#o#o#', '#.#.#.#.#')
    d = ImageDraw.Draw(image)
    d.rectangle([centre - 4, bottom - 4, centre + 4, bottom - 1], fill=255)
    stamp(image, centre - 4, bottom - 4, rows)


def feathers(a, x, y, rx, ry, angle):
    """A dark wing with a pale edge and a few feather lines."""
    a.oval(x, y, rx + 1.2, ry + 1.2, angle, fill=PAPER)
    a.oval(x, y, rx, ry, angle)
    c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    for across in (-.35, .35):
        start = (x + rx * .1 * c - ry * across * s, y + rx * .1 * s + ry * across * c)
        a.stroke(start, (start[0] + rx * .6 * c, start[1] + rx * .6 * s), width=1.1, fill=PAPER)


HEAD_Y = {'happy': 14, 'sad': 18, 'flat': 15, 'surprised': 14, 'wink': 14, 'relaxed': 15,
          'asleep': 19, 'angry': 15, 'brave': 13}
# Wings: (distance from the middle, height of the wing's middle, tilt). Negative tilt lifts it.
FOLDED = (13, 34, 80)
DROOPED = (12.5, 37, 85)
RAISED = (18, 24, -34)
SPREAD = (19, 29, -8)
HIGH = (17, 21, -52)
WINGS = {  # (left, right)
    'happy': (FOLDED, FOLDED), 'sad': (DROOPED, DROOPED), 'flat': (FOLDED, FOLDED),
    'surprised': (RAISED, RAISED), 'wink': (FOLDED, RAISED), 'relaxed': (FOLDED, FOLDED),
    'asleep': (DROOPED, DROOPED), 'angry': (SPREAD, SPREAD), 'brave': (HIGH, HIGH),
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
BROWS = {  # left brow, mirrored for the right one; a happy eagle has none, to look friendly
    'sad': ('...##', '.###.', '##...'),
    'flat': ('.....', '#####', '.....'),
    'angry': ('##...', '.###.', '...##'),
    'brave': ('#####', '#####', '.....'),
}
# A solid hooked beak; an open one leaves a clear pale gap above the lower half.
TOP = ('...######...', '..########..', '.##o####o##.', '.##########.')
SMILE = TOP + ('##.######.##', '#..######..#', '....####....', '.....##.....')
BEAK = {
    'happy': SMILE, 'wink': SMILE, 'relaxed': SMILE,
    'sad': TOP + ('...######...', '..#.####.#..', '.#...##...#.', '#....#.....#'),
    'flat': TOP + ('############', '...######...', '....####....', '.....##.....'),
    'surprised': TOP + ('....####....', '............', '....####....', '...##..##...', '...##..##...',
                        '....####....'),
    'asleep': TOP + ('....####....', '.....##.....'),
    'angry': TOP + ('....####....', '............', '...######...', '..########..', '.##......##.',
                    '##........##'),
    'brave': TOP + ('....########', '########....', '....####....', '.....##.....'),
}


def draw(mood, wings=None):
    """wings is a (left, right) pair such as (FOLDED, RAISED); each mood has its own."""
    a = Art(WIDTH)
    x, y = X, HEAD_Y[mood]
    poly(a, ((x - 6, 44), (x + 6, 44), (x + 8, 53), (x - 8, 53)))  # white tail below the branch
    poly(a, ((x - 4, 45), (x + 4, 45), (x + 5.5, 52), (x - 5.5, 52)), PAPER)
    a.stroke((x - 21, 47.5), (x + 21, 46.5), width=5)  # a branch as wide as the folded eagle
    a.stroke((x - 19, 47.5), (x + 19, 46.5), width=1.4, fill=PAPER)
    a.oval(x, 33, 14, 14)
    for s, (across, height, tilt) in zip((-1, 1), wings or WINGS[mood]):
        feathers(a, x + s * across, height, 12.5, 5.5, tilt if s > 0 else 180 - tilt)
    head(a, x, y)
    image = a.result()
    for s, column in ((-1, x - 8), (1, x + 4)):
        rows = WINK if mood == 'wink' and s == 1 else EYES.get(mood, OPEN)
        stamp(image, column, y - 5, mirrored(rows) if s == 1 and mood == 'angry' else rows)
        if mood in BROWS:
            rows = BROWS[mood]
            stamp(image, x - 9 if s == -1 else x + 4, y - 8, rows if s == -1 else mirrored(rows))
    stamp(image, x - 6, y - 1, BEAK[mood])
    for s in (-1, 1):
        talons(image, x + s * 7, 49)
    return image


# name: (mood, arguments for draw)
POSES = {
    'perched': ('happy', {}),
    'waving a wing': ('happy', {'wings': (FOLDED, RAISED)}),
    'pointing': ('happy', {'wings': (FOLDED, SPREAD)}),
    'wings spread': ('happy', {'wings': (HIGH, HIGH)}),
}
