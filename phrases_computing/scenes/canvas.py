"""The canvas the pictures are drawn on: characters, text and common shapes.

A scene is a function that draws on a Scene, registered for a phrase and the number
(1 to 3) of one of its examples; each example has its own picture:

    @picture('Piece of cake', 2)
    def piece_of_cake(s):
        cat = s.add('cat', 'relaxed', left=0)
        s.center((cat.right + s.width) // 2, 20, 'easy!', BIG_FONT)

All coordinates are in picture pixels. The picture is 150 x 53, black on white.
Besides the red characters, red (RED) marks one detail that carries the meaning.
"""
from collections import namedtuple
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

import characters
from characters.kit import INK, PAPER, RED

WIDTH = 150
HEIGHT = 53

_FONTS_DIR = Path(__file__).parent.with_name('resources') / 'fonts'
FONT = ImageFont.truetype(str(_FONTS_DIR / 'Ubuntu-Regular.ttf'), 11)
BIG_FONT = ImageFont.truetype(str(_FONTS_DIR / 'Ubuntu-Regular.ttf'), 14)

SCENES = {}  # (phrase, example number) -> function drawing on a Scene

Box = namedtuple('Box', 'left top right bottom')  # right and bottom are one past the last pixel


ARCHIVED = {}


def archived(phrase):
    """Keep the picture of a phrase that is no longer in phrases.yml, without drawing it.

    To use it again, put the phrase back in phrases.yml and change this to picture(phrase).
    """
    def keep(scene):
        ARCHIVED[phrase] = scene
        return scene
    return keep


def picture(phrase, number=1, replace=False):
    """Register the decorated function as the picture of an example (1 to 3) of a phrase."""
    def register(scene):
        key = (phrase, number)
        if key in SCENES and not replace:
            raise ValueError(f'Two pictures for: {phrase} (example {number})')
        SCENES[key] = scene
        return scene
    return register


