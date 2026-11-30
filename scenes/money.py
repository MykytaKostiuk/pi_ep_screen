"""Pictures of the idioms about money, cost and value."""
import math

from scenes.canvas import BIG_FONT, FONT, INK, PAPER, picture


@picture('Cost an arm and a leg')
def cost_an_arm_and_a_leg(s):
    s.add('giraffe', 'surprised', left=0)
    # A car with a huge price tag tied to it.
    _price_tag(s, 61, 1, '$99,999!!')
    s.line((68, 10), (59, 22), (76, 36))
    _car(s, 77, 27)


@picture('Break even')
def break_even(s):
    s.add('cherry', 'relaxed', left=0)
    s.center(103, 0, 'profit: $0', BIG_FONT)
    # Level scales: as much money came in as went out.
    s.line((103, 20), (103, 50), width=3)
    s.box(96, 50, 110, 52, filled=True)
    s.line((76, 21), (130, 21), width=3)
    s.polygon([(103, 16), (99, 21), (107, 21)], filled=True)
    for x, label in ((76, 'in $50'), (130, 'out $50')):
        s.line((x - 12, 35), (x, 21), (x + 12, 35))
        s.box(x - 15, 35, x + 15, 37, filled=True)
        s.center(x, 39, label)


@picture('Make ends meet')
def make_ends_meet(s):
    s.add('beetroot', 'sad', left=0)
    s.drop(10, 11)
    # The pay hardly covers the bills.
    _row(s, 1, 'pay', '$900')
    _row(s, 14, 'bills', '-$899')
    s.line((66, 29), (147, 29), width=2)
    _row(s, 36, 'left:', '$1', BIG_FONT)


@picture('Save for a rainy day')
def save_for_a_rainy_day(s):
    s.add('otter', 'happy', 'waving', left=0)
    # A coin drops into a jar of savings, which is kept for the future.
    for x in (72, 78, 84):
        s.line((x, 1), (x, 5))
    _coin(s, 78, 16)
    s.box(66, 22, 90, 26, filled=True)
    s.d.rounded_rectangle([62, 26, 94, 52], radius=5, outline=INK, fill=PAPER, width=2)
    for left, coins in ((66, 3), (79, 5)):
        for index in range(coins):
            top = 46 - index * 4
            s.d.ellipse([left, top, left + 11, top + 4], outline=INK, fill=PAPER)
    s.center(123, 11, 'save for', BIG_FONT)
    s.center(123, 28, 'later', BIG_FONT)


@picture('Cut corners')
def cut_corners(s):
    s.add('chimpanzee', 'wink', left=0)
    s.speech(66, 0, 142, 16, (59, 18), 'good enough')
    # A badly made table: one leg is too short and stands on a can, so a mug slides off.
    s.polygon([(66, 30), (128, 37), (128, 40), (66, 33)], filled=True)
    s.line((72, 34), (70, 52), width=3)
    s.line((119, 39), (121, 43), width=3)
    s.box(115, 44, 127, 52)
    s.line((115, 47), (127, 47))
    _tipping_mug(s, 135, 29)
    for x, y in ((146, 39), (141, 47)):
        s.drop(x, y)


@picture('A drop in the ocean')
def a_drop_in_the_ocean(s):
    s.add('daisy', 'sad', left=0)
    # A huge goal, of which one coin fills only a sliver.
    s.center(100, 0, 'need $1,000,000')
    s.box(52, 15, 148, 27, width=2)
    s.box(52, 15, 55, 27, filled=True)
    s.arrow((62, 41), (55, 31))
    s.text(66, 33, 'only $1', BIG_FONT)


@picture('Piece of cake')
def piece_of_cake(s):
    s.add('cow', 'relaxed', left=0)
    # A very simple task, done at once.
    s.box(70, 1, 136, 21, width=2)
    s.center(98, 3, '1+1=2', BIG_FONT)
    s.tick(121, 11, width=3)
    s.center(103, 28, 'so easy!', BIG_FONT)


def _price_tag(s, left, top, price):
    """A tag pointing left, with a hole for its string."""
    right = left + s.text_width(price, BIG_FONT) + 17
    s.polygon([(left, top + 9), (left + 9, top), (right, top), (right, top + 19), (left + 9, top + 19)],
              width=2)
    s.circle(left + 8, top + 9, 2)
    s.text(left + 13, top, price, BIG_FONT)


def _car(s, left, top):
    """A car seen from the side, 52 wide and 26 high."""
    s.polygon([(left + 10, top + 10), (left + 17, top), (left + 35, top), (left + 44, top + 10)], width=2)
    s.line((left + 26, top), (left + 26, top + 10), width=2)
    s.d.rounded_rectangle([left, top + 9, left + 52, top + 20], radius=4, outline=INK, fill=PAPER, width=2)
    for x in (left + 12, left + 40):
        s.circle(x, top + 20, 5, filled=True)
        s.circle(x, top + 20, 1)


def _row(s, y, label, amount, font=FONT):
    """A line of a household account: the label on the left, the amount ending at the right."""
    s.text(68, y, label, font)
    s.text(146 - s.text_width(amount, font), y, amount, font)


def _tipping_mug(s, x, y, angle=40):
    """A mug centred on (x, y), leaning angle degrees to the right."""
    cos, sin = math.cos(math.radians(angle)), math.sin(math.radians(angle))

    def turned(*points):
        return [(round(x + dx * cos - dy * sin), round(y + dx * sin + dy * cos)) for dx, dy in points]

    s.line(*turned((-5, -4), (-10, -3), (-10, 3), (-5, 4)), width=2)
    s.polygon(turned((-5, -7), (6, -7), (6, 7), (-5, 7)), width=2)


def _coin(s, x, y):
    s.circle(x, y, 8, width=2)
    s.center(x + 1, y - 7, '$')
