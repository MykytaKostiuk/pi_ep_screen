"""Pictures of the idioms about timing."""
from math import pi, sin

from .canvas import BIG_FONT, INK, PAPER, picture


@picture('Jump the gun')
def jump_the_gun(s):
    s.add('paperclip', 'surprised', left=0)
    # The hare is already over the start line while the countdown is still running.
    for y in range(2, 53, 8):
        s.box(30, y, 33, y + 4, filled=True)
    for left, y in ((39, 25), (36, 34), (39, 43)):
        s.line((left, y), (53, y), width=2)
    s.add('hare', 'brave', 'both paws up', left=56)
    s.center(128, 3, '3.. 2..', BIG_FONT)
    s.center(128, 22, 'too', BIG_FONT)
    s.center(128, 37, 'soon!', BIG_FONT)


@picture('Miss the boat')
def miss_the_boat(s):
    s.add('cow', 'sad', 'head down', left=0)
    # A ticket window that has just been shut.
    s.box(65, 5, 145, 52, width=2)
    s.box(61, 1, 149, 7, filled=True)
    s.box(70, 11, 140, 30, filled=True)
    s.center(106, 12, 'SOLD OUT', BIG_FONT, fill=PAPER)
    for y in (35, 40, 45):
        s.line((71, y), (139, y))
    s.ground()


@picture('Better late than never')
def better_late_than_never(s):
    s.add('hippo', 'happy', left=0)
    # The present arrives after its time, and is still welcome.
    s.clock(67, 14, 10, (5, 3))
    s.gift(59, 36, 16)
    s.text(84, 7, 'late', BIG_FONT)
    s.tick(130, 15, width=3)
    s.text(84, 31, 'never', BIG_FONT)
    s.cross(135, 39, 5, width=3)


@picture('Out of the blue')
def out_of_the_blue(s):
    s.add('paperclip', 'surprised', left=0)
    s.center(36, 12, '!?', BIG_FONT)
    _jack_in_the_box(s, 62)
    s.center(121, 18, 'surprise!', BIG_FONT)


@picture('Look before you leap')
def look_before_you_leap(s):
    # Stopping at the edge of a cliff to look down before jumping.
    s.polygon([(0, 43), (39, 43), (36, 47), (39, 49), (35, 52), (0, 52)], filled=True)
    s.add('deer', 'flat', 'bending down', left=0, dy=-10)
    s.polygon([(42, 52), (47, 45), (52, 52), (58, 42), (64, 52), (70, 46), (76, 52)], filled=True)
    s.polygon([(81, 45), (149, 45), (149, 52), (83, 52), (85, 49), (81, 47)], filled=True)
    # The line of sight, down into the gap.
    for step in range(3):
        x, y = 47 + step * 7, 33 + step * 3
        s.line((x, y), (x + 3, y + 1), width=2)
    s.thought(59, 2, 98, 20, (50, 21), 'safe?')
    s.center(123, 9, 'think', BIG_FONT)
    s.center(123, 26, 'first', BIG_FONT)


@picture('Back to square one')
def back_to_square_one(s):
    for number in range(1, 5):
        left = (number - 1) * 21
        first = number == 1
        s.box(left, 35, left + 21, 52, filled=first)
        s.center(left + 11, 36, str(number), BIG_FONT, fill=PAPER if first else INK)
    # From the last square all the way back to the first one.
    s.d.arc([10, 2, 74, 42], 180, 360, fill=INK, width=2)
    s.line((73, 21), (73, 32), width=2)
    s.arrow((11, 21), (11, 32))
    s.center(42, 13, 'again', BIG_FONT)
    s.add('chimpanzee', 'sad', mirrored=True, right=150)


@picture('Go with the flow')
def go_with_the_flow(s):
    otter = s.add('otter', 'relaxed', left=0)
    _river(s, otter.right)
    # The current winds along, and the otter is happy to follow it.
    points = [(x, round(33 + 5 * sin((x - 64) * 2 * pi / 40))) for x in range(64, 139)]
    s.line(*points, width=3)
    s.arrow(points[-1], (147, 29), width=3)
    s.center(105, 5, 'OK, sure!', BIG_FONT)


def _jack_in_the_box(s, middle):
    """A toy head that has just sprung out of its box."""
    s.box(middle - 15, 36, middle + 15, 52, width=2)
    s.polygon([(middle, 40), (middle + 4, 44), (middle, 48), (middle - 4, 44)], filled=True)
    s.polygon([(middle + 15, 36), (middle + 24, 25), (middle + 27, 29), (middle + 19, 38)])
    s.line((middle, 36), (middle - 7, 33), (middle + 7, 30), (middle - 7, 27), (middle, 25), width=2)
    s.polygon([(middle - 8, 12), (middle - 13, 1), (middle - 3, 7), (middle, 0), (middle + 3, 7),
               (middle + 13, 1), (middle + 8, 12)], filled=True)
    s.circle(middle, 16, 9, width=2)
    for x in (middle - 3, middle + 3):
        s.box(x - 1, 12, x, 14, filled=True)
    s.d.chord([middle - 5, 14, middle + 5, 22], 0, 180, fill=INK)
    for side in (-1, 1):  # it is still shaking from the jump
        for start, end in (((13, 13), (18, 12)), ((12, 19), (17, 22))):
            s.line((middle + side * start[0], start[1]), (middle + side * end[0], end[1]), width=2)


def _river(s, left):
    """Carry the otter's waves on to the right edge."""
    wave = s.image.crop((left - 16, 48, left - 4, s.height))
    for x in range(left - 4, s.width, wave.width):
        s.image.paste(wave, (x, 48))