class Scene:
    """A picture being drawn. image is an 'L' image holding only INK, RED and PAPER.

    d is its ImageDraw for shapes the methods below do not cover.
    """

    width, height = WIDTH, HEIGHT

    def __init__(self):
        self.image = Image.new('L', (WIDTH, HEIGHT), PAPER)
        self.d = ImageDraw.Draw(self.image)
        self.d.fontmode = '1'  # the screen has no grays
        # What was placed where, for problems(): characters with their covered pixels, and texts.
        self._characters = []
        self._texts = []

    # Characters.

    def add(self, name, mood=None, pose=None, mirrored=False, left=None, right=None, center=None, dy=0):
        """Place a character over what is drawn so far, and return the Box of its ink.

        Give the column where its ink starts (left), ends (right) or is centred
        (center). Characters are as high as the picture; dy moves one down (or up).
        The white inside its outline covers what is behind it, the white around it
        does not.
        """
        if sum(value is not None for value in (left, right, center)) != 1:
            raise ValueError('Give exactly one of left, right and center')
        art = characters.draw(name, mood, pose, mirrored).convert('L')
        first, top, last, bottom = art.point(lambda v: 255 if v != PAPER else 0).getbbox()
        art = art.crop((first, 0, last, HEIGHT))
        width = art.width
        if left is None:
            left = right - width if right is not None else round(center - width / 2)
        covered = _silhouette(art)
        self.image.paste(art, (left, dy), covered)
        whole = Image.new('L', (WIDTH, HEIGHT), 0)
        whole.paste(covered, (left, dy))
        box = Box(left, top + dy, left + width, bottom + dy)
        self._characters.append((name, box, whole))
        return box

    def sign(self, left, top, right, bottom):
        """A board in front of the characters placed so far, for a text to go on."""
        self.box(left, top, right, bottom, width=2)
        for _, _, covered in self._characters:
            covered.paste(0, (left, top, right + 1, bottom + 1))

    # Text and bubbles.

    def text(self, x, y, text, font=FONT, fill=INK):
        """Text with its top left corner at (x, y); returns the Box of its ink."""
        box = Box(*self.d.textbbox((x, y), text, font=font))
        self.d.text((x, y), text, font=font, fill=fill)
        self._texts.append((text, box))
        return box

    def center(self, x, y, text, font=FONT, fill=INK):
        """Text centred horizontally on x."""
        return self.text(round(x - self.d.textlength(text, font=font) / 2), y, text, font, fill)

    def split_center(self, x, y, first, rest, font=FONT):
        """A word centred on x, in two parts 1 px apart.

        At 11 px the font runs some letters together, such as "r" and "a".
        """
        gap = self.text_width(first, font) + 1
        left = round(x - (gap + self.text_width(rest, font)) / 2)
        self.text(left, y, first, font)
        self.text(left + gap, y, rest, font)

    def text_width(self, text, font=FONT):
        return round(self.d.textlength(text, font=font))

    def bubble(self, left, top, right, bottom, tail, text=''):
        """Rounded bubble with the tail on its underside, ending at the point tail."""
        self.d.rounded_rectangle([left, top, right, bottom], radius=5, outline=INK, fill=PAPER)
        x = min(max(tail[0], left + 5), right - 9)
        self.d.polygon([(x, bottom), tail, (x + 5, bottom)], outline=INK, fill=PAPER)
        self.d.line([(x + 1, bottom), (x + 4, bottom)], fill=PAPER)
        if text:
            self.center((left + right) / 2 + 1, (top + bottom) // 2 - 7, text)

    def speech(self, left, top, right, bottom, tail, text=''):
        """Rounded bubble with the tail on its left or right side, ending at tail."""
        self.d.rounded_rectangle([left, top, right, bottom], radius=5, outline=INK, fill=PAPER)
        edge = left if tail[0] < left else right
        base = min(max(tail[1], top + 5), bottom - 9)
        self.d.polygon([(edge, base), tail, (edge, base + 4)], outline=INK, fill=PAPER)
        self.d.line([(edge, base + 1), (edge, base + 3)], fill=PAPER)
        if text:
            self.center((left + right) / 2 + 1, (top + bottom) // 2 - 7, text)

    def thought(self, left, top, right, bottom, tail, text=''):
        """Thought bubble: small circles lead from it to the point tail."""
        self.d.rounded_rectangle([left, top, right, bottom], radius=9, outline=INK, fill=PAPER)
        x = min(max(tail[0], left + 4), right - 4)
        y = bottom if tail[1] > bottom else top if tail[1] < top else (top + bottom) // 2
        if top <= tail[1] <= bottom:
            x = left if tail[0] < left else right
        for share, radius in ((.35, 2), (.8, 1)):
            self.circle(round(x + (tail[0] - x) * share), round(y + (tail[1] - y) * share), radius)
        if text:
            self.center((left + right) / 2 + 1, (top + bottom) // 2 - 7, text)

    # Shapes.

    def line(self, *points, width=1, fill=INK):
        self.d.line(points, fill=fill, width=width)

    def box(self, left, top, right, bottom, filled=False, width=1, colour=INK):
        self.d.rectangle([left, top, right, bottom], outline=colour, fill=colour if filled else PAPER,
                         width=width)

    def circle(self, x, y, radius, filled=False, width=1, colour=INK):
        self.d.ellipse([x - radius, y - radius, x + radius, y + radius], outline=colour,
                       fill=colour if filled else PAPER, width=width)

    def polygon(self, points, filled=False, width=1, colour=INK):
        self.d.polygon(points, outline=colour, fill=colour if filled else PAPER, width=width)

    def ground(self, left=0, right=WIDTH - 1, y=HEIGHT - 1):
        self.line((left, y), (right, y))

    def arrow(self, start, end, width=2):
        self.line(start, end, width=width)
        dx, dy = end[0] - start[0], end[1] - start[1]
        length = max((dx * dx + dy * dy) ** 0.5, 1)
        ux, uy = dx / length, dy / length
        self.d.polygon([(end[0] + ux, end[1] + uy),
                        (end[0] - 5 * ux - 4 * uy, end[1] - 5 * uy + 4 * ux),
                        (end[0] - 5 * ux + 4 * uy, end[1] - 5 * uy - 4 * ux)], fill=INK)

    def tick(self, x, y, width=2):
        self.line((x, y), (x + 3, y + 4), (x + 10, y - 5), width=width)

    def cross(self, x, y, size=4, width=2):
        self.line((x - size, y - size), (x + size, y + size), width=width)
        self.line((x - size, y + size), (x + size, y - size), width=width)

    def spark(self, x, y, size=3):
        self.line((x - size, y), (x + size, y))
        self.line((x, y - size), (x, y + size))

    def drop(self, x, y):
        self.d.polygon([(x, y - 4), (x - 2, y + 1), (x + 2, y + 1)], fill=INK)
        self.circle(x, y + 1, 2, filled=True)

    def clock(self, x, y, radius, hand):
        """A clock face; hand is the end of the short hand, from the centre."""
        self.circle(x, y, radius)
        self.line((x, y), (x, y - radius + 3))
        self.line((x, y), (x + hand[0], y + hand[1]))

    def moon(self, x, y, radius=6):
        self.d.ellipse([x - radius, y - radius, x + radius, y + radius], fill=INK)
        self.d.ellipse([x - radius + 4, y - radius - 2, x + radius + 4, y + radius - 2], fill=PAPER)

    def flame(self, x, y, width, height, colour=INK):
        """Fire standing on the point (x, y), with a white inner flame."""
        outer = ((-.35, 0), (-.5, -.2), (-.48, -.45), (-.36, -.68), (-.3, -.46), (-.18, -.4),
                 (-.17, -.64), (-.03, -.82), (.1, -1), (.1, -.76), (.22, -.6), (.24, -.42), (.36, -.52),
                 (.42, -.74), (.5, -.46), (.5, -.2), (.35, 0))
        inner = ((-.15, 0), (-.22, -.18), (-.12, -.32), (.03, -.54), (.07, -.34), (.2, -.2), (.15, 0))
        for shape, fill in ((outer, colour), (inner, PAPER)):
            self.d.polygon([(x + dx * width, y + dy * height) for dx, dy in shape], fill=fill)

    def bulb(self, x, y):
        self.circle(x, y, 5)
        self.box(x - 2, y + 5, x + 2, y + 8, filled=True)

    def gift(self, left, top, size=12):
        self.box(left, top, left + size, top + size)
        self.line((left + size // 2, top), (left + size // 2, top + size), width=2)
        self.line((left, top + size // 2), (left + size, top + size // 2), width=2)
        self.d.arc([left + 1, top - 5, left + size // 2, top + 4], 150, 360, fill=INK)
        self.d.arc([left + size // 2, top - 5, left + size - 1, top + 4], 180, 30, fill=INK)

    # Checks.

    def problems(self):
        """Likely drawing mistakes: parts outside the picture, and texts over characters or texts."""
        found = []
        colours = {value for _, value in self.image.getcolors(256)}
        if not colours <= {INK, RED, PAPER}:
            found.append(f'colours other than black, red and white: {sorted(colours - {INK, RED, PAPER})}')
        for name, box, _ in self._characters:
            if box.left < 0 or box.top < 0 or box.right > WIDTH or box.bottom > HEIGHT:
                found.append(f'{name} reaches outside the picture: {tuple(box)}')
        for index, (text, box) in enumerate(self._texts):
            if box.left < 0 or box.top < 0 or box.right > WIDTH or box.bottom > HEIGHT:
                found.append(f'text "{text}" reaches outside the picture: {tuple(box)}')
            for name, _, covered in self._characters:
                inside = covered.crop((max(box.left, 0), max(box.top, 0), min(box.right, WIDTH),
                                       min(box.bottom, HEIGHT)))
                if inside.getbbox():
                    found.append(f'text "{text}" and {name} overlap')
            for other, second in self._texts[index + 1:]:
                if (box.left < second.right and second.left < box.right
                        and box.top < second.bottom and second.top < box.bottom):
                    found.append(f'texts "{text}" and "{other}" overlap')
        return found


def draw_scene(phrase, number=1):
    """The finished Scene of an example of a phrase, or None if it has no picture."""
    function = SCENES.get((phrase, number))
    if function is None:
        return None
    scene = Scene()
    function(scene)
    return scene


def _silhouette(art):
    """A mask of everything but the white that surrounds a character."""
    padded = Image.new('L', (art.width + 2, art.height + 2), PAPER)
    padded.paste(art, (1, 1))
    outside = 64  # a value no character uses
    ImageDraw.floodfill(padded, (0, 0), outside)
    return padded.crop((1, 1, art.width + 1, art.height + 1)).point(lambda v: 0 if v == outside else 255)
