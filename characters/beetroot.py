"""A dark red beetroot peeking out of black soil; its leaves droop or lift with the mood."""
from PIL import Image, ImageFilter

from .fruit import KEEN, LOW, face, leaf, letters, shine
from .kit import HEIGHT, INK, PAPER, RED, ColorArt, poly, stamp

WIDTH = 58
X = 29  # the middle of the beetroot
# The bulb from its middle top, clockwise, ending in the pointed bottom.
BULB = ((0, 0), (7, .5), (13, 3.5), (16.5, 9), (16.5, 15), (13, 20.5), (7, 24), (2.5, 26.5), (.5, 30),
        (-2, 26.5), (-7, 24), (-13, 20.5), (-16.5, 15), (-16.5, 9), (-13, 3.5), (-7, .5))
# Where the leaves end, from the middle of the bulb's top: (across, down).
LEAVES = {
    'calm': ((-18, -15), (1, -19), (18, -14)),
    'low': ((-22, 3), (-9, -13), (22, 4)),
    'keen': ((-20, -18), (0, -20), (20, -18)),
}
# The row of the bulb's top: it sinks when low and rises when keen.
TOPS = {'happy': 23, 'sad': 27, 'flat': 24, 'surprised': 21, 'wink': 23, 'relaxed': 24,
        'asleep': 28, 'angry': 22, 'brave': 21}
SOIL = ((0, 46.5), (7, 44), (15, 45.5), (20, 43.5), (29, 45), (38, 43.5), (45, 45.5), (51, 44), (58, 46.5))
PEBBLES = ((6, 49), (15, 50.5), (24, 48.5), (34, 50.5), (43, 48.5), (52, 50))
CRUMBS = ((3, 37), (7, 32), (52, 36), (48, 31), (2, 29), (54, 27))
Z_SPOTS = ((45, 15), (51, 6))


def leaves(a, top, mood):
    """Black leaves with red veins on red stalks."""
    stance = 'low' if mood in LOW else 'keen' if mood in KEEN else 'calm'
    for across, down in LEAVES[stance]:
        end = (X + across, max(top + down, 2.5))
        bend = (X + across * .3, top + min(down, -6) * .55)
        a.stroke((X + across * .1, top + 2), bend, width=3.4)
        a.stroke((X + across * .1, top + 2), bend, width=1.6, fill=RED)
        leaf(a, bend, end, 4.6, rib=RED)


def bulb(a, top, shiny):
    outline = [(X + dx, top + dy) for dx, dy in BULB]
    poly(a, outline, RED)
    a.stroke(*outline, outline[0], outline[1], width=1.8)
    if shiny:
        shine(a, X, top + 12.5, 12.8, 9.8, 18, 54)


def ground(a):
    poly(a, SOIL + ((WIDTH, HEIGHT), (0, HEIGHT)))
    for x, y in PEBBLES:
        a.oval(x, y, 1.2, .9, fill=PAPER)


def darken(image, top):
    """Mixes the bulb's colour: one red pixel to every two black ones."""
    shape = ColorArt(WIDTH)
    poly(shape, [(X + dx, top + dy) for dx, dy in BULB])
    inside = shape.result()
    for y in range(HEIGHT):
        for x in range(WIDTH):
            if inside.getpixel((x, y)) == INK and image.getpixel((x, y)) == RED and (x + y) % 3:
                image.putpixel((x, y), INK)


def ringed_face(image, y, mood):
    """The face, its white features ringed with black so that they stay clear on the mixed colour."""
    alone = Image.new('L', image.size, RED)
    face(alone, X, y, mood, apart=7)
    ring = alone.point(lambda v: 255 if v == PAPER else 0).filter(ImageFilter.MaxFilter(3))
    image.paste(INK, mask=ring)
    face(image, X, y, mood, apart=7)


def draw(mood, top=None, soil=True, crumbs=False):
    """top is the row of the bulb's top (each mood has its own); without soil the whole
    root shows; crumbs of soil fly about."""
    top = TOPS[mood] if top is None else top
    a = ColorArt(WIDTH)
    leaves(a, top, mood)
    if not soil:
        a.stroke((X, top + 29), (X + 3, min(top + 31, 52)), (X + 12, min(top + 30, 51.5)), width=1.8)
    bulb(a, top, shiny=not soil or top < 26)  # the soil would leave only a stray dot of a low shine
    if soil:
        ground(a)
    image = a.result()
    darken(image, top)
    ringed_face(image, top + 9, mood)
    if soil:  # the soil covers whatever of the face has sunk into it
        cover = ColorArt(WIDTH)
        ground(cover)
        buried = cover.result()
        image.paste(buried, mask=buried.point(lambda v: 255 if v != PAPER else 0))
    if crumbs:
        for x, y in CRUMBS:
            stamp(image, x, y, ('##', '##'))
    return image


def add_letters(image, mood, flipped):
    if mood == 'asleep':
        letters(image, Z_SPOTS, flipped)


# name: (mood, arguments for draw)
POSES = {
    'peeking out': ('happy', {}),
    'hiding': ('flat', {'top': 32}),
    'popping up': ('surprised', {'top': 18, 'crumbs': True}),
    'pulled out': ('happy', {'top': 21, 'soil': False}),
}
