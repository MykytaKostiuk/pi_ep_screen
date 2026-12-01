"""Pictures of the idioms about rest, time and leaving."""
from . import props
from .canvas import BIG_FONT, INK, PAPER, RED, picture, archived


@picture('Call it a day')
def call_it_a_day(s):
    # A wall only half painted, and the tools put down until tomorrow.
    _half_painted_wall(s, 0, 52)
    s.center(88, 3, 'done for', BIG_FONT)
    s.center(88, 19, 'today!', BIG_FONT)
    _clock_face(s, 136, 14, 11, (4, 6))
    # A closed paint tin and a brush beside it.
    _paint_tin(s, 125, 35)
    _brush(s, 70, 46)
    s.ground()


@picture('Hit the sack')
def hit_the_sack(s):
    koala = s.add('koala', 'asleep', 'dozing on the tree', mirrored=True, left=0)
    s.speech(65, 3, 108, 20, (koala.right + 3, 22), 'to bed!')
    _bed(s, 77, 149)
    s.moon(138, 10, 8)
    _zed(s, 118, 17, 4)
    _zed(s, 113, 3, 7)


@picture('Take it easy')
def take_it_easy(s):
    hippo = s.add('hippo', 'relaxed', left=24)
    _sun(s, 11, 11)
    # The water carries on across the whole picture.
    _waves(s, 0, hippo.left)
    _waves(s, hippo.right, s.width)
    s.center(115, 2, 'just relax', BIG_FONT)
    _floating_drink(s, 112, 44)


@picture('Burn the midnight oil')
def burn_the_midnight_oil(s):
    _night_window(s, 1, 1, 37, 34)
    s.center(20, 36, '00:00', BIG_FONT)
    # A desk with a laptop, a cup of coffee and a pile of papers still to do.
    s.box(44, 40, 149, 42, filled=True)
    s.line((49, 43), (49, 52), width=2)
    s.line((144, 43), (144, 52), width=2)
    s.polygon([(53, 15), (79, 15), (82, 37), (56, 37)], width=2)
    s.circle(67, 26, 2, filled=True)
    s.box(50, 37, 86, 39, filled=True)
    _mug(s, 92, 27)
    for y in (37, 34, 31, 28):
        s.box(110, y, 123, y + 3)
    # The lamp is on, bent over the work.
    s.box(137, 37, 148, 39, filled=True)
    s.line((143, 37), (143, 7), (132, 7), (132, 11), width=2)
    s.d.chord([123, 10, 141, 26], 180, 360, fill=INK)
    for start, end in (((125, 22), (122, 26)), ((132, 22), (132, 26)), ((138, 22), (140, 25))):
        s.line(start, end)


@picture('Time flies')
def time_flies(s):
    s.center(35, 0, 'already?!', BIG_FONT)
    _clock_face(s, 30, 34, 11, (6, 4))
    # The hands race round.
    s.d.arc([11, 15, 49, 53], 290, 30, fill=INK, width=2)
    s.line((44, 38), (46, 45), (51, 40), width=2)
    # Months blowing away, one after another.
    for left, top, month in ((75, 29, 'May'), (122, 4, 'Dec')):
        props.calendar_page(s, left, top, month)
        for offset, length in ((6, 5), (12, 8), (18, 3)):
            s.line((left - 3 - length, top + offset), (left - 3, top + offset))


@archived('Once in a blue moon')
def once_in_a_blue_moon(s):
    # A month of days, and it happens on just one of them.
    s.box(0, 0, 100, 52, width=2)
    s.box(0, 0, 100, 8, filled=True)
    for row in range(3):
        for column in range(7):
            left, top = 6 + column * 13, 14 + row * 13
            if (row, column) == (1, 4):
                s.box(left - 2, top - 2, left + 10, top + 10, filled=True, colour=RED)
                props.star(s, left + 4, top + 4, fill=PAPER)
            else:
                s.box(left, top, left + 8, top + 8)
    s.center(126, 10, 'very', BIG_FONT)
    s.center(126, 27, 'rare!', BIG_FONT)


@picture('Hit the road')
def hit_the_road(s):
    # Waving goodbye as the loaded car sets off.
    eagle = s.add('eagle', 'happy', 'waving a wing', left=0)
    s.speech(61, 3, 90, 20, (eagle.right + 1, 19), 'bye!')
    _suitcase(s, 106, 9)
    props.car(s, 93, 25)
    for left, y in ((74, 33), (68, 39), (76, 45)):
        s.line((left, y), (left + 14, y), width=2)
    s.ground(eagle.right + 3, 149)


def _clock_face(s, x, y, radius, hand):
    s.circle(x, y, radius, width=2)
    s.line((x, y), (x, y - radius + 3), width=2)
    s.line((x, y), (x + hand[0], y + hand[1]), width=2)


