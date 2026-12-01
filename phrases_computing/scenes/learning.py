"""Pictures of the idioms about studying, skills and problems."""
from . import props
from .canvas import BIG_FONT, INK, PAPER, picture

# Rays of light around a bulb, as (x1, y1, x2, y2) from the middle of its glass.
RAYS = ((0, -12, 0, -15), (-9, -8, -12, -11), (9, -8, 12, -11), (-12, 1, -17, 1), (12, 1, 17, 1))


@picture('Hit the books')
def hit_the_books(s):
    # A lamp over the open book, and a tall pile still to be read.
    _desk_lamp(s)
    _open_book(s, 58, 31)
    for index, (left, filled) in enumerate(((122, True), (123, False), (121, True), (123, False), (122, True))):
        _closed_book(s, left, 43 - index * 8, filled)
    s.center(101, 0, 'study', BIG_FONT)
    s.center(101, 15, 'hard!', BIG_FONT)
    s.ground()


@picture('Get the hang of it')
def get_the_hang_of_it(s):
    # First the car weaves all over the road; after practice it drives straight.
    props.car(s, 0, 17)
    s.line((0, 49), (9, 45), (19, 51), (29, 45), (39, 51), (45, 48), width=2)
    s.cross(8, 7, size=4, width=2)
    s.split_center(75, 10, 'pr', 'actice')
    s.arrow((60, 30), (89, 30), width=3)
    props.car(s, 97, 17)
    s.line((92, 49), (149, 49), width=2)
    s.tick(128, 9, width=3)


@picture('Learn the ropes')
def learn_the_ropes(s):
    # A helper points a newcomer through the steps of the job.
    s.add('paperclip', 'happy', 'pointing', left=0)
    s.box(40, 1, 89, 51, width=2)
    s.split_center(65, 2, 'new ', 'job')
    s.line((42, 16), (87, 16))
    for number, y in enumerate((17, 27, 37), start=1):
        s.text(45, y, f'{number}.')
        s.line((55, y + 6), (69, y + 6), width=2)
    for y in (23, 33):
        s.tick(74, y)
    s.add('otter', 'surprised', right=s.width)


@picture('Rule of thumb')
def rule_of_thumb(s):
    # A handy tip: one cup of rice to two cups of water.
    s.add('paperclip', 'wink', 'pointing', left=0)
    s.center(94, 2, 'easy tip:', BIG_FONT)
    _cup(s, 50, 21, rice=True)
    s.center(76, 19, ':', BIG_FONT)
    _cup(s, 92, 21)
    _cup(s, 122, 21)
    s.center(58, 37, '1 rice')
    s.split_center(115, 37, '2 w', 'ater')


@picture('Think outside the box')
def think_outside_the_box(s):
    # The same old things stay in the box; the bright new idea is found outside it.
    s.box(0, 17, 40, 50, width=2)
    s.center(20, 2, 'usual')
    for x in (10, 20, 30):
        for y in (27, 40):
            s.box(x - 3, y - 3, x + 3, y + 3)
    s.d.arc([30, 8, 72, 46], 195, 315, fill=INK, width=2)
    s.arrow((61, 9), (68, 14))
    _shining_bulb(s, 77, 33)
    s.center(121, 12, 'new', BIG_FONT)
    s.center(121, 28, 'idea!', BIG_FONT)


@picture('A tough nut to crack')
def a_tough_nut_to_crack(s):
    # A baffling problem, after several failed tries.
    s.box(12, 1, 84, 35, width=2)
    s.center(48, 3, 'x²+√y', BIG_FONT)
    s.center(48, 19, '= ???', BIG_FONT)
    for x in (27, 48, 69):
        s.cross(x, 45, size=4, width=2)
    s.center(120, 9, 'so', BIG_FONT)
    s.center(120, 27, 'hard!', BIG_FONT)


@picture('Read between the lines')
def read_between_the_lines(s):
    # The letter says it is fine; between its lines hides what its writer really feels.
    s.box(0, 1, 60, 51, width=2)
    s.center(30, 3, '"I\'m fine."')
    for y in (16, 47):
        s.line((6, y), (54, y), width=2)
    props.magnifier(s, 27, 32, 11, (19, 11))
    s.center(27, 25, 'sad')
    writer = s.add('chimpanzee', 'sad', mirrored=True, right=s.width)
    s.arrow((64, 31), (writer.left - 5, 31), width=3)


def _closed_book(s, left, top, filled):
    """A book lying flat, seen from the side of its spine."""
    s.box(left, top, left + 25, top + 8, filled=filled)
    s.line((left + 5, top + 1), (left + 5, top + 7), fill=PAPER if filled else INK)


def _open_book(s, middle, top):
    """An open book, its pages sagging towards the spine."""
    for side in (-1, 1):
        edge = middle + side * 24
        s.polygon([(edge, top), (middle + side * 12, top - 2), (middle, top + 4),
                   (middle, top + 20), (middle + side * 12, top + 15), (edge, top + 17)], width=2)
        for y in (top + 4, top + 8, top + 12):
            s.line((middle + side * 5, y + 2), (middle + side * 19, y))


def _desk_lamp(s):
    """A lamp at the left edge, shining down to the right."""
    s.box(2, 48, 22, 51, filled=True)
    s.line((12, 48), (5, 28), (17, 11), width=3)
    s.polygon([(13, 7), (22, 3), (32, 17), (22, 23)], filled=True)
    for start, end in (((31, 22), (35, 26)), ((25, 25), (27, 30)), ((34, 15), (39, 17))):
        s.line(start, end, width=2)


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
    s.line((x - 4, y + 11), (x + 4, y + 11), fill=PAPER)
    s.line((x - 3, y - 1), (x, y + 3), (x + 3, y - 1))
    s.line((x, y + 3), (x, y + 7))
    for x1, y1, x2, y2 in RAYS:
        s.line((x + x1, y + y1), (x + x2, y + y2), width=2)
