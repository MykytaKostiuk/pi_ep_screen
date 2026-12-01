"""Pictures of the idioms about timing."""
from math import pi, sin

from . import props
from .canvas import BIG_FONT, INK, PAPER, RED, picture, archived


@picture('Jump the gun')
def jump_the_gun(s):
    # A flight already booked, while the date is still open.
    _flight_ticket(s, 1, 4)
    s.center(34, 38, 'booked!', BIG_FONT)
    props.calendar_page(s, 74, 6)
    s.center(87, 11, '?', BIG_FONT)
    s.center(87, 38, 'date?')
    s.center(126, 10, 'too', BIG_FONT)
    s.center(126, 27, 'soon!', BIG_FONT)


@picture('Miss the boat')
def miss_the_boat(s):
    # The ticket window is shut: no ticket this time.
    s.box(3, 5, 87, 52, width=2)
    s.box(0, 1, 90, 7, filled=True)
    s.box(7, 11, 83, 30, filled=True, colour=RED)
    s.center(45, 12, 'SOLD OUT', BIG_FONT, fill=PAPER)
    for y in (35, 40, 45):
        s.line((9, y), (81, y))
    s.polygon([(97, 5), (139, 5), (139, 11), (135, 15), (139, 19), (139, 25), (97, 25), (97, 19),
               (101, 15), (97, 11)], width=2)
    s.cross(118, 15, size=7, width=3)
    s.center(117, 32, 'too late!', BIG_FONT)
    s.ground()


@picture('Better late than never')
def better_late_than_never(s):
    # The card arrives days after the birthday, and is still welcome.
    _envelope(s, 9, 9)
    s.center(26, 38, '+7 days')
    s.add('daisy', 'happy', center=74)
    s.text(103, 7, 'late', BIG_FONT)
    s.tick(137, 15, width=3)
    s.text(101, 31, 'never', BIG_FONT)
    s.cross(145, 40, 3, width=2)


@picture('Out of the blue')
def out_of_the_blue(s):
    # The phone suddenly rings, and takes its owner by surprise.
    s.add('beetroot', 'surprised', 'popping up', right=s.width)
    s.d.rounded_rectangle([9, 1, 45, 51], radius=5, outline=INK, fill=PAPER, width=2)
    s.line((22, 6), (32, 6), width=2)
    s.center(28, 13, 'old')
    s.center(28, 26, 'friend')
    s.circle(27, 44, 3)
    for side, edge in ((-1, 9), (1, 45)):
        for start, end in (((3, 11), (7, 8)), ((3, 24), (8, 24)), ((3, 37), (7, 40))):
            s.line((edge + side * start[0], start[1]), (edge + side * end[0], end[1]), width=2)
    s.center(73, 14, 'ring!', BIG_FONT)
    s.center(73, 31, 'ring!', BIG_FONT)


@archived('Look before you leap')
def look_before_you_leap(s):
    # Read the contract closely, and only then sign it.
    s.box(1, 1, 38, 51, width=2)
    for y in (8, 14, 20, 26, 32):
        s.line((6, y), (32, y))
    s.cross(9, 43, size=2, width=1)
    s.line((14, 45), (33, 45))
    props.magnifier(s, 35, 24, 10, (13, 17))
    s.text(62, 7, '1. read', BIG_FONT)
    s.text(62, 29, '2. sign', BIG_FONT)
    s.tick(113, 16, width=3)
    _pen(s, 127, 22)


@picture('Back to square one')
def back_to_square_one(s):
    for number in range(1, 5):
        left = (number - 1) * 25 + 1
        first = number == 1
        s.box(left, 35, left + 25, 52, filled=first)
        s.center(left + 13, 36, str(number), BIG_FONT, fill=PAPER if first else INK)
    # From the last square all the way back to the first one.
    s.d.arc([13, 2, 89, 42], 180, 360, fill=INK, width=2)
    s.line((88, 21), (88, 32), width=2)
    s.arrow((14, 21), (14, 32))
    s.center(51, 13, 'again', BIG_FONT)
    s.cross(128, 13, size=8, width=3)
    s.center(128, 26, 'test')
    s.center(128, 39, 'failed')


@picture('Go with the flow')
def go_with_the_flow(s):
    otter = s.add('otter', 'relaxed', left=0)
    _river(s, otter.right)
    # The current winds along, and the otter is happy to follow it.
    points = [(x, round(33 + 5 * sin((x - 64) * 2 * pi / 40))) for x in range(64, 139)]
    s.line(*points, width=3)
    s.arrow(points[-1], (147, 29), width=3)
    s.center(105, 5, 'OK, sure!', BIG_FONT)


def _flight_ticket(s, left, top):
    """A ticket with a plane on it, 68 wide and 30 high."""
    s.box(left, top, left + 68, top + 30, width=2)
    for y in range(top + 3, top + 29, 5):
        s.line((left + 50, y), (left + 50, y + 2))
    x, y = left + 25, top + 15
    s.polygon([(x - 17, y - 2), (x + 14, y - 2), (x + 18, y), (x + 14, y + 2), (x - 17, y + 2)], filled=True)
    s.polygon([(x - 3, y - 2), (x - 10, y - 12), (x - 5, y - 12), (x + 7, y - 2)], filled=True)
    s.polygon([(x - 3, y + 2), (x - 10, y + 12), (x - 5, y + 12), (x + 7, y + 2)], filled=True)
    s.polygon([(x - 17, y - 2), (x - 20, y - 8), (x - 16, y - 8), (x - 11, y - 2)], filled=True)
    s.tick(left + 54, top + 15)


def _envelope(s, left, top):
    """A letter on its way, 36 wide and 24 high, with speed lines before it."""
    s.box(left, top, left + 36, top + 24, width=2)
    s.line((left, top), (left + 18, top + 13), (left + 36, top), width=2)
    for y, length in ((top + 5, 5), (top + 12, 7), (top + 19, 4)):
        s.line((left - 2 - length, y), (left - 2, y))


def _pen(s, x, y):
    """A pen writing, its point at the bottom left."""
    s.line((x + 4, y + 18), (x + 18, y - 6), width=6)
    s.polygon([(x, y + 25), (x + 2, y + 16), (x + 7, y + 19)], filled=True)
    s.line((x - 4, y + 28), (x + 3, y + 26), (x + 8, y + 29), (x + 16, y + 27))


def _river(s, left):
    """Carry the otter's waves on to the right edge."""
    wave = s.image.crop((left - 16, 48, left - 4, s.height))
    for x in range(left - 4, s.width, wave.width):
        s.image.paste(wave, (x, 48))
