"""Pictures of the idioms about trouble: risk, blame, regret and relief."""
from . import props
from .canvas import BIG_FONT, PAPER, RED, picture, archived


def _warning_sign(s, x, top, bottom, half_width):
    """A red warning triangle with a white exclamation mark."""
    s.polygon([(x, top), (x + half_width, bottom), (x - half_width, bottom)], filled=True, colour=RED)
    s.box(x - 1, top + 13, x + 1, bottom - 12, filled=True, colour=PAPER)
    s.box(x - 1, bottom - 8, x + 1, bottom - 5, filled=True, colour=PAPER)


def _problem(s, left, top):
    """A block marked '!', one problem of a pile."""
    s.box(left, top, left + 30, top + 11, width=2)
    s.box(left + 15, top + 3, left + 16, top + 6, filled=True)
    s.box(left + 15, top + 8, left + 16, top + 9, filled=True)


@picture('On thin ice')
def on_thin_ice(s):
    # Two deadlines missed, and the ground under them starts to crack.
    for left in (2, 29):
        props.calendar_page(s, left, 12)
        s.cross(left + 13, 25, size=4, width=2)
    s.center(28, 0, 'missed')
    s.line((0, 40), (9, 42), (18, 39), (28, 43), (40, 39), (52, 42), (64, 38), (76, 43), (88, 40),
           (93, 42), width=2)
    for crack in (((18, 40), (15, 46), (21, 52)), ((40, 40), (45, 46), (41, 52)), ((64, 39), (60, 46), (67, 51)),
                  ((76, 43), (83, 50))):
        s.line(*crack)
    s.center(76, 13, 'risky!', BIG_FONT)
    _warning_sign(s, 123, 5, 48, 25)


@picture('In hot water')
def in_hot_water(s):
    culprit = s.add('beetroot', 'sad', left=0)
    boss = s.add('giraffe', 'angry', right=s.width)
    s.drop(5, 12)
    s.drop(culprit.right - 3, 14)
    s.speech(67, 3, 101, 21, (boss.left - 2, 20))
    s.center(84, 3, '#@!', BIG_FONT)
    middle = (culprit.right + boss.left) // 2
    s.center(middle, 25, 'big')
    s.center(middle, 38, 'trouble!')


@picture('The last straw')
def the_last_straw(s):
    # A pile of problems, and the one more that is too much to take.
    angry = s.add('beetroot', 'angry', right=s.width)
    _problem(s, 2, 40)
    _problem(s, 6, 28)
    _problem(s, 11, 16)
    s.polygon([(20, 0), (50, 3), (49, 13), (19, 10)], filled=True, colour=RED)
    s.box(34, 3, 35, 6, filled=True, colour=PAPER)
    s.box(34, 8, 35, 9, filled=True, colour=PAPER)
    for start, end in (((14, 1), (7, 3)), ((13, 8), (6, 10))):
        s.line(start, end, width=2)
    s.ground(0, 48)
    s.speech(54, 16, angry.left - 5, 46, (angry.left + 1, 33))
    middle = (54 + angry.left - 5) // 2 + 1
    s.center(middle, 18, 'too')
    s.center(middle, 31, 'much!')


@archived('Add fuel to the fire')
def add_fuel_to_the_fire(s):
    s.flame(18, 38, 22, 24, colour=RED)
    s.center(18, 40, 'bad')
    # A fuel can, tipped so that its spout pours into the big fire.
    s.polygon([(57, 1), (74, 9), (67, 22), (50, 14)], filled=True)
    s.d.line((55, 12, 68, 18), fill=PAPER)
    s.line((51, 11), (47, 7), (50, 2), (56, 3), width=2)
    s.line((72, 11), (82, 8), (90, 12), width=3)
    for x, y in ((92, 17), (95, 24)):
        s.drop(x, y)
    s.arrow((36, 32), (81, 32), width=3)
    s.flame(122, 38, 46, 36, colour=RED)
    s.center(122, 40, 'worse!')


@picture('Face the music')
def face_the_music(s):
    s.add('dachshund', 'sad', left=0)
    s.add('daisy', 'angry', 'standing', right=s.width)
    s.speech(48, 0, 97, 16, (42, 20), 'I did it.')
    # The window it broke, and the ball.
    s.box(52, 22, 82, 51, width=2)
    centre = (66, 35)
    for end in ((54, 24), (68, 23), (80, 27), (80, 43), (72, 49), (56, 48), (53, 33)):
        s.line(centre, end)
    s.polygon([(62, 31), (68, 30), (72, 35), (68, 40), (61, 38)])
    s.circle(92, 47, 5, filled=True)
    s.d.arc([89, 44, 95, 50], 180, 270, fill=PAPER)


@picture('Off the hook')
def off_the_hook(s):
    # The meeting in the diary is struck out, and it is time to relax.
    free = s.add('hippo', 'relaxed', right=s.width)
    s.box(0, 2, 53, 50, width=2)
    s.box(0, 2, 53, 11, filled=True)
    box = s.center(27, 18, 'meeting')
    middle = (box.top + box.bottom) // 2
    s.line((box.left - 3, middle), (box.right + 2, middle))
    s.split_center(27, 34, 'c', 'ancelled')
    s.speech(57, 2, free.left - 4, 35, (free.left + 4, 24))
    centre = (57 + free.left - 4) // 2 + 1
    s.center(centre, 5, "I'm", BIG_FONT)
    s.center(centre, 19, 'free!', BIG_FONT)


@archived('Cry over spilt milk')
def cry_over_spilt_milk(s):
    cow = s.add('cow', 'sad', left=0)
    # Tears.
    for x, y in ((13, 13), (cow.right + 1, 33)):
        s.drop(x, y)
    s.thought(71, 0, 128, 18, (cow.right + 1, 15), 'if only...')
    _broken_vase(s)
    s.center(125, 24, 'can\'t', BIG_FONT)
    s.center(125, 38, 'undo it', BIG_FONT)
    s.ground(cow.right + 3, 98)


def _broken_vase(s):
    """A solid vase split by a wide crack, with the pieces that fell off it."""
    s.polygon([(72, 23), (88, 23), (88, 25), (84, 28), (84, 31), (89, 35), (92, 40), (90, 46), (85, 51),
               (75, 51), (70, 46), (68, 40), (71, 35), (76, 31), (76, 28), (72, 25)], filled=True)
    s.line((66, 32), (75, 39), (79, 34), (85, 43), (97, 36), width=3, fill=PAPER)
    s.polygon([(59, 51), (63, 45), (66, 51)], filled=True)
    s.polygon([(94, 51), (96, 47), (99, 49), (99, 51)], filled=True)
