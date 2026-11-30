"""Pictures for the idioms about effort: trying hard, helping, delaying and not giving up."""
from .canvas import BIG_FONT, INK, PAPER, picture


@picture('Go the extra mile')
def go_the_extra_mile(s):
    # One thing was asked for...
    s.center(26, 0, 'asked', BIG_FONT)
    _cup(s, 19, 34)
    for y in range(2, 52, 6):
        s.line((56, y), (56, y + 2))
    # ...and much more is given on top of it.
    s.center(103, 0, '+ extra!', BIG_FONT)
    _cup(s, 68, 34)
    _cake(s, 97, 31)
    s.gift(129, 37, 15)
    s.ground()


@picture('Bend over backwards')
def bend_over_backwards(s):
    # Eager to help: one favour after another done, and still offering more.
    otter = s.add('otter', 'happy', 'waving', left=0)
    s.speech(62, 2, 103, 35, (otter.right - 3, 15))
    s.center(83, 6, 'need')
    s.center(83, 20, 'more?')
    for y, favour in ((0, 'taxi'), (17, 'tea'), (34, 'map')):
        s.text(107, y, favour, BIG_FONT)
        s.tick(139, y + 9, width=2)


@picture('Lend a hand')
def lend_a_hand(s):
    # Two carry a heavy box between them, their paws holding its sides.
    s.box(48, 35, 102, 50, width=2)
    s.box(71, 35, 79, 40, filled=True)
    helper = s.add('cat', 'happy', 'carrying', mirrored=True, left=0)
    helped = s.add('tiger', 'happy', 'carrying', right=s.width)
    s.speech(48, 0, 96, 14, (helper.right - 12, 15), "I'll help!")
    s.speech(54, 17, 99, 31, (helped.left + 8, 31), 'thanks!')


@picture('Drag your feet')
def drag_your_feet(s):
    koala = s.add('koala', 'relaxed', 'dozing on the tree', mirrored=True, left=0)
    waiting = s.add('dachshund', 'angry', right=s.width)
    s.speech(65, 0, 108, 15, (koala.right + 3, 15), 'later...')
    # The form that still has no signature, while the clock runs.
    s.box(60, 20, 87, 50)
    s.center(74, 21, 'form')
    for y in (35, 39):
        s.line((64, y), (83, y))
    s.cross(66, 45, 2, 1)
    s.line((70, 47), (83, 47))
    s.clock(96, 34, 6, (3, 2))
    s.ground(koala.right + 2, waiting.left - 2)


@picture('Hang in there')
def hang_in_there(s):
    koala = s.add('koala', 'brave', mirrored=True, left=0)
    friend = s.add('hare', 'happy', 'both paws up', right=150)
    middle = (koala.right + friend.left) // 2
    s.speech(middle - 19, 1, middle + 23, 31, (friend.left + 5, 20))
    s.center(middle + 2, 3, "don't")
    s.center(middle + 2, 16, 'give up!')
    # Gusts of wind that try to blow the koala off its tree.
    for left, y in ((63, 37), (70, 43), (61, 49)):
        s.line((left, y), (left + 22, y))
        s.d.arc([left + 18, y - 4, left + 26, y], 270, 90, fill=INK)


@picture('Keep your chin up')
def keep_your_chin_up(s):
    _rain_cloud(s, 1)
    daisy = s.add('daisy', 'happy', left=33)
    s.center((daisy.right + s.width) // 2 + 1, 6, 'still', BIG_FONT)
    s.center((daisy.right + s.width) // 2 + 1, 24, 'smiling!', BIG_FONT)
    s.ground(0, daisy.left)


@picture('Bite the bullet')
def bite_the_bullet(s):
    deer = s.add('deer', 'brave', left=0)
    s.speech(52, 0, 112, 15, (deer.right + 2, 17), 'OK, do it!')
    s.drop(deer.right + 8, 31)
    # The dreaded visit is booked.
    s.box(60, 21, 147, 50, width=2)
    _tooth(s, 66, 26)
    s.center(116, 23, 'dentist')
    s.center(110, 36, '9:00')
    s.tick(130, 43)


def _cup(s, left, top):
    """A steaming cup of tea standing on the ground."""
    s.d.arc([left + 9, top + 5, left + 17, top + 13], 270, 90, fill=INK, width=2)
    s.d.rounded_rectangle([left, top + 3, left + 12, top + 18], radius=3, outline=INK, fill=PAPER, width=2)
    for x in (left + 3, left + 8):
        s.line((x + 1, top - 7), (x, top - 5), (x + 1, top - 3), (x, top - 1))


def _cake(s, left, top):
    """A small cake with a candle, standing on the ground."""
    s.box(left, top + 11, left + 19, top + 21, width=2)
    for x in range(left + 2, left + 15, 5):
        s.d.arc([x, top + 11, x + 5, top + 16], 0, 180, fill=INK)
    s.box(left + 9, top + 5, left + 10, top + 11, filled=True)
    s.drop(left + 10, top)


def _tooth(s, left, top):
    """A back tooth with two roots, 22 wide and 20 high."""
    outline = ((0, 4), (3, 0), (8, 0), (11, 3), (14, 0), (19, 0), (22, 4), (21, 10), (18, 13),
               (17, 20), (14, 20), (11, 13), (8, 20), (5, 20), (4, 13), (1, 10))
    s.polygon([(left + x, top + y) for x, y in outline], width=2)


def _rain_cloud(s, left):
    for x, y, radius in ((6, 10, 5), (14, 7, 7), (23, 10, 5)):
        s.circle(left + x, y, radius, filled=True)
    s.box(left + 6, 10, left + 23, 15, filled=True)
    for x, y in ((8, 20), (17, 20), (26, 20), (6, 33), (15, 33), (24, 33)):
        s.line((left + x, y), (left + x - 4, y + 8), width=2)
