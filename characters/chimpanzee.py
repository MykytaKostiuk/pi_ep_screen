"""A chimpanzee walking on its knuckles with its face to the reader."""
from PIL import ImageDraw

from .kit import PAPER, Art, mirrored, poly, stamp

WIDTH = 65


def limb(a, *points, width=6):
    """A black furry arm or leg; the white edge keeps it visible against the body."""
    a.stroke(*points, width=width + 2.4, fill=PAPER)
    a.stroke(*points, width=width)


def head(a, x, y):
    """Black head with large ears at the sides and a pale heart-shaped face."""
    for s in (-1, 1):
        a.oval(x + s * 15.5, y + 1, 6.6, 7.2, fill=PAPER)
        a.blob((x + s * 15.5, y + 1, 5.6, 6.2))
        a.oval(x + s * 16, y + 1.5, 1.4, 2.4)
    a.oval(x, y, 15.2, 14.7, fill=PAPER)
    a.oval(x, y, 14, 13.5)
    poly(a, ((x - 4, y - 12), (x - 1, y - 16.5), (x + 1, y - 13.5), (x + 4, y - 15.5), (x + 3, y - 12)))
    for s in (-1, 1):  # the face: two brow arches over a wide muzzle
        a.oval(x + s * 4.6, y - 2, 5.8, 6.4, fill=PAPER)
    a.oval(x, y + 4.5, 10, 6.8, fill=PAPER)


# Hands and feet are placed pixel by pixel ('#' black, 'o' white), so that the fingers show.
KNUCKLES = ('..#####..',
            '.#ooooo#.',
            '#ooooooo#',
            '#o#o#o#o#',
            '#o#o#o#o#',
            '.#.#.#.#.')
FOOT = ('..#####....',
        '.#ooooo##..',
        '#ooooooooo#',
        '#oooooo#o#o#',
        '.##########.')
OPEN_HAND = ('..#.#.#..',
             '.#o#o#o#.',
             '.#o#o#o#.',
             '##ooooo#.',
             '#o#oooo#.',
             '.#ooooo#.',
             '..#####..')
FIST = ('.######..',
        '#oooooo#.',
        '#o#o#o#o#',
        '#o#o#o#o#',
        '#oooooo#.',
        '.######..')
HEAD_Y = {'happy': 19, 'sad': 23, 'flat': 20, 'surprised': 18, 'wink': 19, 'relaxed': 20,
          'asleep': 24, 'angry': 21, 'brave': 17}
# The front arm when it leaves the ground: (elbow, hand, shape).
GESTURES = {
    'wave': ((50, 44), (58, 33), OPEN_HAND),
    'fist': ((51, 43), (58, 34), FIST),
}
MOOD_GESTURE = {'surprised': 'wave', 'angry': 'fist'}
OPEN = ('.##.', '#o##', '####', '.##.')
HALF = ('....', '####', '#o##', '.##.')
EYES = {
    'happy': OPEN, 'brave': OPEN, 'sad': HALF, 'flat': HALF,
    'surprised': ('.##.', '#oo#', '#oo#', '.##.'),
    'relaxed': ('.###.', '##.##', '#...#'),
    'asleep': ('#...#', '##.##', '.###.'),
    'angry': ('#...', '###.', '####', '.##.'),
}
WINK = ('.....', '#####', '#####')
BROWS = {  # left brow, mirrored for the right one
    'sad': ('...##', '.###.', '##...'),
    'angry': ('##...', '.###.', '...##'),
    'brave': ('#####', '#####', '.....'),
}
SMILE = ('##......##', '.##....##.', '..######..')
MOUTHS = {  # 10 columns
    'happy': SMILE, 'wink': SMILE,
    'sad': ('..######..', '.##....##.', '##......##'),
    'flat': ('..######..', '..######..'),
    'surprised': ('...####...', '..##oo##..', '..##oo##..', '...####...'),
    'relaxed': ('..#....#..', '...####...'),
    'asleep': ('....##....', '...#..#...', '....##....'),
    'angry': ('.########.', '.#o#oo#o#.', '.#o#oo#o#.', '.########.'),
    'brave': ('.......##.', '.....###..', '.######...'),
}


def place(image, centre_x, bottom, rows):
    """A hand or foot centred on centre_x, with a white rim, ending on the row 'bottom'."""
    left, top = round(centre_x - len(rows[0]) / 2), bottom - len(rows) + 1
    d = ImageDraw.Draw(image)
    for dy, row in enumerate(rows):
        for dx, p in enumerate(row):
            if p != '.':
                d.rectangle([left + dx - 1, top + dy - 1, left + dx + 1, top + dy], fill=255)
    stamp(image, left, top, rows)


def draw(mood, gesture=None):
    """gesture (a key of GESTURES) lifts the front arm; some moods have their own."""
    a = Art(WIDTH)
    x, y = 43, HEAD_Y[mood]
    gesture = gesture or MOOD_GESTURE.get(mood)
    limb(a, (16, 40), (10, 45), (12, 49), width=7)  # far back leg
    limb(a, (30, 35), (28, 48), width=6)  # far arm
    a.oval(23, 37, 17, 10.5, -17)  # body: 58 px wide in all
    limb(a, (17, 41), (20, 45), (19, 49), width=7)
    head(a, x, y)
    if gesture:
        elbow, hand_at, shape = GESTURES[gesture]
        limb(a, (35, 36), elbow, hand_at)
    else:
        limb(a, (35, 34), (41, 42), (41, 48))
    image = a.result()
    for s, column in ((-1, x - 6), (1, x + 2)):
        rows = WINK if mood == 'wink' and s == 1 else EYES.get(mood, OPEN)
        if len(rows[0]) == 5 and s == -1:
            column -= 1
        lower = mood in BROWS
        stamp(image, column, y - 4 + lower, mirrored(rows) if mood == 'angry' and s == 1 else rows)
        if mood in BROWS:
            rows = BROWS[mood]
            stamp(image, x - 7 if s == -1 else x + 2, y - 7, rows if s == -1 else mirrored(rows))
    for left in (x - 3, x + 1):
        stamp(image, left, y + 2, ('##', '##'))  # nostrils
    stamp(image, x - 5, y + 6, MOUTHS[mood])
    place(image, 11, 52, FOOT)
    place(image, 21, 52, FOOT)
    place(image, 29, 52, KNUCKLES)
    if gesture:
        place(image, hand_at[0], round(hand_at[1]) + 3, shape)
    else:
        place(image, 42, 52, KNUCKLES)
    return image


# name: (mood, arguments for draw)
POSES = {
    'walking': ('happy', {}),
    'waving': ('happy', {'gesture': 'wave'}),
    'raised fist': ('brave', {'gesture': 'fist'}),
}
