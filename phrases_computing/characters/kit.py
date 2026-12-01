"""Drawing tools shared by the characters.

Shapes are drawn large and reduced to 1 bit, for smooth bold curves. Faces and
other fine details are then placed pixel by pixel with stamp(). Characters with
red in them use ColorArt, whose pictures are 'L' images holding only INK, RED and
PAPER.
"""
import math

from PIL import Image, ImageChops, ImageDraw

HEIGHT = 53
SS = 8  # shapes are drawn this many times larger
INK, RED, PAPER = 0, 128, 255


class Art:
    """Parts are collected first, so that touching parts share one outline."""

    def __init__(self, width):
        self.width = width
        self.img = Image.new('L', (width * SS, HEIGHT * SS), PAPER)
        self.d = ImageDraw.Draw(self.img)

    def oval(self, x, y, rx, ry, angle=0, fill=INK):
        c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
        points = [(x + rx * math.cos(t) * c - ry * math.sin(t) * s,
                   y + rx * math.cos(t) * s + ry * math.sin(t) * c)
                  for t in (math.tau * i / 90 for i in range(90))]
        self.d.polygon([(px * SS, py * SS) for px, py in points], fill=fill)

    def blob(self, *ovals, line=2):
        """The union of the ovals (x, y, rx, ry[, angle]) with one outline round it."""
        for x, y, rx, ry, *angle in ovals:
            self.oval(x, y, rx, ry, *angle)
        for x, y, rx, ry, *angle in ovals:
            self.oval(x, y, rx - line, ry - line, *angle, fill=PAPER)

    def stroke(self, *points, width=2, fill=INK):
        pts = [(x * SS, y * SS) for x, y in points]
        self.d.line(pts, fill=fill, width=round(width * SS), joint='curve')
        r = width * SS / 2
        for x, y in (pts[0], pts[-1]):
            self.d.ellipse([x - r, y - r, x + r, y + r], fill=fill)

    def arc(self, x, y, rx, ry, start, end, width=1.6):
        self.stroke(*[(x + rx * math.cos(math.radians(a)), y + ry * math.sin(math.radians(a)))
                      for a in range(start, end + 1, 10)], width=width)

    def result(self):
        small = self.img.resize((self.width, HEIGHT), Image.LANCZOS)
        return small.point(lambda v: 255 if v > 140 else 0).convert('1')


class ColorArt(Art):
    """Art in black, red and white."""

    def result(self):
        """Reduces each colour on its own; black wins an edge, then red or paper, whichever covers more."""
        black, red = (self.img.point(lambda v, c=c: 255 if v == c else 0)
                      .resize((self.width, HEIGHT), Image.LANCZOS) for c in (INK, RED))
        out = Image.new('L', (self.width, HEIGHT), PAPER)
        paper = ImageChops.invert(ImageChops.add(black, red))
        out.paste(RED, mask=ImageChops.subtract(red, paper, offset=1).point(lambda v: 255 if v else 0))
        out.paste(INK, mask=black.point(lambda v: 255 if v >= 115 else 0))
        return out


def stamp(image, left, top, rows):
    """Places a pixel pattern: '#' is black, 'o' is white, anything else is left alone."""
    d = ImageDraw.Draw(image)
    for dy, row in enumerate(rows):
        for dx, p in enumerate(row):
            if p in '#o':
                d.point((left + dx, top + dy), fill=0 if p == '#' else 255)


def mirrored(rows):
    return tuple(row[::-1] for row in rows)


def poly(a, points, fill=INK):
    a.d.polygon([(x * SS, y * SS) for x, y in points], fill=fill)
