"""Pictures of the idioms about money, cost and value."""
from . import props
from .canvas import BIG_FONT, FONT, INK, PAPER, RED, picture


@picture('Cost an arm and a leg')
def cost_an_arm_and_a_leg(s):
    # A car with a huge price tag tied to it.
    _price_tag(s, 53, 1, '$99,999!!')
    s.line((60, 10), (30, 17), (24, 25))
    props.car(s, 4, 25)
    s.center(106, 31, 'so costly!', BIG_FONT)
    s.ground(0, 62)


@picture('Break even')
def break_even(s):
    _shop(s, 1)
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
    # Worrying over pay that hardly covers the bills.
    s.add('cow', 'sad', left=0)
    _row(s, 1, 'pay', '$900')
    _row(s, 14, 'bills', '-$899')
    s.line((66, 29), (147, 29), width=2)
    _row(s, 36, 'left:', '$1', BIG_FONT)


@picture('Save for a rainy day')
def save_for_a_rainy_day(s):
    # Month after month a coin goes into the jar, to be kept for later.
    for top, month in ((2, 'Jan'), (29, 'Feb')):
        props.calendar_page(s, 1, top, month)
    for start, end in (((31, 13), (56, 25)), ((31, 40), (56, 36))):
        s.arrow(start, end)
    for x in (72, 78, 84):
        s.line((x, 1), (x, 5))
    _coin(s, 78, 15)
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
    # A roof with a gap left in it, so the rain drips into a bucket.
    s.box(8, 26, 72, 52, width=2)
    s.line((2, 27), (40, 3), (49, 9), width=4)
    s.line((61, 16), (78, 27), width=4)
    # The window was fitted crooked.
    s.polygon([(15, 32), (29, 36), (26, 48), (12, 44)], width=2)
    s.line((22, 34), (19, 46))
    for y in (13, 33):
        s.drop(55, y)
    s.polygon([(47, 40), (64, 40), (61, 50), (50, 50)], width=2)
    s.center(114, 9, 'done', BIG_FONT)
    s.center(114, 27, 'cheaply!', BIG_FONT)


@picture('A drop in the ocean')
def a_drop_in_the_ocean(s):
    # A huge goal, of which one coin fills only a sliver.
    s.center(75, 0, 'need $1,000,000', BIG_FONT)
    s.box(2, 18, 147, 31, width=2)
    s.box(3, 19, 7, 30, filled=True, colour=RED)
    s.arrow((22, 45), (7, 35))
    s.text(27, 34, 'only $1', BIG_FONT)
    _coin(s, 122, 43)


@picture('Piece of cake')
def piece_of_cake(s):
    # A test with every answer right.
    s.box(2, 1, 48, 51, width=2)
    s.center(25, 3, 'TEST')
    s.line((7, 16), (43, 16))
    for y in (24, 34, 44):
        s.line((8, y), (28, y), width=2)
        s.tick(33, y - 1)
    s.circle(69, 22, 15, width=2)
    s.center(69, 14, 'A+', BIG_FONT)
    s.center(120, 10, 'so easy!', BIG_FONT)
    s.center(120, 31, '2 minutes')


def _price_tag(s, left, top, price):
    """A tag pointing left, with a hole for its string."""
    right = left + s.text_width(price, BIG_FONT) + 17
    s.polygon([(left, top + 9), (left + 9, top), (right, top), (right, top + 19), (left + 9, top + 19)],
              width=2)
    s.circle(left + 8, top + 9, 2)
    s.text(left + 13, top, price, BIG_FONT)


def _shop(s, left):
    """A shop front with a striped awning, 43 wide."""
    s.center(left + 22, 0, 'shop')
    s.box(left + 3, 23, left + 40, 52, width=2)
    s.box(left, 14, left + 43, 23, width=2)
    for x in range(left + 5, left + 40, 11):
        s.box(x, 14, x + 5, 23, filled=True)
    s.box(left + 8, 32, left + 20, 52, width=2)
    s.box(left + 25, 32, left + 35, 42, width=2)


def _row(s, y, label, amount, font=FONT):
    """A line of a household account: the label on the left, the amount ending at the right."""
    s.text(68, y, label, font)
    s.text(146 - s.text_width(amount, font), y, amount, font)


def _coin(s, x, y):
    s.circle(x, y, 8, width=2)
    s.center(x + 1, y - 7, '$')
