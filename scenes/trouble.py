"""Pictures of the idioms about trouble: risk, blame, regret and relief."""
from .canvas import BIG_FONT, INK, PAPER, picture


def _warning_sign(s, x, top, bottom, half_width):
    """A warning triangle with an exclamation mark."""
    s.polygon([(x, top), (x + half_width, bottom), (x - half_width, bottom)], width=3)
    s.box(x - 1, top + 9, x + 1, bottom - 9, filled=True)
    s.box(x - 1, bottom - 6, x + 1, bottom - 4, filled=True)


def _problem(s, left, top):
    """A block marked '!', one problem of a pile."""
    s.box(left, top, left + 24, top + 11)
    s.box(left + 12, top + 2, left + 13, top + 6, filled=True)
    s.box(left + 12, top + 8, left + 13, top + 9, filled=True)


@picture('On thin ice')
def on_thin_ice(s):
    deer = s.add('deer', 'surprised', left=4)
    # The surface cracks all the way from under the deer.
    s.line((0, 48), (9, 50), (deer.left + 13, 47), width=2)
    s.line((deer.right - 13, 47), (37, 50), (46, 44), (53, 50), (64, 45), (73, 50), (83, 46), (94, 49), width=2)
    s.line((46, 44), (43, 39), (46, 35))
    s.line((64, 45), (67, 39), (75, 36))
    s.line((83, 46), (87, 41))
    s.center(66, 8, 'risky!', BIG_FONT)
    _warning_sign(s, 123, 5, 48, 25)


@picture('In hot water')
def in_hot_water(s):
    hippo = s.add('hippo', 'sad', left=0)
    s.add('tiger', 'angry', right=s.width)
    s.drop(5, 12)
    s.drop(11, 21)
    s.speech(63, 3, 95, 21, (101, 20))
    s.center(79, 3, '#@!', BIG_FONT)
    s.center((hippo.right + 103) // 2, 27, 'big')
    s.center((hippo.right + 103) // 2, 40, 'trouble')


@picture('The last straw')
def the_last_straw(s):
    cow = s.add('cow', 'angry', left=0)
    # A pile of problems, and the one more that topples it.
    left = cow.right + 7
    _problem(s, left, 41)
    _problem(s, left + 3, 29)
    _problem(s, left + 7, 17)
    s.polygon([(left + 13, 0), (left + 37, 4), (left + 37, 15), (left + 13, 11)])
    s.box(left + 24, 4, left + 25, 8, filled=True)
    s.box(left + 24, 10, left + 25, 11, filled=True)
    s.line((left + 8, 1), (left + 3, 3))
    s.line((left + 7, 8), (left + 2, 10))
    s.center(125, 18, 'one too')
    s.center(125, 31, 'many!', BIG_FONT)


@picture('Add fuel to the fire')
def add_fuel_to_the_fire(s):
    tiger = s.add('tiger', 'wink', 'pointing', mirrored=True, left=0)
    small = tiger.right + 9
    s.flame(small, 38, 15, 17)
    s.center(small, 40, 'bad')
    # A fuel can, tipped so that its spout pours into the big fire.
    s.polygon([(70, 1), (87, 9), (80, 22), (63, 14)], filled=True)
    s.d.line((68, 12, 81, 18), fill=PAPER)
    s.line((64, 11), (60, 7), (63, 2), (69, 3), width=2)
    s.line((85, 11), (95, 8), (101, 12), width=3)
    for x, y in ((105, 18), (109, 24)):
        s.drop(x, y)
    s.arrow((small + 10, 34), (92, 34))
    s.flame(128, 38, 38, 34)
    s.center(128, 40, 'worse!')


@picture('Face the music')
def face_the_music(s):
    s.add('dachshund', 'sad', left=0)
    s.add('tiger', 'angry', right=s.width)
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
    s.add('otter', 'relaxed', left=0)
    s.speech(62, 1, 98, 19, (57, 18))
    s.center(80, 3, 'phew!')
    s.center(79, 27, 'I\'m')
    s.center(79, 40, 'free!')
    # Both the trouble and the duty are struck off.
    s.box(101, 1, 148, 50, width=2)
    for y, word in ((9, 'trouble'), (29, 'duty')):
        box = s.center(125, y, word)
        middle = (box.top + box.bottom) // 2 + 1
        s.line((box.left - 3, middle), (box.right + 2, middle))


@picture('Cry over spilt milk')
def cry_over_spilt_milk(s):
    cat = s.add('cat', 'sad', left=0)
    # Tears.
    for x, y in ((3, 43), (43, 41)):
        s.drop(x, y)
    s.thought(53, 0, 111, 18, (42, 15), 'if only...')
    # A broken vase: its base, its neck and a splinter.
    s.polygon([(59, 51), (54, 39), (56, 30), (61, 37), (65, 28), (69, 38), (74, 33), (75, 42), (70, 51)], width=2)
    s.polygon([(78, 39), (87, 43), (95, 40), (95, 51), (86, 49), (79, 51), (83, 47), (79, 44)], width=2)
    s.d.ellipse((93, 39, 98, 51), outline=INK, fill=PAPER, width=2)
    s.polygon([(76, 51), (77, 48), (79, 51)], filled=True)
    s.center(125, 24, 'can\'t', BIG_FONT)
    s.center(125, 38, 'undo it', BIG_FONT)
    s.ground(cat.right + 4, 99)
