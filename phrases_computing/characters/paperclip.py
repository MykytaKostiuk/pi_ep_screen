"""A paperclip whose big eyes, floating brows and bending wire show the mood."""
import math

from .kit import PAPER, Art, mirrored, poly, stamp

WIDTH = 48
X = 22  # the middle of the clip

# How the wire holds itself: (height, tip to the side). It slumps when low and stretches when keen.
BEND = {'happy': (1, 0), 'sad': (.84, -.16), 'flat': (.96, 0), 'surprised': (1.07, 0), 'wink': (1, .08),
        'relaxed': (.94, .08), 'asleep': (.8, -.2), 'angry': (1.03, .09), 'brave': (1.05, .15)}
# Where the free end of the wire goes, beyond the clip's own last point.
ARMS = {
    'down': (),
    'point': ((X + 13, 28), (X + 18, 26), (X + 22, 26)),
    'raised': ((X + 14, 31), (X + 17, 26), (X + 17, 18)),
}

# The big eyes are the whole face: '#' black, 'o' white. Patterns are the left eye;
# the right one is mirrored for an angry look.
RIM = ('...#####...', '.##ooooo##.', '.#ooooooo#.')
FOOT = ('.#ooooooo#.', '.##ooooo##.', '...#####...')
OPEN = RIM + ('#ooo###ooo#', '#oo#o###oo#', '#oo#####oo#', '#oo#####oo#', '#ooo###ooo#') + FOOT
EYES = {
    'happy': OPEN, 'brave': OPEN,
    'sad': RIM + ('#ooooooooo#', '#ooooooooo#', '#ooo###ooo#', '#oo#o###oo#', '#oo#####oo#',
                  '.#oo###oo#.', '.##ooooo##.', '...#####...'),
    'flat': RIM + ('#ooooooooo#', '###########', '#ooooooooo#', '#ooo###ooo#', '#ooo###ooo#') + FOOT,
    'surprised': RIM + ('#ooooooooo#', '#oooo##ooo#', '#ooo####oo#', '#ooo####oo#', '#oooo##ooo#') + FOOT,
    'relaxed': RIM + ('#ooooooooo#', '#ooo###ooo#', '#oo#ooo#oo#', '#o#ooooo#o#', '#ooooooooo#') + FOOT,
    'asleep': RIM + ('#ooooooooo#', '#o#ooooo#o#', '#oo#ooo#oo#', '#ooo###ooo#', '#ooooooooo#') + FOOT,
    'angry': ('...#####...', '.##ooooo##.', '.#ooooo###.', '#ooooo#####', '#oooo###oo#', '#ooo#####o#',
              '#ooo#####o#', '#oooo###oo#') + FOOT,
}
WINK = RIM + ('#ooooooooo#', '#ooo###ooo#', '#o##ooo##o#', '##ooooooo##', '#ooooooooo#') + FOOT
TEAR = ('..#..', '.#o#.', '#ooo#', '#ooo#', '.###.')
ZZZ = ('#####', '...#.', '..#..', '.#...', '#####')
Z_SPOTS = ((X + 14, 12), (X + 18, 4))


def arc_points(cx, cy, radius, start, end, steps=14):
    return [(cx + radius * math.cos(math.radians(start + (end - start) * i / steps)),
             cy + radius * math.sin(math.radians(start + (end - start) * i / steps)))
            for i in range(steps + 1)]


def wire():
    """The bent wire of a paperclip standing on its lower bend."""
    return ([(X - 3.5, 37)] + arc_points(X + .5, 42.5, 4.2, 180, 0) + arc_points(X - 2.2, 21, 6.9, 0, -180)
            + arc_points(X + .5, 42.5, 9.4, 180, 0) + [(X + 9.9, 33)])


def shaped(points, mood, lean=0):
    """Bends the wire for a mood; lean tips the top further to one side."""
    squash, tilt = BEND[mood]
    return [(px + (45 - py) * (tilt + lean), 52.5 - (52.5 - py) * squash) for px, py in points]


def brows(a, spots, y, mood):
    """Two thick brows floating over the eyes."""
    y = max(y, 6.5)  # stay inside the picture
    for (x, _), side in zip(spots, (-1, 1)):
        outer, inner = x + side * 5, x - side * 5
        arched = ((x - 5, y + 1), (x, y - 1), (x + 5, y + 1))
        raised = ((x - 5, y - 1), (x, y - 4), (x + 5, y - 1))
        points = {
            'happy': arched,
            'sad': ((outer, y + 3), (x, y + 1), (inner, y - 2.5)),
            'flat': ((x - 5, y + 1), (x + 5, y + 1)),
            'surprised': raised,
            'wink': raised if side == 1 else arched,
            'relaxed': ((x - 5, y + 1), (x, y - .5), (x + 5, y + 1)),
            'asleep': ((outer, y + 1.5), (inner, y)),
            'angry': ((outer, y - 3.5), (inner, y + 1.5)),
            'brave': ((outer, y - 1.5), (inner, y + 1)),
        }[mood]
        a.stroke(*points, width=4.6, fill=PAPER)
        a.stroke(*points, width=2.6)


def draw(mood, arm=None, note=False):
    """arm moves the free end of the wire ('point', 'raised' or 'down'; a brave clip raises it);
    note stands the clip on lined paper."""
    a = Art(WIDTH)
    arm = arm or ('raised' if mood == 'brave' else 'down')
    lean = .08 if arm == 'point' else 0
    lift = 3 if note else 0
    if note:
        poly(a, ((3, 38), (43, 36), (46, 52), (1.5, 52)))
        poly(a, ((4.6, 39.6), (41.6, 37.7), (44, 50.4), (3.4, 50.4)), PAPER)
        for row in (43, 47):
            a.stroke((7, row), (39, row - 1), width=1.4)
    points = [(px, py - lift) for px, py in shaped(wire() + list(ARMS[arm]), mood, lean)]
    if note:
        a.stroke(*points, width=7, fill=PAPER)
    a.stroke(*points, width=3.2)
    spots = [(round(px), round(py - lift)) for px, py in shaped([(X - 7.5, 30), (X + 5.5, 29)], mood, lean)]
    top = min(py for _, py in shaped(wire(), mood, lean)) - lift
    brows(a, spots, top - 6, mood)
    image = a.result()
    for (cx, cy), side in zip(spots, (-1, 1)):
        rows = WINK if mood == 'wink' and side == 1 else EYES.get(mood, OPEN)
        stamp(image, cx - 5, cy - 5, mirrored(rows) if side == 1 and mood == 'angry' else rows)
    if mood == 'sad':
        stamp(image, spots[0][0] - 10, spots[0][1] + 6, TEAR)
    return image


def add_letters(image, mood, flipped):
    """The sleeper's z letters, placed after any mirroring so that they never read backwards."""
    if mood == 'asleep':
        for left, top in Z_SPOTS:
            stamp(image, WIDTH - left - len(ZZZ[0]) if flipped else left, top, ZZZ)


# name: (mood, arguments for draw)
POSES = {
    'standing': ('happy', {}),
    'pointing': ('happy', {'arm': 'point'}),
    'wire raised': ('happy', {'arm': 'raised'}),
    'on a lined note': ('happy', {'note': True}),
}
