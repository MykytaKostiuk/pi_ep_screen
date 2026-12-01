"""Pictures of the idioms about feelings, health and luck."""
from . import props
from .canvas import BIG_FONT, INK, PAPER, RED, picture, archived


@picture('Under the weather')
def under_the_weather(s):
    # Looking poorly, sneezing, with a slightly raised temperature.
    cow = s.add('cow', 'sad', left=0)
    s.speech(66, 1, 119, 20, (cow.right + 2, 21))
    s.center(94, 3, 'achoo!', BIG_FONT)
    _thermometer(s, 139, 4)
    s.center(104, 23, '37.8°', BIG_FONT)
    s.center(102, 39, 'a bit ill')


@archived('On cloud nine')
def on_cloud_nine(s):
    cherry = s.add('cherry', 'relaxed', 'swinging', left=11)
    for x, y, size in ((6, 9, 4), (6, 27, 4), (cherry.right + 6, 45, 4)):
        _heart(s, x, y, size)
    s.box(72, 0, 147, 37, width=2)
    s.center(110, 1, 'You got', BIG_FONT)
    s.center(110, 18, 'the job!', BIG_FONT)
    s.center(111, 39, 'so happy!')


@picture('Get cold feet')
def get_cold_feet(s):
    # Shrinking back from the wedding that is a day away.
    deer = s.add('deer', 'surprised', 'leaning left', left=6)
    for x, y in ((4, 33), (8, 45)):
        s.line((x, y - 4), (x - 3, y - 2), (x, y), (x - 3, y + 2), (x, y + 4))
    s.drop(deer.right + 3, 30)
    s.speech(55, 2, 99, 34, (deer.right + 3, 19))
    s.center(78, 4, "I can't", BIG_FONT)
    s.center(78, 18, 'do it!', BIG_FONT)
    s.center(76, 38, 'tomorrow:')
    _church(s, 126)


