"""An otter floating on its back, usually with a shell."""
from PIL import ImageDraw

from .kit import PAPER, Art, mirrored, poly, stamp

WIDTH = 58
X = 37  # the middle of the head


PAW = ('..#####..',
       '.#ooooo#.',
       '#ooooooo#',
       '#o#ooo#o#',
       '.#######.')


def place(image, centre_x, bottom, rows=PAW):
    """A pattern centred on centre_x, with a white rim, ending on the row 'bottom'."""
    left, top = round(centre_x - len(rows[0]) / 2), bottom - len(rows) + 1
    d = ImageDraw.Draw(image)
    for dy, row in enumerate(rows):
        for dx, p in enumerate(row):
            if p != '.':
                d.rectangle([left + dx - 1, top + dy - 1, left + dx + 1, top + dy], fill=255)
    stamp(image, left, top, rows)


def tail(a, points, widths):
    """A thick tail that tapers to its tip."""
    for (start, end), width in zip(zip(points, points[1:]), widths):
        a.stroke(start, end, width=width)


# Ears: ((left across, left up), (right across, right up)) from the middle of the head.
EARS = {
    'happy': ((12.5, 6), (12.5, 6)), 'sad': ((13.5, 2.5), (13.5, 2.5)),
    'flat': ((13, 4.5), (13, 4.5)), 'surprised': ((12.5, 8), (12.5, 8)),
    'wink': ((12.5, 6), (13.5, 3)), 'relaxed': ((13, 5), (13, 5)),
    'asleep': ((13.5, 3), (13.5, 3)), 'angry': ((14, 3.5), (14, 3.5)),
    'brave': ((12, 8), (12, 8)),
}
HEAD_Y = {'happy': 23, 'sad': 25, 'flat': 24, 'surprised': 22, 'wink': 23, 'relaxed': 24,
          'asleep': 26, 'angry': 24, 'brave': 21}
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
SMILE = ('##....##', '.######.')
MOUTHS = {  # 8 columns, inside the muzzle
    'happy': SMILE, 'wink': SMILE,
    'sad': ('.######.', '##....##'),
    'flat': ('.######.', '.######.'),
    'surprised': ('..####..', '..#oo#..', '..####..'),
    'relaxed': ('.#....#.', '..####..'),
    'asleep': ('...##...', '..#..#..', '...##...'),
    'angry': ('########', '#o#oo#o#', '#o#oo#o#', '########'),
    'brave': ('......##', '.#####..'),
}
# Placed pixel by pixel: a webbed hind foot, a dark front paw and a ridged shell.
FOOT = ('.#.#.#.',
        '#o#o#o#',
        '#ooooo#',
        '.#ooo#.',
        '..###..')
MITT = ('.###.',
        '#####',
        '#####',
        '.###.')
CLAM = ('....#####....',
        '..##o#o#o##..',
        '.#oo#o#o#oo#.',
        '#ooo#o#o#ooo#',
        '#oooo#o#oooo#',
        '.###ooooo###.',
        '....#####....')


def head(a, x, y, mood):
    a.oval(x, y + 1, 15.2, 12.7, fill=PAPER)  # keeps the head apart from dark fur
    for s, (across, up) in zip((-1, 1), EARS[mood]):
        a.oval(x + s * across, y - up, 5, 5, fill=PAPER)
        a.oval(x + s * across, y - up, 3.8, 3.8)
    a.blob((x, y + 1, 14, 11.5))
    if mood not in BROWS:  # a sleek dark crown, left out where eyebrows need the room
        poly(a, ((x - 9, y - 7.5), (x - 4, y - 10.5), (x + 4, y - 10.5), (x + 9, y - 7.5),
                 (x + 3, y - 8), (x, y - 6), (x - 3, y - 8)))
    a.blob((x, y + 5, 11, 6.2), line=1.5)  # muzzle
    for s in (-1, 1):
        a.stroke((x + s * 10, y + 3), (x + s * 20, y + 1), width=1)
        a.stroke((x + s * 10, y + 6), (x + s * 19, y + 9), width=1)


def draw(mood, raised=None, shell=True):
    """raised is what a lifted front paw holds: 'paw' (waving) or 'shell'."""
    raised = raised or {'surprised': 'paw', 'angry': 'paw', 'brave': 'shell'}.get(mood)
    shell = shell and mood != 'asleep' and raised != 'shell'
    a = Art(WIDTH)
    x, y = X, HEAD_Y[mood]
    tail(a, ((10, 43), (5, 40), (2.5, 34)), (6.5, 3.4))
    a.stroke((9, 40), (6, 35), width=4)  # hind legs
    a.stroke((16, 39), (15, 33), width=4)
    a.oval(23, 42.5, 21, 8.8)  # dark back
    a.oval(24, 40.5, 17.5, 5.6, fill=PAPER)  # pale belly
    head(a, x, y, mood)
    for left in range(-2, WIDTH, 12):  # the water
        a.stroke((left, 50), (left + 3, 48.5), (left + 6, 50), (left + 9, 51.5), (left + 12, 50),
                 width=1.8)
    image = a.result()
    for s, column in ((-1, x - 8), (1, x + 4)):
        rows = WINK if mood == 'wink' and s == 1 else EYES.get(mood, OPEN)
        top = y - 4 if mood in BROWS else y - 5
        stamp(image, column, top, mirrored(rows) if s == 1 and mood == 'angry' else rows)
        if mood in BROWS:
            rows = BROWS[mood]
            stamp(image, x - 7 if s == -1 else x + 2, y - (6 if mood == 'brave' else 7),
                  rows if s == -1 else mirrored(rows))
    stamp(image, x - 3, y, ('######', '######', '.####.', '..##..'))  # nose
    for left in (x - 8, x + 5):
        stamp(image, left, y + 4, ('#.#', '...', '.#.'))  # whisker dots
    stamp(image, x - 4, y + 5, MOUTHS[mood])
    place(image, 6, 36, FOOT)
    if not raised:
        place(image, 15, 34, FOOT)
    else:
        d = ImageDraw.Draw(image)
        d.line([(24, 41), (14, 28)], fill=255, width=8)
        d.line([(23, 41), (14, 29)], fill=0, width=4)
    if shell:
        place(image, 23, 43, CLAM)
        place(image, 15, 43, MITT)
        if raised != 'paw':
            place(image, 31, 43, MITT)
    elif not raised:
        place(image, 20, 42, MITT)
        place(image, 27, 42, MITT)
    if raised == 'shell':
        place(image, 12, 27, CLAM)
        place(image, 14, 30, MITT)
    elif raised == 'paw':
        place(image, 13, 29, MITT if mood == 'angry' else FOOT)
    return image


# name: (mood, arguments for draw)
POSES = {
    'floating with a shell': ('happy', {}),
    'waving': ('happy', {'raised': 'paw', 'shell': False}),
    'showing the shell': ('happy', {'raised': 'shell'}),
}
