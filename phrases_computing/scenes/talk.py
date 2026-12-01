"""Pictures of the idioms about talking: starting a chat, secrets, names, summaries and jokes."""
from .canvas import BIG_FONT, PAPER, picture, archived


@picture('Break the ice')
def break_the_ice(s):
    # A joke makes a newcomer laugh and relax.
    s.add('dachshund', 'wink', left=0)
    s.add('hare', 'relaxed', right=s.width)
    s.speech(44, 1, 113, 17, (40, 14))
    s.center(78, 2, 'Knock knock!')
    s.speech(48, 28, 104, 44, (110, 34), 'Ha ha! Hi!')


@picture('Spill the beans')
def spill_the_beans(s):
    s.add('chimpanzee', 'wink', left=0)
    s.add('cat', 'surprised', right=s.width)
    s.speech(61, 0, 102, 36, (53, 31))
    s.center(82, 1, 'secret:')
    s.gift(76, 20, 12)
    s.center(82, 38, 'psst!')


@picture('Speak of the devil')
def speak_of_the_devil(s):
    s.add('hare', 'surprised', left=0)
    s.speech(41, 3, 80, 19, (34, 24), 'Alex...')
    _doorway(s, 93, 149)
    s.add('tiger', pose='paw raised', center=121)
    s.speech(61, 29, 85, 45, (90, 35), 'Hi!')
    s.center(87, 5, '!', BIG_FONT)
    s.ground()


@archived('Let the cat out of the bag')
def let_the_cat_out_of_the_bag(s):
    # News of an engagement is blurted out, and only then regretted.
    s.add('chimpanzee', 'surprised', left=0)
    s.speech(68, 0, 126, 31, (61, 22))
    s.center(98, 3, "they're")
    s.center(98, 16, 'engaged!')
    _ring(s, 138, 18)
    s.center(105, 36, 'oops!', BIG_FONT)


@picture('Ring a bell')
def ring_a_bell(s):
    # A name on a badge that is known, though not from where.
    s.box(1, 6, 57, 46, width=2)
    s.box(1, 6, 57, 17, filled=True)
    for x in (9, 49):
        s.d.line([(x - 3, 11), (x + 3, 11)], fill=PAPER, width=2)
    s.center(30, 24, 'Ann Lee', BIG_FONT)
    s.center(105, 2, 'familiar...', BIG_FONT)
    s.center(82, 22, 'work?')
    s.center(127, 25, 'gym?')
    s.center(101, 39, 'school?')


@picture('In a nutshell')
def in_a_nutshell(s):
    # A long report becomes a note of a few words.
    _page(s, 0, 37)
    s.arrow((42, 33), (55, 33), width=3)
    s.center(104, 1, 'in short:', BIG_FONT)
    s.box(60, 19, 148, 51, width=2)
    s.center(104, 22, 'late and')
    s.center(104, 36, 'over budget')


@picture("Pull someone's leg")
def pull_someones_leg(s):
    # The joker's news is untrue, and the listener believed it.
    joker = s.add('chimpanzee', 'wink', left=0)
    fooled = s.add('giraffe', 'surprised', right=s.width)
    s.speech(61, 1, 111, 18, (joker.right - 1, 9), 'You won!')
    middle = (joker.right + fooled.left) // 2 + 1
    s.center(middle, 24, 'just')
    s.center(middle, 37, 'kidding!')


def _doorway(s, left, right):
    """An open door: its frame, reaching down to the floor."""
    s.box(left, 0, right, s.height - 1, width=2)


def _page(s, left, right):
    """A sheet crowded with writing."""
    s.box(left, 0, right, s.height - 1)
    for row, y in enumerate(range(4, s.height - 3, 4)):
        gap = left + 10 + row * 5 % 11  # where a word ends
        s.line((left + 4, y), (gap, y), width=2)
        s.line((gap + 3, y), (right - 4 - row % 3 * 2, y), width=2)


def _ring(s, x, y):
    """An engagement ring with its stone on top, centred on (x, y)."""
    s.circle(x, y + 4, 8, width=2)
    s.polygon([(x - 5, y - 8), (x - 2, y - 11), (x + 2, y - 11), (x + 5, y - 8), (x, y - 3)], filled=True)
    for start, end in (((x - 9, y - 12), (x - 7, y - 10)), ((x + 9, y - 12), (x + 7, y - 10))):
        s.line(start, end)