@picture('Pull yourself together')
def pull_yourself_together(s):
    # A racing pulse settles into a gentle one.
    s.line((1, 34), (6, 34), (10, 18), (16, 48), (22, 14), (28, 49), (34, 20), (39, 40), (43, 34),
           (49, 34), width=2, fill=RED)
    s.center(75, 1, 'calm down', BIG_FONT)
    s.arrow((58, 34), (90, 34), width=3)
    s.line(*[(x, 34 + (0, -2, -3, -2, 0, 2, 3, 2)[(x // 3) % 8]) for x in range(99, 149, 3)], width=2)


@picture('A blessing in disguise')
def a_blessing_in_disguise(s):
    # A job lost, which leads to a better one.
    props.briefcase(s, 2, 10)
    s.cross(43, 21, size=6, width=3)
    s.center(25, 38, 'job lost')
    s.arrow((57, 21), (84, 21), width=3)
    props.briefcase(s, 103, 10)
    for x, y in ((95, 5), (143, 7), (95, 28), (144, 28)):
        s.spark(x, y, 4)
    s.center(117, 38, 'better one!')


@picture('Break a leg')
def break_a_leg(s):
    # A stage with its microphone waiting, just before the show.
    stage = 66
    s.box(0, 0, stage, 2, filled=True)
    _curtain(s, 0, 1)
    _curtain(s, stage, -1)
    s.ground(0, stage)
    _microphone(s, stage // 2)
    s.center(109, 2, 'Good', BIG_FONT)
    s.center(109, 18, 'luck!', BIG_FONT)
    s.center(109, 38, 'in 5 min')


@archived('By the skin of my teeth')
def by_the_skin_of_my_teeth(s):
    # A score bar that ends a hair beyond the pass mark, and great relief.
    s.add('hippo', 'relaxed', left=0)
    mark = 129
    s.center(102, 1, 'pass: 50', BIG_FONT)
    s.box(59, 21, 148, 33, width=2)
    s.box(59, 21, mark + 5, 33, filled=True)
    s.line((mark, 17), (mark, 36), width=2)
    s.line((mark, 21), (mark, 33), width=2, fill=PAPER)
    s.center(mark + 7, 36, '51!', BIG_FONT)
    s.text(62, 36, 'phew!', BIG_FONT)
    s.tick(136, 11, width=3)


@picture('With flying colours')
def with_flying_colours(s):
    # A driving test passed with full marks, and wings spread in triumph.
    s.add('eagle', 'happy', 'wings spread', left=0)
    left = 59
    s.box(left, 2, left + 44, 50, width=2)
    s.center(left + 23, 4, 'driving')
    s.line((left + 5, 19), (left + 39, 19))
    s.center(left + 23, 22, '100%', BIG_FONT)
    s.tick(left + 17, 41)
    _trophy(s, 127, 17)
    for x, y in ((109, 8), (147, 6), (110, 41), (145, 41)):
        s.spark(x, y, 2)
    for x, y in ((118, 4), (137, 5), (107, 25), (147, 31)):
        s.box(x, y, x + 1, y + 1, filled=True)


def _thermometer(s, x, top):
    s.d.rounded_rectangle([x - 3, top, x + 3, 42], radius=3, outline=INK, fill=PAPER)
    s.circle(x, 43, 6, filled=True)
    s.circle(x, 43, 4, filled=True, colour=RED)
    s.box(x - 1, 18, x + 1, 40, filled=True, colour=RED)
    for y in range(top + 5, 34, 5):
        s.line((x + 4, y), (x + 6, y))


def _heart(s, x, y, size):
    half = size // 2
    for centre in (x - half, x + half):
        s.d.ellipse([centre - half - 1, y - half - 1, centre + half + 1, y + half], fill=INK)
    s.d.polygon([(x - size - 1, y), (x + size + 1, y), (x, y + size + 1)], fill=INK)
    s.d.line([(x, y - half - 1), (x, y - half)], fill=PAPER)  # the notch


def _church(s, x):
    """A chapel with a steeple and a cross, centred on x."""
    s.box(x - 20, 31, x + 20, 52, width=2)
    s.polygon([(x - 23, 32), (x, 20), (x + 23, 32)], width=2)
    s.box(x - 5, 14, x + 5, 25, width=2)
    s.polygon([(x - 7, 15), (x, 8), (x + 7, 15)], filled=True)
    s.box(x - 1, 0, x, 8, filled=True)
    s.box(x - 3, 2, x + 2, 3, filled=True)
    s.d.rounded_rectangle([x - 5, 38, x + 5, 52], radius=5, fill=INK)
    for side in (-1, 1):
        s.box(x + side * 13 - 2, 37, x + side * 13 + 2, 44, filled=True)


def _microphone(s, x):
    """A microphone on its stand in the beams of two spotlights."""
    s.circle(x, 18, 7, filled=True)
    for dx, dy in ((-3, -2), (2, 0), (-1, 3)):
        s.d.point((x + dx, 18 + dy), fill=PAPER)
    s.line((x, 24), (x, 48), width=3)
    s.line((x - 10, 49), (x + 10, 49), width=3)
    s.line((x - 19, 5), (x - 11, 13))
    s.line((x + 19, 5), (x + 11, 13))


def _curtain(s, edge, side):
    """A stage curtain hanging along the column edge, gathered towards side (1 or -1)."""
    s.polygon([(edge, 0), (edge + side * 11, 0), (edge + side * 5, 28), (edge + side * 9, 52),
               (edge, 52)], filled=True)
    s.polygon([(edge, 3), (edge + side * 9, 3), (edge + side * 3, 28), (edge + side * 7, 50), (edge, 50)],
              filled=True, colour=RED)
    s.line((edge + side * 3, 5), (edge + side, 28), (edge + side * 3, 49))


def _trophy(s, x, top):
    for left in (x - 14, x + 4):
        s.d.ellipse([left, top + 2, left + 10, top + 12], outline=INK, width=2)
    s.d.chord([x - 10, top - 15, x + 10, top + 17], 0, 180, fill=INK)
    s.box(x - 10, top, x + 10, top + 2, filled=True)
    s.line((x, top + 16), (x, top + 24), width=3)
    s.box(x - 8, top + 24, x + 8, top + 29, filled=True)
