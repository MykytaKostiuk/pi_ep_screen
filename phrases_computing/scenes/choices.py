"""Pictures of the idioms about choosing, deciding, persuading and believing."""
from . import props
from .canvas import BIG_FONT, INK, picture, archived


@archived('Sit on the fence')
def sit_on_the_fence(s):
    # Shrugging halfway between the two answers.
    _signpost(s, 0, 'YES')
    _signpost(s, 117, 'NO')
    cat = s.add('eagle', 'flat', 'wings spread', center=75)
    s.center((32 + cat.left) // 2 + 1, 33, '?', BIG_FONT)
    s.center((cat.right + 117) // 2, 33, '?', BIG_FONT)
    s.ground()


@picture('Up in the air')
def up_in_the_air(s):
    # A pair of two minds: one for the sea, one for the hills.
    s.add('cherry', 'flat', 'two feelings', center=75)
    _arrow_sign(s, 1, 2, 'sea?', -1)
    _arrow_sign(s, 106, 2, 'hills?', 1)
    # Waves under the one, mountains under the other.
    for y in (33, 41):
        s.line(*[(x, y + (0 if (x // 5) % 2 else 3)) for x in range(5, 41, 5)], width=2)
    s.polygon([(107, 46), (119, 28), (126, 38), (133, 31), (145, 46)], width=2)
    s.ground()


@picture('Call the shots')
def call_the_shots(s):
    tiger = s.add('tiger', 'brave', 'pointing', mirrored=True, left=0)
    hare = s.add('hare', 'happy', right=s.width)
    s.speech(55, 1, 107, 18, (tiger.right - 5, 14), 'Do this!')
    s.speech(55, 31, 108, 48, (113, 36), 'Yes, boss!')


@archived('The ball is in your court')
def the_ball_is_in_your_court(s):
    # An offer has been handed over, and the answer is now for the other side.
    s.box(1, 1, 41, 51, width=2)
    s.center(21, 4, 'my')
    s.center(21, 16, 'offer')
    for y in (34, 40, 45):
        s.line((7, y), (35, y))
    s.arrow((47, 27), (68, 27), width=3)
    s.center(110, 3, 'your turn!', BIG_FONT)
    for left, answer in ((76, 'yes'), (120, 'no')):
        s.box(left, 29, left + 11, 40, width=2)
        s.text(left + 13, 28, answer, BIG_FONT)


@picture("Twist someone's arm")
def twist_someones_arm(s):
    # Pleading until the other one gives in.
    daisy = s.add('daisy', 'wink', left=0)
    cat = s.add('cat', 'flat', right=s.width)
    s.speech(55, 1, 99, 18, (daisy.right + 1, 15), 'Please!')
    s.speech(50, 35, 102, 51, (cat.left + 2, 41), 'No... OK!')


@archived('With a grain of salt')
def with_a_grain_of_salt(s):
    # A glowing online review, read with doubt.
    s.box(1, 2, 80, 50, width=2)
    for x in range(14, 70, 13):
        props.star(s, x, 12)
    s.center(41, 19, '"Best', BIG_FONT)
    s.center(41, 33, 'ever!!"', BIG_FONT)
    s.center(116, 9, 'hmm,', BIG_FONT)
    s.center(116, 27, 'really?', BIG_FONT)


@picture('Beat around the bush')
def beat_around_the_bush(s):
    # The talk circles round the point without ever reaching it.
    s.center(19, 5, 'um...')
    s.center(19, 32, 'well...')
    s.center(130, 5, 'nice')
    s.center(130, 18, 'day,')
    s.center(130, 32, 'huh?')
    s.box(58, 18, 92, 35, width=2)
    s.center(75, 19, 'point')
    loop = [40, 3, 110, 50]
    for start in range(300, 600, 30):
        s.d.arc(loop, start, start + 18, fill=INK, width=2)
    s.d.arc(loop, 240, 262, fill=INK, width=2)
    s.arrow((73, 4), (82, 4))


def _signpost(s, left, answer):
    s.line((left + 16, 20), (left + 16, s.height - 1), width=3)
    s.box(left, 5, left + 32, 24, width=2)
    s.center(left + 17, 7, answer, BIG_FONT)


def _arrow_sign(s, left, top, plan, side):
    """A signboard 43 wide whose end points left (side -1) or right (1), on a short post."""
    right = left + 43
    if side < 0:
        board = [(left, top + 9), (left + 8, top), (right, top), (right, top + 19), (left + 8, top + 19)]
    else:
        board = [(left, top), (right - 8, top), (right, top + 9), (right - 8, top + 19), (left, top + 19)]
    s.polygon(board, width=2)
    s.center((left + right) // 2 - side * 3, top + 1, plan, BIG_FONT)
    s.box((left + right) // 2 - 1, top + 20, (left + right) // 2 + 1, top + 23, filled=True)
