"""Pictures of the idioms about talking: starting a chat, secrets, names, summaries and jokes."""
from .canvas import BIG_FONT, picture


@picture('Break the ice')
def break_the_ice(s):
    # Two strangers tell each other their names.
    s.add('otter', pose='waving', left=0)
    s.add('hare', 'happy', right=s.width)
    s.speech(57, 1, 111, 17, (53, 11), "Hi, I'm Bo")
    s.speech(62, 27, 106, 43, (113, 33), "I'm Liz")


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
    s.speech(41, 3, 79, 19, (34, 24), 'Tom...')
    _doorway(s, 93, 149)
    s.add('tiger', pose='paw raised', center=121)
    s.speech(61, 29, 85, 45, (90, 35), 'Hi!')
    s.center(87, 5, '!', BIG_FONT)
    s.ground()


@picture('Let the cat out of the bag')
def let_the_cat_out_of_the_bag(s):
    s.add('hippo', 'surprised', left=0)
    s.add('paperclip', 'surprised', right=s.width)
    s.speech(54, 0, 115, 20, (48, 10))
    s.gift(58, 7, 10)
    s.text(74, 3, '= a bike')
    s.center(88, 29, 'oops!', BIG_FONT)


@picture('Ring a bell')
def ring_a_bell(s):
    s.add('paperclip', 'happy', left=0)
    s.add('giraffe', 'brave', right=s.width)
    s.speech(35, 1, 85, 17, (28, 20), 'Ann Lee')
    s.thought(37, 28, 103, 48, (116, 24), 'I know it...')


@picture('In a nutshell')
def in_a_nutshell(s):
    # A long text becomes two words.
    _page(s, 0, 37)
    s.arrow((42, 26), (53, 26), width=3)
    dog = s.add('dachshund', 'happy', right=s.width)
    s.speech(58, 10, 105, 30, (dog.left - 2, 27), 'All OK!')
    s.center(82, 37, 'in short')


@picture("Pull someone's leg")
def pull_someones_leg(s):
    s.add('beetroot', 'wink', left=0)
    s.add('deer', 'surprised', right=s.width)
    s.speech(54, 1, 108, 18, (46, 22), 'I can fly!')
    s.center(85, 27, 'joke!', BIG_FONT)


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
