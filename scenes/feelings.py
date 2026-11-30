"""Pictures of the idioms about feelings, health and luck."""
from .canvas import BIG_FONT, INK, PAPER, picture


@picture('Under the weather')
def under_the_weather(s):
    daisy = s.add('daisy', 'sad', left=0)
    s.text(daisy.right + 5, 3, 'achoo!', BIG_FONT)
    _tissue_box(s, daisy.right + 8, 36)
    _thermometer(s, 107, 4)
    s.text(118, 11, '37.8°', BIG_FONT)


@picture('On cloud nine')
def on_cloud_nine(s):
    cherry = s.add('cherry', 'relaxed', left=19)
    for x, y, size in ((8, 10, 6), (9, 36, 4), (cherry.right + 9, 38, 4)):
        _heart(s, x, y, size)
    for x, y in ((cherry.right + 8, 9), (140, 42), (115, 43)):
        s.spark(x, y, 4)
    _heart(s, 138, 8, 5)
    s.center(112, 18, 'so happy!', BIG_FONT)


@picture('Get cold feet')
def get_cold_feet(s):
    # The giraffe shrinks back from the stage that waits for it.
    giraffe = s.add('giraffe', 'surprised', 'leaning left', left=6)
    for x, y in ((9, 33), (13, 45)):
        s.line((x, y - 4), (x - 3, y - 2), (x, y), (x - 3, y + 2), (x, y + 4))
    s.drop(giraffe.right + 1, 28)
    s.drop(giraffe.right + 7, 41)
    s.speech(55, 2, 99, 34, (giraffe.right - 1, 14))
    s.center(78, 4, "I can't", BIG_FONT)
    s.center(78, 18, 'do it!', BIG_FONT)
    _microphone_on_stage(s, 127)


@picture('Pull yourself together')
def pull_yourself_together(s):
    panicking = s.add('paperclip', 'surprised', left=10)
    for y in (22, 31, 40):
        s.line((panicking.left - 8, y - 2), (panicking.left - 3, y))
        s.line((panicking.right + 7, y - 2), (panicking.right + 2, y))
    s.drop(panicking.left - 5, 9)
    s.drop(panicking.right + 5, 9)
    calm = s.add('paperclip', 'relaxed', right=144)
    middle = (panicking.right + calm.left) // 2
    s.center(middle + 2, 10, 'calm down', BIG_FONT)
    s.arrow((middle - 17, 36), (middle + 17, 36), width=3)
    s.ground()


@picture('A blessing in disguise')
def a_blessing_in_disguise(s):
    # Rain that spoils the day is what makes the flower bloom.
    _rain_cloud(s, 2, 3)
    s.center(15, 38, 'bad?')
    s.add('daisy', 'sad', left=26)
    s.arrow((80, 33), (95, 33), width=3)
    s.add('daisy', 'happy', left=102)
    s.center(91, 1, 'good!')
    for x, y in ((146, 8), (147, 30)):
        s.spark(x, y, 3)


