"""Objects that the pictures of several themes use."""
from .canvas import INK, PAPER


def car(s, left, top):
    """A car seen from the side, 52 wide and 26 high."""
    s.polygon([(left + 10, top + 10), (left + 17, top), (left + 35, top), (left + 44, top + 10)], width=2)
    s.line((left + 26, top), (left + 26, top + 10), width=2)
    s.d.rounded_rectangle([left, top + 9, left + 52, top + 20], radius=4, outline=INK, fill=PAPER, width=2)
    for x in (left + 12, left + 40):
        s.circle(x, top + 20, 5, filled=True)
        s.circle(x, top + 20, 1)


def calendar_page(s, left, top, text=''):
    """A page of a calendar, 26 wide and 22 high, with a short text on it."""
    s.box(left, top, left + 25, top + 21, width=2)
    s.box(left, top, left + 25, top + 5, filled=True)
    if text:
        s.center(left + 13, top + 6, text)


def magnifier(s, x, y, radius, handle):
    """A magnifying glass; handle is the end of its grip, from the middle of the lens."""
    dx, dy = handle
    length = (dx * dx + dy * dy) ** 0.5
    start = (x + round(dx * radius / length), y + round(dy * radius / length))
    s.line(start, (x + dx, y + dy), width=4)
    s.circle(x, y, radius, width=2)


def briefcase(s, left, top):
    """A briefcase, 31 wide and 21 high below its handle."""
    s.d.arc([left + 9, top - 6, left + 21, top + 6], 180, 360, fill=INK, width=2)
    s.box(left, top, left + 30, top + 20, width=2)
    s.line((left, top + 7), (left + 30, top + 7), width=2)
    s.box(left + 12, top + 5, left + 18, top + 10, filled=True)


def star(s, x, y, fill=INK):
    """A five-pointed star, 11 wide, centred on (x, y)."""
    s.d.polygon([(x, y - 5), (x + 1, y - 1), (x + 5, y - 1), (x + 2, y + 1), (x + 3, y + 5), (x, y + 2),
                 (x - 3, y + 5), (x - 2, y + 1), (x - 5, y - 1), (x - 1, y - 1)], fill=fill)
