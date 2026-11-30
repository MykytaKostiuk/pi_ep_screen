"""Pictures of the idioms about studying, skills and problems."""
from .canvas import BIG_FONT, picture

# Rays of light around a bulb, as (x1, y1, x2, y2) from the middle of its glass.
RAYS = ((0, -12, 0, -15), (-9, -8, -12, -11), (9, -8, 12, -11), (-12, 1, -17, 1), (12, 1, 17, 1))


@picture('Hit the books')
def hit_the_books(s):
    s.add('koala', 'brave', left=7)
    # A tall pile of books still to be read, and the open one being studied.
    for index, (left, filled) in enumerate(((122, True), (125, False), (121, True), (124, False), (122, True))):
        _closed_book(s, left, 43 - index * 8, filled)
    _open_book(s, 93, 33)
    s.center(93, 0, 'study', BIG_FONT)
    s.center(93, 15, 'hard!', BIG_FONT)
    s.drop(4, 12)
    s.drop(5, 24)
    s.ground(67)


@picture('Get the hang of it')
def get_the_hang_of_it(s):
    # First every ball is dropped; after practice they all stay in the air.
    clumsy = s.add('hare', 'sad', left=0)
    s.cross(6, 6, size=4, width=2)
    for x in (clumsy.right + 4, clumsy.right + 12):
        s.circle(x, 48, 3, filled=True)
    s.circle(36, 5, 3, filled=True)
    # In two parts: at this size the font joins the "r" to the "a".
    left = 66 - (s.text_width('practice') + 1) // 2
    s.text(left, 10, 'pr')
    s.text(left + s.text_width('pr') + 1, 10, 'actice')
    s.arrow((55, 30), (82, 30), width=3)
    skilled = s.add('hare', 'happy', 'both paws up', left=89)
    for x, y in ((89, 4), (94, 21), (skilled.right + 5, 17)):
        s.circle(x, y, 3, filled=True)
    s.tick(138, 45, width=3)


@picture('Learn the ropes')
def learn_the_ropes(s):
    # A newcomer on the first day, shown the steps of the job by an old hand.
    s.add('hare', 'happy', left=0)
    s.box(39, 1, 88, 51, width=2)
    s.center(64, 2, 'new job')
    s.line((41, 16), (86, 16))
    for number, y in enumerate((17, 27, 37), start=1):
        s.text(44, y, f'{number}.')
        s.line((54, y + 6), (68, y + 6), width=2)
    for y in (23, 33):
        s.tick(73, y)
    s.add('chimpanzee', 'happy', 'waving', mirrored=True, right=150)


@picture('Rule of thumb')
def rule_of_thumb(s):
    s.add('paperclip', pose='pointing', left=0)
    # A handy tip card: one cup of rice to two cups of water.
    s.box(39, 0, 149, 52, width=2)
    s.center(94, 2, 'easy tip:', BIG_FONT)
    _cup(s, 50, 21, rice=True)
    s.center(72, 19, ':', BIG_FONT)
    _cup(s, 83, 21)
    _cup(s, 112, 21)
    s.center(58, 37, '1 rice')
    s.center(105, 37, '2 water')


@picture('Think outside the box')
def think_outside_the_box(s):
    # The same old things stay in the box; the bright new idea is found outside it.
    s.box(0, 17, 40, 50, width=2)
    s.center(20, 2, 'usual')
    for x in (10, 20, 30):
        for y in (27, 40):
            s.box(x - 3, y - 3, x + 3, y + 3)
    s.add('giraffe', 'happy', 'leaning right', left=47)
    _shining_bulb(s, 119, 16)
    s.center(119, 36, 'new idea!', BIG_FONT)


@picture('A tough nut to crack')
def a_tough_nut_to_crack(s):
    tiger = s.add('tiger', 'sad', left=0)
    s.drop(5, 5)
    s.drop(tiger.right - 1, 12)
    # A baffling problem, after several failed tries.
    s.box(52, 1, 106, 36, width=2)
    s.center(79, 3, 'x\u00b2+\u221ay', BIG_FONT)
    s.center(79, 19, '= ???', BIG_FONT)
    for x in (62, 79, 96):
        s.cross(x, 45, size=4, width=2)
    s.center(129, 10, 'so', BIG_FONT)
    s.center(129, 27, 'hard!', BIG_FONT)


@picture('Read between the lines')
def read_between_the_lines(s):
    # The letter says one thing; the sharp-eyed reader sees what is really meant.
    s.box(0, 1, 41, 51, width=2)
    s.center(21, 4, '"I\'m')
    s.center(21, 17, 'fine."')
    for y in (34, 47):
        s.line((6, y), (35, y))
    s.drop(21, 40)
    s.add('eagle', 'flat', 'pointing', mirrored=True, left=44)
    s.thought(104, 1, 149, 40, (94, 24))
    s.center(127, 6, "he's")
    s.center(127, 20, 'sad!', BIG_FONT)


def _closed_book(s, left, top, filled):
    """A book lying flat, seen from the side of its spine."""
    s.box(left, top, left + 25, top + 8, filled=filled)
    s.line((left + 5, top + 1), (left + 5, top + 7), fill=255 if filled else 0)


def _open_book(s, middle, top):
    """An open book, its pages sagging towards the spine."""
    for side in (-1, 1):
        edge = middle + side * 24
        s.polygon([(edge, top), (middle + side * 12, top - 2), (middle, top + 4),
                   (middle, top + 20), (middle + side * 12, top + 15), (edge, top + 17)], width=2)
        for y in (top + 4, top + 8, top + 12):
            s.line((middle + side * 5, y + 2), (middle + side * 19, y))


def _cup(s, left, top, rice=False):
    """A measuring cup, full of rice grains or of water."""
    s.polygon([(left, top), (left + 15, top), (left + 13, top + 14), (left + 2, top + 14)], width=1)
    if rice:
        for y in range(top + 4, top + 13, 3):
            for x in range(left + 4 + y % 2, left + 13, 3):
                s.line((x, y), (x, y + 1))
    else:
        s.polygon([(left + 1, top + 5), (left + 14, top + 5), (left + 13, top + 14), (left + 2, top + 14)],
                  filled=True)


def _shining_bulb(s, x, y):
    """A large light bulb switched on, centred on its glass."""
    s.circle(x, y, 8, width=2)
    s.box(x - 4, y + 8, x + 4, y + 15, filled=True)
    s.line((x - 4, y + 11), (x + 4, y + 11), fill=255)
    s.line((x - 3, y - 1), (x, y + 3), (x + 3, y - 1))
    s.line((x, y + 3), (x, y + 7))
    for x1, y1, x2, y2 in RAYS:
        s.line((x + x1, y + y1), (x + x2, y + y2), width=2)
