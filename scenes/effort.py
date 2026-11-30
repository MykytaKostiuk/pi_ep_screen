"""Pictures for the idioms about effort: trying hard, helping, delaying and not giving up."""
from scenes.canvas import BIG_FONT, INK, PAPER, picture


@picture('Go the extra mile')
def go_the_extra_mile(s):
    s.add('dachshund', 'happy', 'wagging its tail', left=0)
    # One thing was asked for...
    s.center(66, 0, 'asked')
    _cup(s, 59, 34)
    for y in range(2, 52, 6):
        s.line((87, y), (87, y + 2))
    # ...and much more is given on top of it.
    s.center(120, 0, '+ extra!')
    _cup(s, 93, 34)
    _cake(s, 115, 31)
    s.gift(133, 35, 15)
    s.ground(50)


@picture('Bend over backwards')
def bend_over_backwards(s):
    s.add('giraffe', 'brave', 'bending down', left=0)
    s.add('hare', 'relaxed', right=150)
    # The guest's luggage, carried on the giraffe's back.
    _case(s, 3, 12, 20, 9)
    _case(s, 6, 3, 14, 6)
    s.speech(36, 0, 112, 15, (30, 15))
    s.center(74, 0, 'anything else?')
    s.drop(60, 25)
    s.drop(66, 33)
    _cup(s, 83, 34)
    s.ground(54, 149)


@picture('Lend a hand')
def lend_a_hand(s):
    s.add('cherry', 'happy', left=0)
    # A heavy box, with a helping hand taking half of its weight.
    s.box(71, 19, 98, 38, width=2)
    s.line((84, 19), (84, 26), width=3)
    _hand(s, 56, 39)
    s.add('hare', 'sad', 'both paws up', right=150)
    s.speech(58, 0, 100, 15, (49, 20), "I'll help!")
    s.drop(108, 11)
    s.ground(54, 101)


@picture('Drag your feet')
def drag_your_feet(s):
    s.add('cat', 'wink', left=0)
    waiting = s.add('hare', 'angry', right=150)
    s.speech(51, 0, 98, 15, (44, 13), 'later...')
    # The form that still has no signature, while the clock runs.
    s.box(49, 20, 78, 50)
    s.center(64, 21, 'form')
    for y in (35, 39):
        s.line((53, y), (74, y))
    s.cross(55, 45, 2, 1)
    s.line((59, 47), (74, 47))
    s.clock(94, 36, 11, (6, 3))
    s.ground(waiting.left - 2, 149)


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
    s.add('tiger', 'brave', left=0)
    s.speech(55, 0, 111, 15, (45, 12), 'OK, do it!')
    s.drop(51, 24)
    _syringe(s, 62, 34)
    s.ground()


def _cup(s, left, top):
    """A steaming cup of tea standing on the ground."""
    s.d.arc([left + 9, top + 5, left + 17, top + 13], 270, 90, fill=INK, width=2)
    s.d.rounded_rectangle([left, top + 3, left + 12, top + 18], radius=3, outline=INK, fill=PAPER, width=2)
    for x in (left + 3, left + 8):
        s.line((x + 1, top - 7), (x, top - 5), (x + 1, top - 3), (x, top - 1))


def _cake(s, left, top):
    """A small cake with a candle, standing on the ground."""
    s.box(left, top + 9, left + 13, top + 21, width=2)
    for x in range(left + 2, left + 11, 4):
        s.d.arc([x, top + 10, x + 4, top + 15], 0, 180, fill=INK)
    s.box(left + 6, top + 3, left + 7, top + 9, filled=True)
    s.drop(left + 7, top - 1)


def _case(s, left, top, width, height):
    """A suitcase with a handle on top."""
    middle = left + width // 2
    s.box(middle - 4, top - 2, middle + 4, top)
    s.box(left, top, left + width, top + height, width=2)
    for x in (left + 6, left + width - 6):
        s.line((x, top), (x, top + height))


def _hand(s, left, y):
    """An arm from the left ending in an open hand, its palm up along the row y."""
    s.box(left, y, left + 7, y + 9, filled=True)  # the cuff of a sleeve
    # Wrist, thumb sticking up, palm and the rounded finger tips.
    s.polygon([(left + 7, y + 2), (left + 9, y - 1), (left + 9, y - 8), (left + 11, y - 10),
               (left + 13, y - 8), (left + 14, y), (left + 40, y), (left + 42, y + 2),
               (left + 40, y + 4), (left + 30, y + 5), (left + 23, y + 8), (left + 7, y + 8)])
    s.line((left + 29, y + 3), (left + 40, y + 3))  # between two fingers


def _rain_cloud(s, left):
    for x, y, radius in ((6, 10, 5), (14, 7, 7), (23, 10, 5)):
        s.circle(left + x, y, radius, filled=True)
    s.box(left + 6, 10, left + 23, 15, filled=True)
    for x, y in ((8, 20), (17, 20), (26, 20), (6, 33), (15, 33), (24, 33)):
        s.line((left + x, y), (left + x - 4, y + 8), width=2)


def _syringe(s, left, y):
    """A big injection with its needle pointing left, centred on the row y."""
    s.line((left, y), (left + 15, y))
    s.box(left + 15, y - 3, left + 19, y + 3, filled=True)
    s.box(left + 19, y - 8, left + 61, y + 8, width=2)
    s.box(left + 21, y - 6, left + 41, y + 6, filled=True)
    for x in range(left + 45, left + 60, 5):
        s.line((x, y - 7), (x, y - 2))
    s.box(left + 62, y - 11, left + 64, y + 11, filled=True)
    s.box(left + 65, y - 2, left + 76, y + 2, filled=True)
    s.box(left + 77, y - 8, left + 80, y + 8, filled=True)
