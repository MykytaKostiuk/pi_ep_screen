"""Pictures of the idioms about rest, time and leaving."""
from .canvas import BIG_FONT, INK, PAPER, picture


@picture('Call it a day')
def call_it_a_day(s):
    cow = s.add('cow', 'relaxed', left=0)
    s.speech(65, 2, 116, 31, (cow.right + 1, 22))
    s.center(91, 5, 'done for')
    s.center(91, 17, 'today!')
    _clock_face(s, 135, 13, 11, (4, 6))
    # The tools are put down: a closed paint tin and a brush beside it.
    _paint_tin(s, 125, 35)
    _brush(s, 70, 46)
    s.ground(62, 149)


@picture('Hit the sack')
def hit_the_sack(s):
    koala = s.add('koala', 'asleep', pose='waving', mirrored=True, left=0)
    s.text(koala.right + 4, 1, 'night!', BIG_FONT)
    s.arrow((62, 36), (74, 36), width=3)
    _bed(s, 80, 149)
    s.moon(138, 10, 8)
    _zed(s, 106, 17, 4)
    _zed(s, 116, 6, 7)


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
    s.add('cat', 'flat', pose='pointing', mirrored=True, left=40)
    # A desk with a laptop, a lamp and a pile of papers still to do.
    s.box(92, 40, 149, 42, filled=True)
    s.line((96, 43), (96, 52), width=2)
    s.line((145, 43), (145, 52), width=2)
    s.polygon([(98, 21), (115, 21), (118, 37), (101, 37)], width=2)
    s.circle(108, 29, 1, filled=True)
    s.box(93, 37, 119, 39, filled=True)
    for y in (37, 34, 31):
        s.box(124, y, 135, y + 3)
    # The lamp is on, bent over the work.
    s.box(138, 37, 148, 39, filled=True)
    s.line((144, 37), (144, 7), (133, 7), (133, 11), width=2)
    s.d.chord([124, 10, 142, 26], 180, 360, fill=INK)
    for start, end in (((126, 22), (123, 26)), ((133, 22), (133, 26)), ((139, 22), (141, 25))):
        s.line(start, end)


@picture('Time flies')
def time_flies(s):
    hare = s.add('hare', 'surprised', left=0)
    s.center(hare.right + 29, 0, 'already?!', BIG_FONT)
    _clock_face(s, 61, 34, 11, (6, 4))
    # The hands race round.
    s.d.arc([42, 15, 80, 53], 290, 30, fill=INK, width=2)
    s.line((75, 38), (77, 45), (82, 40), width=2)
    # Months blowing away, one after another.
    for left, top, month in ((101, 29, 'May'), (123, 5, 'Dec')):
        _calendar_page(s, left, top, month)
        for offset, length in ((6, 7), (12, 10), (18, 5)):
            s.line((left - 3 - length, top + offset), (left - 3, top + offset))


@picture('Once in a blue moon')
def once_in_a_blue_moon(s):
    s.add('deer', 'surprised', left=0)
    s.center(94, 0, 'so rare!', BIG_FONT)
    # Many days, and it happens on just one of them.
    for row in range(2):
        for column in range(7):
            left, top = 48 + column * 14, 23 + row * 16
            if (row, column) == (1, 4):
                s.box(left - 2, top - 2, left + 10, top + 10, filled=True)
                _star(s, left + 4, top + 4)
            else:
                s.box(left, top, left + 8, top + 8)


@picture('Hit the road')
def hit_the_road(s):
    s.text(2, 1, 'bye!', BIG_FONT)
    _suitcase(s, 4, 32)
    dog = s.add('dachshund', 'happy', pose='wagging its tail', left=30)
    s.arrow((dog.right + 3, 31), (dog.right + 17, 31), width=3)
    # A road running to the horizon, where the sun is rising.
    s.line((95, 18), (149, 18))
    s.d.chord([127, 8, 147, 28], 180, 360, outline=INK, fill=PAPER, width=2)
    for start, end in (((137, 2), (137, 5)), ((126, 7), (129, 10)), ((148, 7), (145, 10))):
        s.line(start, end)
    s.polygon([(90, 52), (111, 18), (118, 18), (146, 52)], width=2)
    for start, end, width in (((115, 22), (115, 25), 1), ((116, 31), (116, 36), 2), ((116, 43), (117, 50), 3)):
        s.line(start, end, width=width)


def _clock_face(s, x, y, radius, hand):
    s.circle(x, y, radius, width=2)
    s.line((x, y), (x, y - radius + 3), width=2)
    s.line((x, y), (x + hand[0], y + hand[1]), width=2)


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


def _calendar_page(s, left, top, month):
    s.box(left, top, left + 25, top + 21, width=2)
    s.box(left, top, left + 25, top + 5, filled=True)
    s.center(left + 13, top + 6, month)


def _star(s, x, y):
    s.d.polygon([(x, y - 5), (x + 1, y - 1), (x + 5, y - 1), (x + 2, y + 1), (x + 3, y + 5), (x, y + 2),
                 (x - 3, y + 5), (x - 2, y + 1), (x - 5, y - 1), (x - 1, y - 1)], fill=PAPER)


def _suitcase(s, left, top):
    s.d.arc([left + 5, top - 6, left + 17, top + 6], 180, 360, fill=INK, width=2)
    s.box(left, top, left + 22, top + 19, width=2)
    for x in (left + 5, left + 17):
        s.line((x, top), (x, top + 19), width=2)