@picture('Break a leg')
def break_a_leg(s):
    # The performer stands between the curtains of a stage.
    stage = 62
    s.box(0, 0, stage, 2, filled=True)
    _curtain(s, 0, 1)
    _curtain(s, stage, -1)
    s.ground(0, stage)
    s.add('beetroot', 'happy', 'pulled out', center=stage // 2)
    hare = s.add('hare', 'wink', 'paw raised', mirrored=True, right=150)
    s.speech(67, 5, hare.left - 4, 39, (hare.left + 3, 20))
    middle = (67 + hare.left - 4) // 2 - 1
    s.center(middle, 8, 'Good', BIG_FONT)
    s.center(middle, 22, 'luck!', BIG_FONT)


@picture('By the skin of my teeth')
def by_the_skin_of_my_teeth(s):
    eagle = s.add('eagle', 'relaxed', left=0)
    s.drop(eagle.left + 6, 9)
    s.drop(eagle.right - 4, 15)
    # A score bar that ends a hair beyond the pass mark.
    mark = 103
    s.center(mark - 10, 1, 'pass: 50')
    s.box(54, 21, 147, 33, width=2)
    s.box(54, 21, mark + 6, 33, filled=True)
    s.line((mark, 14), (mark, 36), width=2)
    s.line((mark, 21), (mark, 33), width=2, fill=PAPER)
    s.center(mark + 8, 35, '51!', BIG_FONT)
    s.text(55, 35, 'phew!', BIG_FONT)
    s.tick(133, 11, width=3)


@picture('With flying colours')
def with_flying_colours(s):
    eagle = s.add('eagle', 'happy', 'wings spread', left=0)
    # A test paper with full marks.
    left = eagle.right + 6
    s.box(left, 2, left + 42, 50, width=2)
    s.center(left + 22, 5, 'TEST')
    s.line((left + 5, 19), (left + 37, 19))
    s.center(left + 22, 22, '100%', BIG_FONT)
    s.tick(left + 16, 43)
    _trophy(s, 127, 17)
    for x, y in ((108, 8), (147, 6), (110, 41), (145, 41)):
        s.spark(x, y, 2)
    for x, y in ((118, 4), (137, 5), (106, 25), (147, 31)):
        s.box(x, y, x + 1, y + 1, filled=True)


def _tissue_box(s, left, top):
    s.polygon([(left + 8, top), (left + 10, top - 11), (left + 14, top - 6), (left + 19, top - 12),
               (left + 18, top)])
    s.box(left, top, left + 27, 52, width=2)
    s.line((left + 6, top + 4), (left + 21, top + 4), width=2)


def _thermometer(s, x, top):
    s.d.rounded_rectangle([x - 3, top, x + 3, 42], radius=3, outline=INK, fill=PAPER)
    s.circle(x, 43, 6, filled=True)
    s.box(x - 1, 18, x + 1, 40, filled=True)
    for y in range(top + 5, 34, 5):
        s.line((x + 4, y), (x + 6, y))


def _heart(s, x, y, size):
    half = size // 2
    for centre in (x - half, x + half):
        s.d.ellipse([centre - half - 1, y - half - 1, centre + half + 1, y + half], fill=INK)
    s.d.polygon([(x - size - 1, y), (x + size + 1, y), (x, y + size + 1)], fill=INK)


def _microphone_on_stage(s, x):
    s.circle(x, 18, 6, filled=True)
    for dx, dy in ((-2, -2), (2, 0), (-1, 3)):
        s.d.point((x + dx, 18 + dy), fill=PAPER)
    s.line((x, 24), (x, 43), width=3)
    s.line((x - 8, 43), (x + 8, 43), width=2)
    s.box(x - 22, 46, x + 22, 52, filled=True)
    # Beams of the spotlights.
    s.line((x - 22, 1), (x - 12, 12))
    s.line((x + 22, 1), (x + 12, 12))


def _rain_cloud(s, left, top):
    for x, y, radius in ((6, 9, 6), (13, 6, 6), (20, 9, 6)):
        s.circle(left + x, top + y, radius, filled=True)
    s.box(left + 6, top + 9, left + 20, top + 15, filled=True)
    for x, y in ((6, 19), (14, 19), (22, 19), (10, 27), (18, 27)):
        s.line((left + x, top + y), (left + x - 2, top + y + 4), width=2)


def _curtain(s, edge, side):
    """A stage curtain hanging along the column edge, gathered towards side (1 or -1)."""
    s.polygon([(edge, 0), (edge + side * 11, 0), (edge + side * 5, 28), (edge + side * 9, 52),
               (edge, 52)], filled=True)
    s.line((edge + side * 3, 7), (edge + side * 2, 28), (edge + side * 4, 48), fill=PAPER)


def _trophy(s, x, top):
    for left in (x - 14, x + 4):
        s.d.ellipse([left, top + 2, left + 10, top + 12], outline=INK, width=2)
    s.d.chord([x - 10, top - 15, x + 10, top + 17], 0, 180, fill=INK)
    s.box(x - 10, top, x + 10, top + 2, filled=True)
    s.line((x, top + 16), (x, top + 24), width=3)
    s.box(x - 8, top + 24, x + 8, top + 29, filled=True)
