"""120x50 black pictures that show what each phrase means (not its literal words).

Characters (rabbits, cats, dogs, bears, foxes and flowers) appear where the
meaning is about people; other phrases use objects, signs and diagrams.

draw_picture(phrase) returns a 1-bit image, or None if the phrase has no picture.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

PICTURE_WIDTH = 120
PICTURE_HEIGHT = 50

_FONTS_DIR = Path(__file__).with_name('fonts')
_FONT = ImageFont.truetype(str(_FONTS_DIR / 'Ubuntu-Regular.ttf'), 11)
_BIG_FONT = ImageFont.truetype(str(_FONTS_DIR / 'Ubuntu-Regular.ttf'), 14)
_PICTURES = {}


def draw_picture(phrase):
    scene = _PICTURES.get(phrase)
    if scene is None:
        return None
    image = Image.new('1', (PICTURE_WIDTH, PICTURE_HEIGHT), 255)
    scene(ImageDraw.Draw(image))
    return image


def _picture(phrase):
    def register(scene):
        _PICTURES[phrase] = scene
        return scene
    return register


# Shapes shared by several pictures. All coordinates are in picture pixels.

def _line(d, *points, width=1):
    d.line(points, fill=0, width=width)


def _box(d, left, top, right, bottom, filled=False, width=1):
    d.rectangle([left, top, right, bottom], outline=0, fill=0 if filled else 255, width=width)


def _circle(d, x, y, radius, filled=False, width=1):
    d.ellipse([x - radius, y - radius, x + radius, y + radius], outline=0,
              fill=0 if filled else 255, width=width)


def _text(d, x, y, text, font=_FONT, fill=0):
    d.text((x, y), text, font=font, fill=fill)


def _center(d, x, y, text, font=_FONT, fill=0):
    """Text centred horizontally on x."""
    _text(d, round(x - d.textlength(text, font=font) / 2), y, text, font, fill)


def _ground(d, left=0, right=119, y=49):
    _line(d, (left, y), (right, y))


def _bubble(d, left, top, right, bottom, tail, text=''):
    d.rounded_rectangle([left, top, right, bottom], radius=5, outline=0, fill=255)
    x = min(max(tail[0], left + 5), right - 9)
    d.polygon([(x, bottom), tail, (x + 5, bottom)], outline=0, fill=255)
    d.line([(x + 1, bottom), (x + 4, bottom)], fill=255)
    if text:
        _center(d, (left + right) / 2 + 1, (top + bottom) // 2 - 7, text)


def _speech(d, left, top, right, bottom, tail, text=''):
    """Speech bubble with the tail on its left or right side, ending at tail."""
    d.rounded_rectangle([left, top, right, bottom], radius=5, outline=0, fill=255)
    edge = left if tail[0] < left else right
    base = min(max(tail[1], top + 5), bottom - 9)
    d.polygon([(edge, base), tail, (edge, base + 4)], outline=0, fill=255)
    d.line([(edge, base + 1), (edge, base + 3)], fill=255)
    if text:
        _center(d, (left + right) / 2 + 1, (top + bottom) // 2 - 7, text)


def _arrow(d, start, end, width=2):
    _line(d, start, end, width=width)
    dx, dy = end[0] - start[0], end[1] - start[1]
    length = max((dx * dx + dy * dy) ** 0.5, 1)
    ux, uy = dx / length, dy / length
    d.polygon([(end[0] + ux, end[1] + uy),
               (end[0] - 5 * ux - 4 * uy, end[1] - 5 * uy + 4 * ux),
               (end[0] - 5 * ux + 4 * uy, end[1] - 5 * uy - 4 * ux)], fill=0)


def _tick(d, x, y, width=2):
    _line(d, (x, y), (x + 3, y + 4), (x + 10, y - 5), width=width)


def _cross(d, x, y, size=4, width=2):
    _line(d, (x - size, y - size), (x + size, y + size), width=width)
    _line(d, (x - size, y + size), (x + size, y - size), width=width)


def _spark(d, x, y, size=3):
    _line(d, (x - size, y), (x + size, y))
    _line(d, (x, y - size), (x, y + size))


def _drop(d, x, y):
    d.polygon([(x, y - 4), (x - 2, y + 1), (x + 2, y + 1)], fill=0)
    _circle(d, x, y + 1, 2, filled=True)


def _clock(d, x, y, radius, hand):
    _circle(d, x, y, radius)
    _line(d, (x, y), (x, y - radius + 3))
    _line(d, (x, y), (x + hand[0], y + hand[1]))


def _moon(d, x, y, radius=6):
    d.ellipse([x - radius, y - radius, x + radius, y + radius], fill=0)
    d.ellipse([x - radius + 4, y - radius - 2, x + radius + 4, y + radius - 2], fill=255)


def _flame(d, x, y, width, height):
    """Fire standing on the point (x, y), with a white inner flame."""
    outer = ((-.35, 0), (-.5, -.2), (-.48, -.45), (-.36, -.68), (-.3, -.46), (-.18, -.4),
             (-.17, -.64), (-.03, -.82), (.1, -1), (.1, -.76), (.22, -.6), (.24, -.42), (.36, -.52),
             (.42, -.74), (.5, -.46), (.5, -.2), (.35, 0))
    inner = ((-.15, 0), (-.22, -.18), (-.12, -.32), (.03, -.54), (.07, -.34), (.2, -.2), (.15, 0))
    for shape, fill in ((outer, 0), (inner, 255)):
        d.polygon([(x + dx * width, y + dy * height) for dx, dy in shape], fill=fill)


def _bulb(d, x, y):
    _circle(d, x, y, 5)
    _box(d, x - 2, y + 5, x + 2, y + 8, filled=True)


def _gift(d, left, top, size=12):
    _box(d, left, top, left + size, top + size)
    _line(d, (left + size // 2, top), (left + size // 2, top + size), width=2)
    _line(d, (left, top + size // 2), (left + size, top + size // 2), width=2)
    d.arc([left + 1, top - 5, left + size // 2, top + 4], 150, 360, fill=0)
    d.arc([left + size // 2, top - 5, left + size - 1, top + 4], 180, 30, fill=0)


# Characters.

def _face(d, x, y, mood):
    for eye in (x - 4, x + 3):
        if mood in ('sleep', 'relaxed'):
            _line(d, (eye - 1, y - 1), (eye, y - 2), (eye + 1, y - 2), (eye + 2, y - 1))
        else:
            d.rectangle([eye, y - 3, eye + 1, y - 1], fill=0)
    if mood == 'wink':
        d.rectangle([x + 2, y - 3, x + 5, y - 1], fill=255)
        _line(d, (x + 2, y - 2), (x + 5, y - 2))
    if mood in ('angry', 'brave'):
        _line(d, (x - 6, y - 6), (x - 2, y - 4))
        _line(d, (x + 6, y - 6), (x + 2, y - 4))
    d.polygon([(x - 2, y + 1), (x + 2, y + 1), (x, y + 3)], fill=0)
    if mood in ('happy', 'relaxed', 'wink'):
        _line(d, (x - 4, y + 3), (x - 2, y + 5), (x + 2, y + 5), (x + 4, y + 3))
    elif mood in ('sad', 'angry'):
        _line(d, (x - 4, y + 6), (x - 2, y + 4), (x + 2, y + 4), (x + 4, y + 6))
    elif mood == 'wow':
        d.ellipse([x - 2, y + 4, x + 2, y + 7], fill=0)
    else:
        _line(d, (x - 2, y + 5), (x + 2, y + 5))


def _head(d, kind, x, y, mood='happy', whiskers=True):
    """Head of a rabbit, cat, dog, bear, fox or flower, centred on (x, y)."""
    face = [x - 9, y - 7, x + 9, y + 7]
    if kind == 'rabbit':
        for left in (x - 8, x + 2):
            d.ellipse([left, y - 17, left + 6, y - 3], outline=0, fill=255)
            _line(d, (left + 3, y - 14), (left + 3, y - 9), width=2)
        d.ellipse(face, outline=0, fill=255, width=2)
    elif kind == 'cat':
        for side in (-1, 1):
            d.polygon([(x + side * 10, y - 1), (x + side * 9, y - 12), (x + side * 2, y - 6)], fill=0)
        d.ellipse(face, outline=0, fill=255, width=2)
        for side in (-1, 1) if whiskers else ():
            for end in (0, 5):
                _line(d, (x + side * 6, y + 2), (x + side * 13, y + end))
    elif kind == 'dog':
        d.ellipse(face, outline=0, fill=255, width=2)
        for left in (x - 13, x + 6):
            d.ellipse([left, y - 7, left + 7, y + 6], fill=0)
    elif kind == 'bear':
        for side in (-1, 1):
            _circle(d, x + side * 8, y - 6, 3, filled=True)
        d.ellipse([x - 10, y - 8, x + 10, y + 8], fill=0)
        d.ellipse([x - 8, y - 6, x + 8, y + 7], fill=255)
    elif kind == 'fox':
        # Tall ears with black tips and a face that ends in a pointed chin.
        for side in (-1, 1):
            d.polygon([(x + side * 11, y - 3), (x + side * 10, y - 15), (x + side * 2, y - 6)],
                      outline=0, fill=255)
            d.polygon([(x + side * 10, y - 15), (x + side * 10, y - 9), (x + side * 6, y - 11)], fill=0)
        d.polygon([(x - 10, y - 6), (x + 10, y - 6), (x + 12, y), (x + 3, y + 8),
                   (x - 3, y + 8), (x - 12, y)], outline=0, fill=255)
        for side in (-1, 1):
            d.polygon([(x + side * 12, y), (x + side * 6, y), (x + side * 7, y + 4)], fill=0)
    else:
        for dx, dy in ((0, -8), (7, -6), (10, 0), (7, 6), (0, 8), (-7, 6), (-10, 0), (-7, -6)):
            _circle(d, x + dx, y + dy, 3, filled=True)
        d.ellipse([x - 8, y - 7, x + 8, y + 7], outline=0, fill=255)
    _face(d, x, y, mood)


def _character(d, kind, x, y=18, mood='happy', left=(-12, 18), right=(12, 18), tail=True,
               whiskers=True):
    """Whole character with the head centred on (x, y), reaching down to y + 31.

    left and right are where the paws (or leaves) are, relative to the head.
    """
    if tail:
        if kind == 'rabbit':
            _circle(d, x + 9, y + 20, 3)
        elif kind == 'cat':
            _line(d, (x + 5, y + 22), (x + 12, y + 23), (x + 15, y + 17), (x + 13, y + 13), width=2)
        elif kind == 'dog':
            _line(d, (x + 5, y + 20), (x + 14, y + 14), width=3)
        elif kind == 'bear':
            _circle(d, x + 8, y + 20, 2, filled=True)
        elif kind == 'fox':
            d.polygon([(x + 4, y + 21), (x + 11, y + 12), (x + 17, y + 11), (x + 17, y + 19),
                       (x + 11, y + 25)], fill=0)
            d.polygon([(x + 13, y + 13), (x + 16, y + 12), (x + 16, y + 16)], fill=255)
    if kind == 'flower':
        _line(d, (x, y + 7), (x, y + 24), width=3)
    else:
        d.ellipse([x - 6, y + 6, x + 6, y + 24], outline=0, fill=0 if kind == 'bear' else 255, width=2)
        if kind == 'bear':
            d.ellipse([x - 3, y + 10, x + 3, y + 21], fill=255)
    for side, paw in ((-1, left), (1, right)):
        end = (x + paw[0], y + paw[1])
        _line(d, (x if kind == 'flower' else x + side * 5, y + 12), end, width=2)
        if kind == 'flower':
            d.ellipse([end[0] - 4, end[1] - 2, end[0] + 4, end[1] + 2], fill=0)
        else:
            _circle(d, end[0], end[1], 1, filled=True)
    if kind == 'flower':
        d.polygon([(x - 8, y + 23), (x + 8, y + 23), (x + 5, y + 31), (x - 5, y + 31)], fill=0)
    else:
        for side in (-1, 1):
            _line(d, (x + side * 3, y + 23), (x + side * 5, y + 29), width=2)
            _line(d, (x + side * 2, y + 30), (x + side * 8, y + 30), width=2)
    _head(d, kind, x, y, mood, whiskers)


# One picture per phrase.

@_picture('Break the ice')
def _break_the_ice(d):
    _character(d, 'rabbit', 13, tail=False, right=(11, 17))
    _character(d, 'fox', 105, tail=False, left=(-9, 18))
    _speech(d, 28, 2, 86, 18, (24, 18), "Hi, I'm Bo.")
    _speech(d, 38, 24, 90, 40, (94, 27), "I'm Max.")
    _ground(d)


@_picture('Hit the books')
def _hit_the_books(d):
    _character(d, 'bear', 19, 17, mood='brave', right=(20, 15), tail=False)
    d.rectangle([0, 37, 119, 49], fill=255)
    _box(d, 2, 37, 117, 40, filled=True)
    _line(d, (8, 40), (8, 49), width=2)
    _line(d, (111, 40), (111, 49), width=2)
    d.polygon([(36, 27), (49, 31), (49, 36), (36, 32)], outline=0, fill=255)
    d.polygon([(62, 27), (49, 31), (49, 36), (62, 32)], outline=0, fill=255)
    for index, left in enumerate((68, 71, 66, 70)):
        _box(d, left, 31 - index * 7, left + 24, 36 - index * 7, filled=index % 2 == 1)
    _drop(d, 35, 8)
    _clock(d, 107, 15, 10, (6, 3))


@_picture('Piece of cake')
def _piece_of_cake(d):
    _character(d, 'cat', 17, mood='relaxed', left=(-13, 9), right=(15, 9))
    _center(d, 70, 2, '1+1=2', _BIG_FONT)
    _tick(d, 96, 11, width=3)
    _box(d, 42, 23, 112, 43, filled=True)
    _center(d, 77, 25, 'EASY!', _BIG_FONT, fill=255)
    _ground(d, 0, 36)


@_picture('Under the weather')
def _under_the_weather(d):
    _character(d, 'dog', 22, mood='sad', left=(-9, 17), right=(10, 17), tail=False)
    # Scarf and thermometer.
    _box(d, 14, 25, 30, 29, filled=True)
    _line(d, (27, 29), (31, 37), width=3)
    _box(d, 43, 4, 47, 22)
    _circle(d, 45, 24, 3, filled=True)
    _line(d, (45, 14), (45, 22))
    for y in (8, 12, 16):
        _line(d, (47, y), (49, y))
    _text(d, 54, 3, '37.8°', _BIG_FONT)
    _text(d, 54, 24, 'achoo!')
    # A box of tissues.
    _box(d, 94, 32, 116, 48)
    d.polygon([(100, 32), (103, 23), (107, 28), (111, 22), (110, 32)], outline=0, fill=255)
    _ground(d)


@_picture('Call it a day')
def _call_it_a_day(d):
    _clock(d, 11, 12, 10, (4, 5))
    # A computer that has been switched off, with its keyboard.
    _box(d, 6, 24, 25, 35, width=2)
    _line(d, (15, 35), (15, 38), width=3)
    _line(d, (28, 36), (38, 36), width=2)
    _box(d, 2, 38, 40, 40, filled=True)
    _line(d, (6, 39), (6, 49), width=2)
    _line(d, (36, 39), (36, 49), width=2)
    _character(d, 'fox', 63, left=(-15, 1), right=(13, 17), tail=False)
    _text(d, 26, 2, 'bye!')
    _arrow(d, (80, 25), (92, 25), width=3)
    _box(d, 97, 7, 117, 49, width=2)
    _circle(d, 102, 29, 1, filled=True)
    _ground(d)


@_picture('Spill the beans')
def _spill_the_beans(d):
    _character(d, 'cat', 15, mood='wink', right=(11, 17))
    _character(d, 'rabbit', 102, mood='wow', tail=False, left=(-10, 6), right=(10, 6))
    _speech(d, 35, 1, 86, 35, (30, 22))
    _center(d, 61, 2, 'secret:')
    # An open padlock.
    _box(d, 49, 25, 64, 33, filled=True)
    d.arc([57, 16, 72, 32], 180, 360, fill=0, width=2)
    d.rectangle([56, 27, 57, 31], fill=255)
    _text(d, 76, 18, '!', _BIG_FONT)
    _ground(d)


@_picture('Once in a blue moon')
def _once_in_a_blue_moon(d):
    _center(d, 60, 0, 'only 1 time', _BIG_FONT)
    _arrow(d, (74, 18), (74, 27))
    for index in range(10):
        x = 4 + index * 11
        _box(d, x, 31, x + 8, 39, filled=index == 6)
    _line(d, (2, 45), (112, 45))
    d.polygon([(117, 45), (111, 42), (111, 48)], fill=0)
    _text(d, 4, 17, 'years')


@_picture('On the same page')
def _on_the_same_page(d):
    _character(d, 'rabbit', 15, tail=False, right=(13, 14))
    _character(d, 'bear', 104, tail=False, left=(-13, 14))
    for left, tail in ((29, (27, 28)), (68, (92, 28))):
        _bubble(d, left, 1, left + 23, 22, tail)
        _bulb(d, left + 11, 8)
    _center(d, 60, 22, '=', _BIG_FONT)
    _center(d, 60, 34, 'agree')
    _ground(d)


@_picture('Cost an arm and a leg')
def _cost_an_arm_and_a_leg(d):
    _character(d, 'fox', 18, mood='wow', left=(-12, 3), right=(12, 3), tail=False)
    # A big price tag.
    d.polygon([(38, 17), (51, 4), (117, 4), (117, 31), (51, 31)], outline=0, fill=255, width=2)
    _circle(d, 48, 17, 2)
    _center(d, 85, 10, '$99,999', _BIG_FONT)
    _center(d, 80, 35, 'too much!')
    _ground(d, 0, 40)


@_picture('Get the hang of it')
def _get_the_hang_of_it(d):
    _character(d, 'dog', 15, mood='sad', tail=False, left=(-11, 14), right=(12, 13))
    for x, y in ((34, 45), (42, 45), (36, 24)):
        _circle(d, x, y, 3)
    _line(d, (36, 15), (36, 18))
    _cross(d, 37, 7)
    _arrow(d, (46, 29), (61, 29), width=3)
    _character(d, 'dog', 85, tail=False, left=(-13, 13), right=(13, 13))
    for x, y in ((66, 6), (85, 3), (104, 6)):
        _circle(d, x, y, 3, filled=True)
    _tick(d, 105, 34, width=3)
    _ground(d)


@_picture('Bite the bullet')
def _bite_the_bullet(d):
    _character(d, 'rabbit', 18, mood='brave', left=(-11, 15), right=(11, 15))
    _drop(d, 33, 8)
    _arrow(d, (36, 31), (55, 31), width=3)
    # A big injection needle.
    _line(d, (60, 31), (74, 31))
    _box(d, 74, 24, 104, 38, width=2)
    for x in range(80, 102, 6):
        _line(d, (x, 24), (x, 30))
    _line(d, (104, 31), (114, 31), width=3)
    _line(d, (115, 22), (115, 40), width=3)
    _center(d, 84, 5, 'I can do it')
    _ground(d)


@_picture('Cut corners')
def _cut_corners(d):
    # A table with a broken leg propped on a can, and a vase tipping over.
    d.polygon([(8, 20), (74, 28), (73, 32), (7, 24)], fill=0)
    _line(d, (13, 24), (13, 48), width=3)
    _line(d, (65, 31), (68, 36), (62, 39), width=3)
    _box(d, 58, 40, 70, 48)
    _line(d, (58, 44), (70, 44))
    d.polygon([(51, 7), (61, 11), (62, 17), (57, 24), (49, 22), (46, 15)], outline=0, fill=255, width=2)
    for y in (6, 12):
        _line(d, (66, y), (71, y - 2))
    _center(d, 98, 5, 'cheap &')
    _center(d, 98, 19, 'sloppy')
    _cross(d, 98, 40, 6, width=3)
    _ground(d)


@_picture('Break a leg')
def _break_a_leg(d):
    # A stage curtain with a scalloped top and folds.
    d.polygon([(0, 0), (13, 0), (7, 22), (10, 49), (0, 49)], fill=0)
    d.polygon([(50, 0), (37, 0), (43, 22), (40, 49), (50, 49)], fill=0)
    for x in (3, 46):
        d.line([(x, 8), (x + 1, 46)], fill=255)
    d.rectangle([0, 0, 50, 2], fill=0)
    for x in range(3, 52, 7):
        _circle(d, x, 2, 3, filled=True)
    _character(d, 'flower', 25, 18, left=(-9, 14), right=(9, 14))
    _ground(d, 0, 50)
    # A four-leaf clover.
    for dx, dy in ((-5, -5), (5, -5), (-5, 5), (5, 5)):
        _circle(d, 84 + dx, 13 + dy, 5, filled=True)
    _line(d, (84, 13), (91, 29), width=2)
    _center(d, 85, 32, 'Good luck!', _BIG_FONT)


@_picture('Hit the sack')
def _hit_the_sack(d):
    _box(d, 3, 16, 8, 49, filled=True)
    _box(d, 8, 34, 86, 42)
    _box(d, 10, 28, 31, 34)
    _head(d, 'rabbit', 23, 25, mood='sleep')
    d.chord([30, 23, 84, 47], 180, 360, fill=0)
    _line(d, (86, 34), (86, 49), width=2)
    _text(d, 38, 8, 'z')
    _text(d, 48, 1, 'Z Z', _BIG_FONT)
    _moon(d, 104, 13, 10)
    _spark(d, 92, 30, 2)
    _spark(d, 113, 32, 2)
    _ground(d)


@_picture('In a nutshell')
def _in_a_nutshell(d):
    _box(d, 2, 2, 40, 48)
    for y in range(6, 47, 4):
        _line(d, (6, y), (36, y))
    _arrow(d, (45, 25), (58, 25), width=3)
    _bubble(d, 63, 8, 117, 35, (70, 45))
    _center(d, 91, 9, 'short &')
    _center(d, 91, 20, 'simple')


@_picture('Better late than never')
def _better_late_than_never(d):
    _clock(d, 11, 12, 10, (7, 4))
    for y in (30, 37, 44):
        _line(d, (2, y), (14, y))
    _character(d, 'fox', 34, left=(-13, 10), right=(17, 14), tail=False)
    _gift(d, 51, 28)
    _text(d, 68, 7, 'late', _BIG_FONT)
    _tick(d, 103, 15, width=3)
    _text(d, 68, 28, 'never', _BIG_FONT)
    _cross(d, 113, 37, 4, width=3)
    _ground(d, 0, 66)


@_picture('The last straw')
def _the_last_straw(d):
    _character(d, 'bear', 18, mood='angry', left=(-13, 4), right=(13, 4), tail=False)
    # A full glass that one more drop makes overflow.
    _line(d, (58, 18), (62, 48), (88, 48), (92, 18), width=2)
    d.polygon([(60, 20), (90, 20), (87, 46), (63, 46)], fill=0)
    for x, y in ((54, 25), (51, 35), (96, 25), (99, 35)):
        _drop(d, x, y)
    _drop(d, 75, 8)
    _arrow(d, (99, 8), (83, 8))
    _center(d, 110, 1, '+1', _BIG_FONT)
    _ground(d, 0, 40)


@_picture('Miss the boat')
def _miss_the_boat(d):
    _character(d, 'dog', 18, mood='sad', tail=False, left=(-9, 20), right=(9, 20))
    _drop(d, 37, 22)
    # A shop that has just shut.
    _box(d, 44, 1, 116, 48, width=2)
    _line(d, (80, 24), (80, 48))
    _box(d, 49, 5, 111, 21, filled=True)
    _center(d, 80, 6, 'SOLD OUT', fill=255)
    _circle(d, 75, 36, 1, filled=True)
    _circle(d, 85, 36, 1, filled=True)
    _ground(d)


@_picture("Pull someone's leg")
def _pull_someones_leg(d):
    _character(d, 'cat', 15, mood='wink', right=(13, 12))
    _character(d, 'fox', 102, mood='wow', tail=False, left=(-10, 4), right=(10, 4))
    _bubble(d, 29, 1, 84, 17, (29, 24), "I'm a king!")
    # A crown that is crossed out.
    d.polygon([(34, 38), (34, 24), (40, 30), (46, 22), (52, 30), (58, 24), (58, 38)], outline=0)
    _cross(d, 46, 32, 9, width=2)
    _center(d, 73, 34, 'joke!')
    _ground(d)


@_picture('Sit on the fence')
def _sit_on_the_fence(d):
    for x in range(40, 78, 9):
        d.polygon([(x, 49), (x, 36), (x + 3, 33), (x + 6, 36), (x + 6, 49)], outline=0, fill=255)
    _line(d, (38, 41), (81, 41), width=2)
    # The rabbit sits on the pickets with its feet hanging in front.
    d.rounded_rectangle([50, 23, 70, 35], radius=6, outline=0, fill=255, width=2)
    for left in (51, 63):
        d.ellipse([left, 34, left + 6, 45], outline=0, fill=255, width=2)
    _head(d, 'rabbit', 60, 17, mood='flat')
    for left, label in ((1, 'YES'), (91, 'NO')):
        _box(d, left, 16, left + 27, 31, width=2)
        _center(d, left + 14, 17, label)
        _line(d, (left + 13, 31), (left + 13, 49), width=2)
    _text(d, 76, 1, '?', _BIG_FONT)
    _ground(d)


@_picture('Speak of the devil')
def _speak_of_the_devil(d):
    _character(d, 'rabbit', 11, tail=False, right=(10, 14), left=(-8, 18))
    _character(d, 'cat', 40, mood='wow', tail=False, left=(-9, 18), right=(9, 18))
    # They talk about the fox...
    _speech(d, 57, 0, 83, 28, (53, 20))
    _head(d, 'fox', 70, 16)
    # ...and the fox walks in.
    _character(d, 'fox', 105, left=(-13, 4), right=(10, 18), tail=False)
    _arrow(d, (92, 39), (70, 39), width=3)
    _text(d, 87, 1, '!', _BIG_FONT)
    _ground(d)


@_picture('On thin ice')
def _on_thin_ice(d):
    _character(d, 'cat', 34, 14, mood='wow', left=(-16, 8), right=(16, 8))
    d.rectangle([0, 43, 119, 49], fill=255)
    _box(d, 0, 43, 66, 46)
    _line(d, (34, 43), (30, 45), (36, 46), width=2)
    _line(d, (36, 44), (46, 43), (52, 46), width=2)
    _line(d, (30, 45), (20, 43), width=2)
    for x in range(2, 62, 14):
        d.arc([x, 47, x + 9, 51], 180, 360, fill=0)
    d.polygon([(96, 1), (119, 36), (73, 36)], outline=0, fill=255, width=3)
    _line(d, (96, 12), (96, 24), width=4)
    _box(d, 94, 28, 98, 31, filled=True)
    _center(d, 96, 37, 'danger')


@_picture('Keep an eye on')
def _keep_an_eye_on(d):
    # A big eye fixed on a bag.
    d.arc([2, 12, 54, 54], 220, 320, fill=0, width=3)
    d.arc([2, -6, 54, 36], 40, 140, fill=0, width=3)
    _circle(d, 28, 24, 8, filled=True)
    d.rectangle([30, 20, 32, 22], fill=255)
    for dx in (-18, -8, 2, 12, 22):
        _line(d, (26 + dx, 11), (26 + dx * 1.15, 5))
    for y in (18, 25, 32):
        for x in range(57, 78, 5):
            _box(d, x, y, x + 1, y + 1, filled=True)
    _box(d, 84, 22, 115, 45, width=2)
    d.arc([91, 10, 108, 32], 180, 360, fill=0, width=3)
    _line(d, (84, 30), (115, 30))
    _ground(d, 78, 119)


@_picture('Rule of thumb')
def _rule_of_thumb(d):
    _bulb(d, 14, 14)
    for start, end in (((14, 5), (14, 1)), ((5, 9), (2, 6)), ((23, 9), (26, 6)),
                       ((5, 16), (1, 17)), ((23, 16), (27, 17))):
        _line(d, start, end)
    _center(d, 14, 31, 'easy')
    # A handy tip card: 1 cup of rice, 2 cups of water.
    _box(d, 33, 1, 118, 48, width=2)
    _center(d, 76, 3, 'quick tip:')
    for x, filled in ((43, True), (78, False), (97, False)):
        d.polygon([(x, 19), (x + 14, 19), (x + 12, 31), (x + 2, 31)], outline=0,
                  fill=0 if filled else 255)
        if not filled:
            _line(d, (x + 3, 24), (x + 11, 24), width=2)
    _center(d, 67, 16, ':', _BIG_FONT)
    _center(d, 51, 33, '1 rice')
    _center(d, 95, 33, '2 water')


@_picture('Jump the gun')
def _jump_the_gun(d):
    _center(d, 19, 14, 'ready..')
    _center(d, 19, 28, '3.. 2..')
    # The start line, which the dog has already left.
    _line(d, (40, 14), (40, 49), width=3)
    _character(d, 'dog', 80, 20, left=(-14, 6), right=(13, 17), tail=False)
    for y in (26, 33, 40):
        _line(d, (46, y), (61, y), width=2)
    _center(d, 89, 0, 'too soon!')
    _ground(d)


@_picture('In hot water')
def _in_hot_water(d):
    _character(d, 'bear', 20, mood='angry', left=(-10, 17), right=(24, 8), tail=False)
    _character(d, 'rabbit', 96, mood='sad', tail=False, left=(-9, 18), right=(9, 18))
    _drop(d, 80, 13)
    _drop(d, 112, 13)
    _drop(d, 115, 25)
    _bubble(d, 40, 1, 74, 17, (34, 22), '#@!')
    _center(d, 62, 33, 'trouble')
    _ground(d)


@_picture('Burn the midnight oil')
def _burn_the_midnight_oil(d):
    # Night window.
    _box(d, 84, 2, 117, 28, filled=True)
    d.ellipse([92, 6, 104, 18], fill=255)
    d.ellipse([97, 4, 109, 16], fill=0)
    for x, y in ((111, 21), (90, 23), (112, 8)):
        d.point([(x, y), (x + 1, y)], fill=255)
    _character(d, 'cat', 18, 17, mood='brave', right=(22, 18), tail=False)
    d.rectangle([0, 38, 119, 49], fill=255)
    _box(d, 2, 38, 117, 41, filled=True)
    _line(d, (8, 41), (8, 49), width=2)
    _line(d, (111, 41), (111, 49), width=2)
    # Laptop and lamp.
    d.polygon([(38, 36), (43, 22), (60, 22), (56, 36)], outline=0, fill=255, width=2)
    _line(d, (34, 36), (58, 36), width=2)
    _line(d, (76, 37), (76, 25), (71, 20), width=2)
    d.polygon([(64, 18), (72, 13), (77, 21)], fill=0)
    _center(d, 53, -2, '00:00', _BIG_FONT)


@_picture('Up in the air')
def _up_in_the_air(d):
    # A signpost pointing both ways, with no choice made.
    _line(d, (60, 14), (60, 49), width=3)
    d.polygon([(60, 17), (22, 17), (14, 23), (22, 30), (60, 30)], outline=0, fill=255)
    d.polygon([(60, 32), (98, 32), (106, 38), (98, 45), (60, 45)], outline=0, fill=255)
    _center(d, 40, 17, 'plan A')
    _center(d, 80, 32, 'plan B')
    _center(d, 60, 0, '? ? ?', _BIG_FONT)
    _ground(d, 40, 80)


@_picture('By the skin of my teeth')
def _by_the_skin_of_my_teeth(d):
    # A score that is barely over the pass mark.
    _center(d, 36, 0, 'pass: 50')
    _box(d, 3, 21, 100, 34, width=2)
    _box(d, 3, 21, 55, 34, filled=True)
    for y in range(13, 22, 4):
        _line(d, (51, y), (51, y + 2))
    d.line([(51, 21), (51, 34)], fill=255)
    _center(d, 54, 35, '51!', _BIG_FONT)
    _tick(d, 105, 29, width=3)
    _text(d, 74, 2, 'phew!', _BIG_FONT)
    _drop(d, 113, 8)


@_picture('Go the extra mile')
def _go_the_extra_mile(d):
    for index, y in enumerate((2, 14, 26)):
        _box(d, 2, y, 11, y + 9)
        _tick(d, 3, y + 5)
        _line(d, (16, y + 5), (46 - index * 4, y + 5), width=2)
    _center(d, 25, 36, 'asked')
    _line(d, (55, 2), (55, 47))
    _box(d, 64, 8, 79, 23, width=2)
    _tick(d, 67, 16, width=3)
    _line(d, (62, 29), (81, 29), width=2)
    _center(d, 79, 36, '+ extra')
    # A star for doing more.
    d.polygon([(104, 5), (108, 17), (119, 17), (110, 24), (114, 37), (104, 29), (94, 37), (98, 24),
               (89, 17), (100, 17)], fill=0)


@_picture('Hang in there')
def _hang_in_there(d):
    # A steep climb to a flag.
    d.polygon([(0, 49), (76, 49), (109, 14), (119, 14), (119, 49)], outline=0, fill=255, width=2)
    _line(d, (112, 14), (112, 1), width=2)
    d.polygon([(112, 1), (97, 5), (112, 10)], fill=0)
    _character(d, 'dog', 64, 18, mood='brave', left=(-8, 22), right=(18, 9), tail=False)
    _drop(d, 82, 8)
    _text(d, 2, 3, "don't", _BIG_FONT)
    _text(d, 2, 20, 'give up!', _BIG_FONT)
    _ground(d)


@_picture('Ring a bell')
def _ring_a_bell(d):
    # Something is heard...
    d.pieslice([4, 12, 28, 40], 180, 360, fill=0)
    d.polygon([(4, 26), (28, 26), (31, 35), (1, 35)], fill=0)
    _circle(d, 16, 39, 3, filled=True)
    for box, angles in (((-1, 8, 13, 28), (150, 240)), ((19, 8, 33, 28), (300, 30))):
        d.arc(box, *angles, fill=0, width=2)
    # ...and it feels familiar.
    _character(d, 'fox', 49, mood='flat', left=(-11, 17), right=(11, 5), tail=False)
    _bubble(d, 66, 2, 118, 31, (64, 34))
    _center(d, 93, 4, 'I know')
    _center(d, 93, 16, 'that...')
    _ground(d)


@_picture('A blessing in disguise')
def _a_blessing_in_disguise(d):
    for dx, dy, radius in ((0, 2, 5), (8, -1, 7), (17, 2, 5)):
        _circle(d, 9 + dx, 10 + dy, radius, filled=True)
    _box(d, 9, 12, 26, 17, filled=True)
    for x in (10, 18, 26):
        _line(d, (x, 20), (x - 3, 27), width=2)
    _center(d, 19, 32, 'bad?', _BIG_FONT)
    _arrow(d, (40, 22), (55, 22), width=3)
    _circle(d, 104, 12, 6, filled=True)
    for dx, dy in ((-11, 0), (11, 0), (0, -10)):
        _line(d, (104 + dx * 0.8, 12 + dy * 0.8), (104 + dx, 12 + dy), width=2)
    for side in (-1, 1):
        _line(d, (104 + side * 7, 19), (104 + side * 10, 22), width=2)
    for x, top in ((68, 13), (82, 21)):
        _line(d, (x, top), (x, 33), width=2)
        for dx, dy in ((-4, 0), (4, 0), (0, -4), (0, 4)):
            _circle(d, x + dx, top + dy, 3)
        _circle(d, x, top, 2, filled=True)
    _center(d, 88, 32, 'good!', _BIG_FONT)


@_picture('Let the cat out of the bag')
def _let_the_cat_out_of_the_bag(d):
    _character(d, 'bear', 16, mood='wow', left=(-4, 10), right=(5, 10), tail=False)
    _character(d, 'rabbit', 102, mood='wow', tail=False, left=(-10, 17), right=(10, 17))
    _bubble(d, 30, 1, 82, 32, (30, 36))
    _center(d, 57, 2, 'surprise')
    _gift(d, 50, 19, 11)
    _center(d, 57, 33, 'oops!', _BIG_FONT)
    _ground(d)


@_picture('The ball is in your court')
def _the_ball_is_in_your_court(d):
    _character(d, 'cat', 15, right=(17, 12), tail=False)
    _character(d, 'dog', 103, mood='flat', left=(-14, 14), right=(10, 18), tail=False)
    _center(d, 59, 1, 'your turn!', _BIG_FONT)
    _arrow(d, (36, 25), (80, 25), width=4)
    _circle(d, 58, 39, 7, width=2)
    d.arc([48, 32, 56, 46], 300, 60, fill=0)
    d.arc([60, 32, 68, 46], 120, 240, fill=0)
    _ground(d)


@_picture('With a grain of salt')
def _with_a_grain_of_salt(d):
    _character(d, 'fox', 17, mood='flat', left=(-9, 17), right=(9, 18), tail=False)
    # One raised eyebrow: doubt.
    _line(d, (11, 13), (15, 13))
    _line(d, (19, 12), (23, 10))
    _speech(d, 36, 7, 68, 27, (31, 22), 'hmm?')
    _box(d, 73, 16, 118, 46, width=2)
    _center(d, 96, 18, 'NEWS:')
    _center(d, 96, 31, 'aliens!')
    _ground(d)


@_picture('Out of the blue')
def _out_of_the_blue(d):
    _character(d, 'cat', 19, mood='wow', left=(-12, 3), right=(12, 3), tail=False)
    _text(d, 36, 8, '!!', _BIG_FONT)
    # A jack-in-the-box jumping out.
    _box(d, 72, 33, 100, 48, width=2)
    d.polygon([(72, 33), (60, 25), (64, 21), (76, 33)], outline=0, fill=255)
    _line(d, (86, 33), (80, 30), (92, 27), (80, 24), (92, 21), (86, 19), width=2)
    _head(d, 'bear', 86, 11)
    for start, end in (((70, 8), (63, 4)), ((103, 8), (111, 4)), ((104, 18), (115, 19))):
        _line(d, start, end, width=2)
    _ground(d)


@_picture('Back to square one')
def _back_to_square_one(d):
    for index in range(5):
        left = 2 + index * 23
        _box(d, left, 29, left + 23, 48, filled=index == 0)
        _center(d, left + 12, 30, str(index + 1), _BIG_FONT, fill=255 if index == 0 else 0)
    d.arc([12, 2, 106, 52], 200, 340, fill=0, width=3)
    d.polygon([(13, 28), (11, 15), (23, 20)], fill=0)
    _center(d, 60, 10, 'start again')


@_picture('Add fuel to the fire')
def _add_fuel_to_the_fire(d):
    _flame(d, 14, 35, 18, 20)
    _center(d, 14, 36, 'bad')
    # Fuel is poured from a can with a handle...
    d.arc([33, 0, 47, 13], 150, 330, fill=0, width=2)
    d.polygon([(34, 9), (52, 4), (58, 19), (40, 25)], fill=0)
    _line(d, (56, 15), (63, 20), width=3)
    for x, y in ((65, 24), (68, 29), (71, 33)):
        _drop(d, x, y)
    _arrow(d, (31, 31), (55, 31), width=3)
    # ...and it gets much bigger.
    _flame(d, 94, 34, 36, 34)
    _center(d, 94, 34, 'worse!', _BIG_FONT)


@_picture('Beat around the bush')
def _beat_around_the_bush(d):
    _character(d, 'rabbit', 14, mood='flat', tail=False, left=(-9, 18), right=(11, 12))
    _bubble(d, 27, 1, 62, 17, (26, 24), 'um...')
    # A target that the long path circles around without hitting.
    for radius, filled in ((11, False), (6, False), (2, True)):
        _circle(d, 90, 26, radius, filled)
    d.arc([68, 5, 112, 47], 200, 150, fill=0, width=2)
    d.polygon([(70, 37), (78, 38), (72, 45)], fill=0)
    _center(d, 46, 20, 'well..')
    _ground(d, 0, 40)


@_picture('Face the music')
def _face_the_music(d):
    _character(d, 'dog', 16, mood='sad', tail=False, left=(-9, 18), right=(11, 18))
    _speech(d, 36, 1, 77, 18, (31, 20), "I'll pay.")
    # The broken window and the ball.
    _box(d, 38, 23, 66, 45, width=2)
    for end in ((40, 25), (64, 27), (42, 43), (63, 43), (52, 24), (65, 36)):
        _line(d, (52, 34), end)
    _circle(d, 76, 42, 4, filled=True)
    _character(d, 'bear', 101, mood='angry', tail=False, left=(-14, 12), right=(10, 18))
    _ground(d)


@_picture('A drop in the ocean')
def _a_drop_in_the_ocean(d):
    # A single coin against a huge goal.
    _center(d, 60, 0, 'need: $1,000,000')
    _box(d, 3, 16, 116, 28, width=2)
    _box(d, 3, 16, 6, 28, filled=True)
    _arrow(d, (24, 39), (9, 32))
    _circle(d, 36, 40, 8, width=2)
    _center(d, 36, 33, '$1')
    _center(d, 83, 32, 'too little', _BIG_FONT)


@_picture('Break even')
def _break_even(d):
    # Level scales: money in equals money out.
    _line(d, (60, 14), (60, 47), width=3)
    _box(d, 50, 47, 70, 49, filled=True)
    _line(d, (24, 14), (96, 14), width=3)
    for x in (24, 96):
        _line(d, (x, 14), (x - 12, 28))
        _line(d, (x, 14), (x + 12, 28))
        _box(d, x - 14, 28, x + 14, 30, filled=True)
    _center(d, 24, 34, 'earn $50')
    _center(d, 94, 34, 'spend $50')
    _center(d, 60, -1, 'profit: 0')


@_picture('Learn the ropes')
def _learn_the_ropes(d):
    # A newcomer asks, and an experienced worker with a tool shows how.
    _character(d, 'rabbit', 14, tail=False, right=(9, 17))
    _speech(d, 33, 2, 84, 18, (29, 17), "I'm new.")
    _character(d, 'bear', 99, tail=False, left=(-10, 18), right=(14, 6))
    _speech(d, 30, 26, 83, 42, (86, 30), 'Like this!')
    # The hammer the bear is demonstrating with, held clear of its head.
    _box(d, 109, 2, 118, 6, filled=True)
    d.rectangle([113, 6, 114, 24], fill=0)
    _ground(d)


@_picture('Call the shots')
def _call_the_shots(d):
    _character(d, 'bear', 15, mood='brave', right=(15, 12), left=(-10, 18), tail=False)
    _speech(d, 34, 2, 83, 18, (29, 14), 'Do this!')
    _character(d, 'dog', 104, tail=False, left=(-10, 18), right=(10, 18))
    _speech(d, 50, 25, 83, 41, (88, 29), 'Yes!')
    _center(d, 36, 35, 'boss')
    _ground(d)


@_picture('Drag your feet')
def _drag_your_feet(d):
    _character(d, 'cat', 15, mood='relaxed', tail=False, left=(-11, 17), right=(11, 17))
    _speech(d, 34, 1, 74, 17, (30, 14), 'later...')
    _clock(d, 53, 34, 12, (7, 4))
    # A task that is still not done.
    _box(d, 79, 5, 117, 46, width=2)
    _center(d, 98, 8, 'to do')
    _box(d, 91, 25, 106, 40, width=2)
    _ground(d, 0, 32)


@_picture('Get cold feet')
def _get_cold_feet(d):
    # Shaking and sweating instead of going ahead.
    _character(d, 'rabbit', 18, mood='wow', tail=False, left=(-10, 17), right=(10, 17))
    for x, side in ((5, -1), (31, 1)):
        for y in (30, 39):
            _line(d, (x, y - 3), (x + side * 2, y), (x, y + 3))
    _drop(d, 34, 12)
    _text(d, 47, 6, 'too scared', _BIG_FONT)
    _text(d, 55, 24, 'to start!', _BIG_FONT)
    _ground(d)


@_picture('Hit the road')
def _hit_the_road(d):
    _character(d, 'fox', 21, left=(-18, 0), right=(15, 15), tail=False)
    # A round paw, waving well clear of the cheek.
    _circle(d, 3, 18, 2, filled=True)
    # A suitcase and a road leading away.
    _box(d, 33, 35, 50, 47, width=2)
    d.arc([37, 30, 46, 40], 180, 360, fill=0, width=2)
    _text(d, 38, 4, 'bye!', _BIG_FONT)
    d.polygon([(55, 49), (86, 12), (96, 12), (118, 49)], outline=0, fill=255, width=2)
    for top, bottom in ((16, 20), (26, 32), (39, 47)):
        _line(d, (90, top), (90 - (top > 30), bottom), width=2)
    _line(d, (72, 12), (118, 12))
    _arrow(d, (52, 25), (68, 25), width=3)
    _ground(d, 0, 55)


@_picture('In the same boat')
def _in_the_same_boat(d):
    _character(d, 'cat', 14, mood='sad', tail=False, right=(11, 17))
    _speech(d, 33, 2, 88, 18, (29, 17), "I'm broke!")
    _character(d, 'dog', 105, mood='sad', tail=False, left=(-10, 18))
    _speech(d, 39, 25, 86, 41, (90, 29), 'Me too!')
    _ground(d)


@_picture('Keep your chin up')
def _keep_your_chin_up(d):
    for dx, dy, radius in ((0, 2, 5), (8, -1, 7), (17, 2, 5)):
        _circle(d, 8 + dx, 10 + dy, radius, filled=True)
    _box(d, 8, 12, 25, 17, filled=True)
    for x in (9, 17, 25):
        _line(d, (x, 21), (x - 3, 29), width=2)
        _line(d, (x - 1, 35), (x - 4, 43), width=2)
    _character(d, 'flower', 48, left=(-12, 11), right=(12, 11))
    _text(d, 72, 6, 'still', _BIG_FONT)
    _text(d, 72, 24, 'smiling!', _BIG_FONT)
    _ground(d)


@_picture('Lend a hand')
def _lend_a_hand(d):
    _character(d, 'bear', 15, tail=False, left=(-10, 18), right=(24, 15))
    _character(d, 'rabbit', 104, tail=False, left=(-24, 15), right=(10, 18))
    # One big box, carried together.
    _box(d, 40, 22, 79, 42, width=2)
    _line(d, (40, 29), (79, 29))
    _center(d, 59, 3, "I'll help!")
    _ground(d)


@_picture('Look before you leap')
def _look_before_you_leap(d):
    # Stopping at the edge of a cliff to look down.
    d.polygon([(0, 40), (42, 40), (36, 49), (0, 49)], fill=0)
    _character(d, 'dog', 18, 9, mood='flat', tail=False, left=(-11, 16), right=(14, 9))
    _speech(d, 40, 1, 75, 17, (35, 9), 'safe?')
    _arrow(d, (47, 23), (58, 36))
    for x in (50, 60, 70):
        d.polygon([(x, 49), (x + 4, 40), (x + 8, 49)], fill=0)
    _text(d, 84, 7, 'think', _BIG_FONT)
    _text(d, 84, 25, 'first', _BIG_FONT)


@_picture('Make ends meet')
def _make_ends_meet(d):
    # The pay only just covers the bills.
    _text(d, 2, 2, 'pay')
    _box(d, 28, 3, 114, 13, filled=True)
    _text(d, 2, 18, 'bills')
    _box(d, 28, 19, 110, 29, width=2)
    for x in range(33, 108, 6):
        _line(d, (x, 27), (x + 4, 21))
    _center(d, 60, 33, 'only $1 left', _BIG_FONT)


@_picture('Off the hook')
def _off_the_hook(d):
    _character(d, 'cat', 15, mood='relaxed', tail=False, left=(-12, 4), right=(12, 4),
               whiskers=False)
    _text(d, 33, 6, 'phew!', _BIG_FONT)
    # The chore has been struck off.
    _box(d, 76, 2, 117, 34, width=2)
    _center(d, 97, 4, 'dishes')
    _cross(d, 97, 24, 5, width=3)
    _center(d, 96, 36, 'no need!')
    _ground(d, 0, 60)


@_picture('With flying colours')
def _with_flying_colours(d):
    _character(d, 'rabbit', 15, tail=False, left=(-12, 6), right=(12, 6))
    # A perfect exam result.
    _box(d, 34, 2, 82, 47, width=2)
    _center(d, 58, 4, 'EXAM')
    _line(d, (39, 18), (77, 18))
    _center(d, 58, 19, '100%', _BIG_FONT)
    _tick(d, 53, 39)
    d.polygon([(103, 6), (107, 18), (119, 18), (110, 25), (114, 38), (103, 30), (92, 38), (96, 25),
               (87, 18), (99, 18)], fill=0)
    _ground(d, 0, 29)


@_picture('Save for a rainy day')
def _save_for_a_rainy_day(d):
    # A coin drops into a money jar that is kept for later.
    _circle(d, 25, 7, 7)
    for row, pixels in enumerate(('..#..', '.####', '#.#..', '#.#..', '.###.', '..#.#', '..#.#',
                                  '####.', '..#..')):
        d.point([(23 + column, 3 + row) for column, pixel in enumerate(pixels) if pixel == '#'], fill=0)
    _box(d, 12, 17, 38, 20, filled=True)
    _box(d, 9, 21, 41, 48, width=2)
    _center(d, 25, 26, '$$$', _BIG_FONT)
    _arrow(d, (48, 31), (64, 31), width=3)
    d.rounded_rectangle([72, 12, 116, 47], radius=6, outline=0, fill=255, width=2)
    _center(d, 94, 16, 'for')
    _center(d, 94, 29, 'later')


@_picture('See eye to eye')
def _see_eye_to_eye(d):
    _character(d, 'rabbit', 15, tail=False, left=(-11, 18), right=(37, 16))
    _character(d, 'fox', 104, tail=False, left=(-37, 16), right=(11, 18))
    # A firm handshake, and both say yes.
    _line(d, (20, 30), (52, 34), width=3)
    _line(d, (99, 30), (68, 35), width=3)
    d.ellipse([49, 29, 63, 39], outline=0, fill=255, width=2)
    d.ellipse([57, 31, 71, 41], outline=0, fill=255, width=2)
    _speech(d, 33, 2, 57, 18, (29, 17), 'Yes!')
    _speech(d, 62, 2, 85, 18, (89, 17), 'Yes!')
    _ground(d)


@_picture('Take it easy')
def _take_it_easy(d):
    # Resting in a hammock in the sun.
    _line(d, (5, 8), (5, 49), width=3)
    _line(d, (84, 8), (84, 49), width=3)
    d.arc([5, -16, 84, 41], 0, 180, fill=0, width=3)
    d.chord([36, 22, 70, 45], 180, 360, fill=255, outline=0, width=2)
    _head(d, 'cat', 28, 26, mood='relaxed')
    _circle(d, 104, 11, 6, filled=True)
    for dx, dy in ((-11, 0), (11, 0), (0, -10), (0, 10), (-8, 8), (8, 8), (-8, -8), (8, -8)):
        _line(d, (104 + dx * 0.8, 11 + dy * 0.8), (104 + dx, 11 + dy), width=2)
    _center(d, 103, 32, 'relax')
    _ground(d)


@_picture('Time flies')
def _time_flies(d):
    _clock(d, 24, 25, 16, (9, 5))
    # The hands race round.
    d.arc([2, 3, 46, 47], 290, 60, fill=0, width=2)
    d.polygon([(40, 44), (31, 47), (36, 38)], fill=0)
    # Calendar pages flying away.
    for left, top, day in ((65, 2, '1'), (92, 11, '2')):
        _box(d, left, top, left + 17, top + 20, width=2)
        _box(d, left, top, left + 17, top + 5, filled=True)
        _center(d, left + 9, top + 6, day)
    for start, end, y in ((49, 61, 6), (54, 61, 11), (51, 61, 17), (77, 88, 25), (82, 88, 30)):
        _line(d, (start, y), (end, y))
    _center(d, 87, 33, 'so fast!', _BIG_FONT)


@_picture('Cry over spilt milk')
def _cry_over_spilt_milk(d):
    # A close-up of a crying bear, so that the tears are easy to see.
    for x in (6, 34):
        _circle(d, x, 11, 6, filled=True)
    _circle(d, 20, 28, 19, width=2)
    for x in (13, 27):
        d.arc([x - 4, 17, x + 4, 25], 200, 340, fill=0, width=2)
        _drop(d, x, 29)
        _drop(d, x, 37)
    d.polygon([(18, 29), (22, 29), (20, 32)], fill=0)
    d.arc([15, 38, 25, 46], 200, 340, fill=0, width=2)
    # A broken vase: its base and its neck.
    d.polygon([(46, 48), (41, 38), (43, 30), (47, 36), (51, 28), (55, 37), (59, 32), (61, 39),
               (56, 48)], outline=0, fill=255, width=2)
    d.polygon([(66, 42), (74, 40), (74, 37), (80, 38), (78, 48), (72, 47), (72, 45), (67, 47)],
              outline=0, fill=255, width=2)
    _text(d, 74, 2, "can't", _BIG_FONT)
    _text(d, 74, 18, 'undo it', _BIG_FONT)
    _ground(d)


@_picture('Think outside the box')
def _think_outside_the_box(d):
    _box(d, 2, 17, 44, 47, width=2)
    _center(d, 23, 25, 'usual')
    # A bright idea well outside of it.
    _arrow(d, (30, 12), (56, 8), width=2)
    _bulb(d, 72, 13)
    for start, end in (((72, 4), (72, 0)), ((63, 7), (60, 4)), ((81, 7), (84, 4)),
                       ((63, 16), (58, 17)), ((81, 16), (86, 17))):
        _line(d, start, end)
    _center(d, 84, 29, 'new idea!', _BIG_FONT)


@_picture('Under your nose')
def _under_your_nose(d):
    _character(d, 'dog', 17, mood='flat', tail=False, left=(-11, 17), right=(11, 6))
    _speech(d, 36, 1, 74, 17, (32, 14), 'keys?')
    # The keys are lying right beside the searcher.
    _circle(d, 39, 40, 5, width=2)
    _line(d, (44, 40), (60, 40), width=3)
    _line(d, (54, 40), (54, 46), width=2)
    _line(d, (59, 40), (59, 46), width=2)
    _arrow(d, (86, 41), (66, 41), width=3)
    _text(d, 82, 20, 'here!', _BIG_FONT)
    _ground(d)


@_picture('Pull yourself together')
def _pull_yourself_together(d):
    _character(d, 'cat', 15, mood='wow', tail=False, left=(-12, 3), right=(12, 3),
               whiskers=False)
    _drop(d, 33, 8)
    _drop(d, 34, 22)
    _arrow(d, (40, 33), (76, 33), width=3)
    _center(d, 58, 12, 'calm', _BIG_FONT)
    _character(d, 'cat', 101, mood='relaxed', tail=False, left=(-11, 17), right=(11, 17))
    _ground(d)


@_picture('Read between the lines')
def _read_between_the_lines(d):
    # What is written, and what is really meant.
    _box(d, 2, 3, 52, 33, width=2)
    _center(d, 27, 5, '"I\'m')
    _center(d, 27, 18, 'fine."')
    _center(d, 27, 36, 'words')
    _arrow(d, (56, 19), (68, 19), width=3)
    _box(d, 72, 3, 117, 33, filled=True)
    _center(d, 95, 5, 'I am', fill=255)
    _center(d, 95, 18, 'upset!', fill=255)
    _center(d, 94, 36, 'meaning')


@_picture('Get your act together')
def _get_your_act_together(d):
    # Scattered papers become a tidy pile.
    for sheet in (((2, 8), (16, 3), (21, 13), (7, 18)), ((23, 17), (38, 19), (36, 29), (21, 27)),
                  ((4, 22), (16, 27), (11, 36), (0, 31)), ((26, 2), (41, 5), (39, 12), (24, 9))):
        d.polygon(sheet, outline=0, fill=255, width=2)
    _center(d, 22, 36, 'messy')
    _arrow(d, (48, 20), (68, 20), width=3)
    for y in (6, 13, 20, 27):
        _box(d, 76, y, 100, y + 5, width=2)
    _tick(d, 106, 22, width=3)
    _center(d, 92, 36, 'tidy')


@_picture('Bend over backwards')
def _bend_over_backwards(d):
    _character(d, 'bear', 15, mood='brave', tail=False, left=(-10, 18), right=(19, 17))
    _drop(d, 31, 6)
    _drop(d, 36, 15)
    # A heavy load carried for someone else.
    for left, y in ((37, 24), (40, 32), (35, 40)):
        _box(d, left, y, left + 21, y + 7, width=2)
    _character(d, 'rabbit', 105, tail=False, left=(-10, 18), right=(10, 18))
    _speech(d, 45, 2, 89, 18, (93, 19), 'thanks!')
    _ground(d)


@_picture('Go with the flow')
def _go_with_the_flow(d):
    # Floating along, wherever the water goes.
    _head(d, 'rabbit', 28, 22, mood='relaxed')
    d.ellipse([12, 29, 44, 40], outline=0, fill=255, width=3)
    for y in (43, 48):
        for x in range(-4, 120, 14):
            d.arc([x, y - 3, x + 14, y + 3], 180, 360, fill=0, width=2)
    _arrow(d, (52, 33), (112, 33), width=3)
    _center(d, 83, 2, 'OK, sure!', _BIG_FONT)


@_picture('On cloud nine')
def _on_cloud_nine(d):
    _character(d, 'fox', 35, left=(-14, 3), right=(14, 3), tail=False)
    for x, y in ((8, 11), (62, 9)):
        for side in (-3, 3):
            _circle(d, x + side, y, 3, filled=True)
        d.polygon([(x - 6, y + 1), (x + 6, y + 1), (x, y + 8)], fill=0)
    for x, y in ((9, 34), (63, 33)):
        _spark(d, x, y, 4)
    _text(d, 76, 6, 'so', _BIG_FONT)
    _text(d, 76, 24, 'happy!', _BIG_FONT)
    _ground(d, 10, 66)


@_picture('A tough nut to crack')
def _a_tough_nut_to_crack(d):
    _character(d, 'bear', 15, mood='angry', tail=False, left=(-10, 18), right=(18, 8))
    _drop(d, 32, 5)
    # A hammer bounces off a locked puzzle.
    _line(d, (33, 26), (43, 19), width=2)
    d.polygon([(38, 13), (47, 11), (52, 22), (43, 25)], fill=0)
    for start, end in (((54, 13), (58, 9)), ((56, 20), (62, 19)), ((52, 8), (52, 4))):
        _line(d, start, end, width=2)
    _box(d, 52, 27, 78, 48, width=3)
    _center(d, 65, 29, '?', _BIG_FONT)
    _text(d, 84, 8, 'so', _BIG_FONT)
    _text(d, 84, 26, 'hard!', _BIG_FONT)
    _ground(d)


@_picture('Turn over a new leaf')
def _turn_over_a_new_leaf(d):
    # An old habit is crossed out and a better one takes its place.
    _box(d, 2, 2, 49, 47, width=2)
    _center(d, 26, 4, 'before:')
    _center(d, 26, 17, 'rude')
    _cross(d, 26, 38, 5, width=3)
    _arrow(d, (54, 24), (65, 24), width=3)
    _box(d, 71, 2, 117, 47, width=2)
    _center(d, 94, 4, 'now:')
    _center(d, 94, 17, 'kind')
    _tick(d, 89, 38, width=3)


@_picture("Twist someone's arm")
def _twist_someones_arm(d):
    _character(d, 'cat', 14, tail=False, left=(-11, 17), right=(11, 11))
    _speech(d, 33, 2, 86, 18, (29, 17), 'Please!!!')
    _character(d, 'dog', 105, mood='flat', tail=False, left=(-10, 18))
    _speech(d, 35, 25, 89, 41, (92, 29), 'OK, OK...')
    _ground(d)


@_picture('Hit the nail on the head')
def _hit_the_nail_on_the_head(d):
    # An arrow right in the middle of the target.
    for radius, filled in ((22, False), (15, False), (8, False), (3, True)):
        _circle(d, 26, 26, radius, filled, width=2)
    _arrow(d, (56, 4), (29, 24), width=3)
    _line(d, (51, 3), (56, 4), (57, 10), width=2)
    _text(d, 64, 8, 'exactly', _BIG_FONT)
    _text(d, 64, 26, 'right!', _BIG_FONT)
    _tick(d, 106, 34, width=3)