def _half_painted_wall(s, left, right):
    """A wall painted from the left up to a ragged edge half way across."""
    middle = (left + right) // 2
    s.box(left, 2, right, 52, width=2)
    edge = [(middle + shift, y) for shift, y in ((3, 2), (-3, 12), (4, 22), (-2, 33), (3, 43), (-1, 52))]
    s.polygon([(left, 2), *edge, (left, 52)], filled=True)


def _bed(s, left, right):
    """A bed with its head on the right: a plump pillow and a dotted blanket."""
    s.box(right - 4, 23, right, 52, filled=True)
    s.box(left, 32, left + 3, 52, filled=True)
    s.box(left + 3, 41, right - 5, 46, width=2)
    s.d.ellipse([right - 23, 29, right - 5, 41], outline=INK, fill=PAPER, width=2)
    s.d.rounded_rectangle([left + 3, 33, right - 21, 42], radius=4, fill=INK)
    for x in range(left + 9, right - 27, 8):
        s.d.rectangle([x, 36, x + 1, 37], fill=PAPER)
    s.d.line([(right - 26, 34), (right - 26, 41)], fill=PAPER, width=2)


def _zed(s, x, y, size):
    s.line((x, y), (x + size, y), (x, y + size), (x + size, y + size))


def _paint_tin(s, left, top):
    """A tin with its lid on, a handle and a run of paint."""
    s.d.arc([left, top - 7, left + 20, top + 9], 180, 360, fill=INK)
    s.box(left, top + 2, left + 20, 51, width=2)
    s.box(left - 1, top, left + 21, top + 3, filled=True)
    for x, bottom in ((left + 5, top + 8), (left + 8, top + 11), (left + 11, top + 6)):
        s.line((x, top + 3), (x, bottom), width=3)


def _brush(s, left, y):
    """A paintbrush lying flat, bristles to the right; y is its middle row."""
    s.d.rounded_rectangle([left, y - 2, left + 20, y + 2], radius=2, fill=INK)
    s.d.point((left + 3, y), fill=PAPER)
    s.box(left + 20, y - 5, left + 28, y + 5, width=2)
    s.polygon([(left + 28, y - 5), (left + 39, y - 5), (left + 35, y - 2), (left + 41, y),
               (left + 35, y + 2), (left + 39, y + 5), (left + 28, y + 5)], filled=True)


def _mug(s, left, top):
    """A steaming mug, its bottom 13 rows below top."""
    s.d.arc([left + 8, top + 2, left + 15, top + 10], 270, 90, fill=INK, width=2)
    s.d.rounded_rectangle([left, top, left + 11, top + 13], radius=3, outline=INK, fill=PAPER, width=2)
    for x in (left + 3, left + 7):
        s.line((x + 1, top - 9), (x, top - 7), (x + 1, top - 5), (x, top - 3))


def _sun(s, x, y):
    s.circle(x, y, 5, filled=True)
    for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
        s.line((x + dx * 8, y + dy * 8), (x + dx * 11, y + dy * 11), width=2)
    for dx, dy in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
        s.line((x + dx * 6, y + dy * 6), (x + dx * 8, y + dy * 8), width=2)


def _waves(s, left, right):
    """Water between two columns, in step with the water around the hippo."""
    for y in (45, 50):
        for x in range(left, right):
            lift = 0 if (x // 4) % 2 else 1
            s.d.line([(x, y - lift), (x, y - lift + 1)], fill=INK)


def _floating_drink(s, x, y):
    """A glass with a straw standing on a swim ring; (x, y) is the middle of the ring."""
    s.line((x + 3, y - 12), (x + 9, y - 24), width=2)
    s.polygon([(x - 8, y - 18), (x + 8, y - 18), (x + 2, y - 8), (x - 2, y - 8)], width=2)
    s.polygon([(x - 4, y - 14), (x + 4, y - 14), (x + 1, y - 9), (x - 1, y - 9)], filled=True)
    s.line((x, y - 8), (x, y - 3), width=2)
    s.d.ellipse([x - 13, y - 4, x + 13, y + 3], outline=INK, fill=PAPER, width=2)


def _night_window(s, left, top, right, bottom):
    s.box(left, top, right, bottom, filled=True)
    s.d.ellipse([left + 6, top + 6, left + 22, top + 22], fill=PAPER)
    s.d.ellipse([left + 12, top + 2, left + 28, top + 18], fill=INK)
    for x, y in ((left + 28, top + 9), (left + 24, top + 25), (left + 8, top + 28)):
        s.d.line([(x - 2, y), (x + 2, y)], fill=PAPER)
        s.d.line([(x, y - 2), (x, y + 2)], fill=PAPER)


def _suitcase(s, left, top):
    """A suitcase tied on a roof, 24 wide and 16 high below its handle."""
    s.d.arc([left + 6, top - 5, left + 18, top + 5], 180, 360, fill=INK, width=2)
    s.box(left, top, left + 24, top + 16, width=2)
    for x in (left + 6, left + 18):
        s.line((x, top), (x, top + 16), width=2)
