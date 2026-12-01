"""A hippo peeking out of the water."""
from .kit import HEIGHT, PAPER, SS, Art, mirrored, stamp

WIDTH = 54
X = 34  # the middle of the head


def water(a, width):
    a.d.rectangle([0, 43 * SS, width * SS, HEIGHT * SS], fill=PAPER)
    for row, shift in ((44, 0), (50, 5)):
        for left in range(-12 + shift, width, 10):
            a.stroke((left, row), (left + 2.5, row - 1.4), (left + 5, row), (left + 7.5, row + 1.4),
                     (left + 10, row), width=1.8)


# Ears: ((left across, left up), (right across, right up)) from the middle of the skull.
EARS = {
    'happy': ((9.5, 9), (9.5, 9)), 'sad': ((12.5, 4), (12.5, 4)), 'flat': ((11.5, 6.5), (11.5, 6.5)),
    'surprised': ((8.5, 11), (8.5, 11)), 'wink': ((9.5, 9), (12.5, 5)),
    'relaxed': ((11, 7), (11, 7)), 'asleep': ((12.5, 4.5), (12.5, 4.5)),
    'angry': ((12.5, 5), (12.5, 5)), 'brave': ((9, 10.5), (9, 10.5)),
}
HEAD_Y = {'happy': 23, 'sad': 26, 'flat': 24, 'surprised': 21, 'wink': 23, 'relaxed': 24,
          'asleep': 27, 'angry': 23, 'brave': 21}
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
SMILE = ('##..............##', '.################.', '..#oo#......#oo#..', '..####......####..')
YAWN = ('...############...', '..##oo######oo##..', '.###oo######oo###.', '.################.',
        '..###oo####oo###..', '...############...')
MOUTHS = {  # 18 columns; the small white blocks are the teeth
    'happy': SMILE, 'wink': SMILE, 'relaxed': SMILE,
    'sad': ('.....########.....', '..####......####..', '.##............##.'),
    'flat': ('.################.', '..#oo#......#oo#..', '..####......####..'),
    'surprised': YAWN,
    'asleep': ('.......####.......', '.......#oo#.......', '.......####.......'),
    'angry': ('..##############..', '.##oo##oooo##oo##.', '.##oo##oooo##oo##.', '..##############..'),
    'brave': ('..............###.', '.##############...', '..#oo#......#oo#..', '..####......####..'),
}


def draw(mood, at=None, mouth=None):
    """at is the middle row of the skull: lower means deeper in the water."""
    a = Art(WIDTH)
    x, y = X, at or HEAD_Y[mood]
    a.blob((14, 43, 14, 11))  # the back showing above the water
    a.arc(12, 38, 6, 4, 200, 320, width=1.2)
    for s, (across, up) in zip((-1, 1), EARS[mood]):
        a.blob((x + s * across, y - up, 3.8, 4.4, s * 25), line=1.8)
    a.blob((x, y - 1.5, 12, 11))  # skull
    a.blob((x, y + 10, 16, 9.5))  # muzzle
    water(a, WIDTH)
    image = a.result()
    for s, column in ((-1, x - 7), (1, x + 3)):
        rows = WINK if mood == 'wink' and s == 1 else EYES.get(mood, OPEN)
        top = y - 4 if mood in BROWS else y - 5
        stamp(image, column, top, mirrored(rows) if s == 1 and mood == 'angry' else rows)
        if mood in BROWS:
            rows = BROWS[mood]
            stamp(image, x - 6 if s == -1 else x + 1, y - 7, rows if s == -1 else mirrored(rows))
    mouth = mouth or MOUTHS[mood]
    top = y + (10 if mouth is YAWN else 11)
    for dy, row in enumerate(mouth):  # whatever is under water stays hidden
        if top + dy < 42:
            stamp(image, x - 9, top + dy, (row,))
    for left in (x - 9, x + 5):
        if y + 7 < 42:
            stamp(image, left, y + 5, ('.##.', '####', '.##.'))  # nostrils
    return image


# name: (mood, arguments for draw)
POSES = {
    'peeking out': ('happy', {}),
    'yawning': ('asleep', {'at': 22, 'mouth': YAWN}),
    'almost under water': ('happy', {'at': 34}),
}
