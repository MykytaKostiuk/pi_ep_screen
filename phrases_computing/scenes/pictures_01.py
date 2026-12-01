"""Pictures of the phrases ranked 1 to 20 in phrases.yml: one for each example, as @picture('phrase', number)."""
from . import props  # noqa: F401
from .canvas import BIG_FONT, FONT, INK, PAPER, RED, picture  # noqa: F401


def _stairs(s, left, steps, step_width=16, step_height=8, bottom=52):
    """A staircase going up to the right: its steps are filled blocks."""
    for i in range(steps):
        s.box(left + i * step_width, bottom - (i + 1) * step_height + 1, s.width - 1, bottom, filled=True)


def _battery(s, left, top, level, colour=INK):
    """A battery 30 wide and 16 high with 0 to 4 bars in it."""
    s.box(left, top, left + 29, top + 15, width=2)
    s.box(left + 30, top + 5, left + 32, top + 10, filled=True)
    for i in range(level):
        s.box(left + 4 + i * 6, top + 4, left + 8 + i * 6, top + 11, filled=True, colour=colour)


def _pine(s, x, bottom, size):
    """A fir tree with its trunk on (x, bottom)."""
    s.box(x - 1, bottom - 4, x, bottom, filled=True)
    for i in range(3):
        top = bottom - 4 - size + i * (size // 3)
        half = size // 3 + 3 + i * 2
        s.polygon([(x, top), (x - half, top + size // 2), (x + half, top + size // 2)], filled=True)


@picture('Take it easy', 2)
def take_it_easy_2(s):
    # A sore knee: the stairs are taken one slow step at a time.
    _stairs(s, 66, 5)
    cow = s.add('cow', 'sad', 'standing', left=0)
    s.center(cow.right + 22, 4, 'slowly...', BIG_FONT)


@picture('Take it easy', 3)
def take_it_easy_3(s):
    # A weekend with nothing to do.
    props.calendar_page(s, 8, 6, 'Sun')
    s.center(21, 30, 'nothing', FONT)
    s.center(21, 41, 'to do', FONT)
    s.add('koala', 'asleep', 'dozing on the tree', right=s.width)


@picture('Keep an eye on', 2)
def keep_an_eye_on_2(s):
    # The soup is on the stove: someone must watch it while the door is answered.
    s.box(2, 3, 25, 52, width=2)
    s.circle(20, 30, 1, filled=True)
    s.center(14, 12, 'ding', FONT)
    cat = s.add('cat', 'happy', left=32)
    s.arrow((cat.right + 2, 30), (95, 36), width=1)
    s.box(97, 22, 133, 42, width=2)
    s.line((97, 27), (133, 27), width=2)
    s.line((93, 26), (97, 26), width=2)
    s.line((133, 26), (137, 26), width=2)
    for x in (105, 115, 125):
        s.line((x, 9), (x + 2, 14), (x, 19))
    s.flame(115, 51, 20, 8, colour=RED)
    s.ground(90, 140)


@picture('Keep an eye on', 3)
def keep_an_eye_on_3(s):
    # A thermometer, watched all the time.
    hare = s.add('hare', 'happy', 'pointing', left=0)
    s.box(105, 4, 113, 38, width=2)
    s.circle(109, 42, 6, filled=True, colour=RED)
    s.line((109, 14), (109, 40), width=3, fill=RED)
    for y in (10, 18, 26):
        s.line((115, y), (119, y))
    s.arrow((hare.right + 2, 24), (101, 24), width=1)
    s.text(122, 22, '38.5', FONT)
    s.text(122, 36, 'high', FONT)


@picture('Sooner or later', 1)
def sooner_or_later_1(s):
    # A secret in a sealed envelope that will be found out one day.
    s.box(8, 22, 44, 46, width=2)
    s.line((8, 22), (26, 36), (44, 22), width=2)
    s.center(26, 4, 'secret', BIG_FONT)
    for x in range(52, 106, 8):
        s.line((x, 34), (x + 4, 34), width=2)
    s.arrow((100, 34), (108, 34))
    s.center(78, 12, 'one day', FONT)
    s.bulb(128, 28)
    s.center(128, 2, 'found!', FONT)


@picture('Sooner or later', 2)
def sooner_or_later_2(s):
    # Avoiding a talk that cannot be avoided for ever.
    deer = s.add('deer', 'sad', 'upright', left=0)
    cat = s.add('cat', 'flat', right=s.width)
    s.thought(deer.right + 8, 2, 100, 24, (deer.right - 6, 18), 'talk?')
    props.calendar_page(s, 70, 28, '!')
    s.arrow((deer.right + 6, 46), (66, 46), width=1)


@picture('Sooner or later', 3)
def sooner_or_later_3(s):
    # Every battery runs flat in the end.
    for left, level in ((4, 4), (59, 2), (114, 0)):
        _battery(s, left, 28, level)
    s.arrow((40, 36), (54, 36))
    s.arrow((95, 36), (109, 36))
    s.line((115, 31), (115, 40), width=3, fill=RED)
    s.center(76, 6, 'in the end', BIG_FONT)
    s.ground()


@picture('Hang in there', 2)
def hang_in_there_2(s):
    # Four days of the exams are over; the last one is nearly here.
    koala = s.add('koala', 'happy', 'hugging', left=0)
    for i, day in enumerate('MTWTF'):
        x = koala.right + 4 + i * 17
        s.box(x, 20, x + 14, 36, width=2 if day == 'F' and i == 4 else 1,
              colour=RED if i == 4 else INK)
        if i < 4:
            s.cross(x + 7, 28, 4, 2)
        else:
            s.center(x + 8, 22, day, FONT)
    s.center(koala.right + 56, 40, 'nearly!', FONT)


@picture('Hang in there', 3)
def hang_in_there_3(s):
    # Help is on its way to the one in the water, so it holds on.
    hippo = s.add('hippo', 'sad', 'almost under water', left=0)
    s.ground(0, 56, 51)
    s.circle(75, 38, 8, width=3, colour=RED)
    s.circle(75, 38, 3)
    s.line((83, 36), (112, 30), width=1)
    cat = s.add('cat', 'brave', 'paw raised', right=s.width)
    s.speech(56, 2, 104, 17, (cat.left + 8, 12), 'hang on!')


@picture('Once upon a time', 1)
def once_upon_a_time_1(s):
    # A sailing ship in the old port.
    s.polygon([(30, 38), (112, 38), (100, 49), (42, 49)], filled=True)
    s.line((70, 8), (70, 38), width=2)
    s.polygon([(73, 10), (73, 34), (104, 34)], width=2)
    s.polygon([(67, 14), (67, 34), (42, 34)], width=2)
    s.line((70, 8), (82, 5), (70, 3), width=1)
    s.center(128, 4, 'long', BIG_FONT)
    s.center(128, 19, 'ago', BIG_FONT)
    s.ground()


@picture('Once upon a time', 2)
def once_upon_a_time_2(s):
    # A little forest animal in a story.
    for x, size in ((98, 30), (120, 40), (142, 30)):
        _pine(s, x, 51, size)
    s.add('dachshund', 'happy', 'sitting', left=34)
    s.center(16, 16, 'story', BIG_FONT)
    s.center(16, 30, 'time', BIG_FONT)
    s.ground(0, 76)


@picture('Once upon a time', 3)
def once_upon_a_time_3(s):
    # As a child, a dream of flying.
    tiger = s.add('tiger', 'happy', 'sitting', left=0)
    s.thought(tiger.right + 12, 2, 146, 36, (tiger.right - 8, 22))
    s.line((84, 19), (122, 19), width=3)
    s.polygon([(100, 19), (88, 6), (95, 6), (112, 19)], filled=True)
    s.polygon([(100, 19), (88, 32), (95, 32), (112, 19)], filled=True)
    s.polygon([(84, 19), (82, 10), (88, 19)], filled=True)
    s.center(98, 40, 'a pilot', FONT)


def _house(s, left, top, width=44):
    """A house with a door, from top to the ground (52)."""
    s.polygon([(left - 3, top + 14), (left + width // 2, top), (left + width + 3, top + 14)], width=2)
    s.box(left, top + 14, left + width, 51, width=2)
    s.box(left + width // 2 - 4, 36, left + width // 2 + 4, 51, filled=True)


def _suitcase(s, left, top):
    """A suitcase 26 wide and 18 high below its handle."""
    s.d.arc([left + 8, top - 6, left + 18, top + 4], 180, 360, fill=INK, width=2)
    s.box(left, top, left + 25, top + 17, width=2)
    s.line((left + 12, top), (left + 12, top + 17))


def _spider(s, x, y):
    """A spider hanging on a thread from the top of the picture."""
    s.line((x, 0), (x, y - 3))
    s.circle(x, y, 3, filled=True)
    for dy in (-2, 0, 2, 4):
        s.line((x - 2, y + dy // 2), (x - 8, y + dy - 2))
        s.line((x + 2, y + dy // 2), (x + 8, y + dy - 2))


def _curtain(s, left, right):
    """A stage curtain: folds from the top, wider at the bottom."""
    for x in range(left, right, 4):
        s.line((x, 0), (x + (1 if left == 0 else -1), 52))


@picture('Sit tight', 1)
def sit_tight_1(s):
    # Waiting for the doctor, whose door has a red cross.
    s.add('cat', 'relaxed', left=0)
    s.clock(66, 14, 8, (3, -3))
    s.box(100, 4, 140, 52, width=2)
    s.line((120, 12), (120, 28), width=3, fill=RED)
    s.line((112, 20), (128, 20), width=3, fill=RED)
    s.circle(134, 36, 1, filled=True)
    s.center(120, 38, 'soon', FONT)


@picture('Sit tight', 2)
def sit_tight_2(s):
    # Waiting for the price to climb before selling.
    tiger = s.add('tiger', 'relaxed', 'sitting', left=0)
    s.line((70, 6), (70, 50), (146, 50), width=2)
    s.line((74, 44), (88, 38), (98, 40), (112, 28), (124, 30), (142, 10), width=2, fill=RED)
    s.text(76, 2, 'price', FONT)


@picture('Sit tight', 3)
def sit_tight_3(s):
    # Waiting while the computer is being repaired.
    s.add('dachshund', 'relaxed', 'sitting', left=0)
    s.box(46, 6, 100, 34, width=2)
    s.center(73, 12, 'fixing...', FONT)
    s.line((73, 34), (73, 42), width=2)
    s.line((59, 43), (87, 43), width=3)
    s.add('paperclip', 'happy', 'pointing', right=s.width - 2)


@picture('For the time being', 1)
def for_the_time_being_1(s):
    # A desk lent for now, with a note that says so.
    s.box(30, 28, 140, 31, filled=True)
    s.line((36, 31), (36, 52), width=2)
    s.line((134, 31), (134, 52), width=2)
    s.box(50, 7, 86, 26, width=2)
    s.line((44, 28), (92, 28), width=3)
    s.box(104, 5, 140, 27, width=2, colour=RED)
    s.center(122, 6, 'for', FONT)
    s.center(122, 15, 'now', FONT)


@picture('For the time being', 2)
def for_the_time_being_2(s):
    # Staying at a friend's house for now, bags packed.
    _suitcase(s, 4, 34)
    s.center(22, 12, 'for now', FONT)
    cherry = s.add('cherry', 'happy', 'hanging together', left=40)
    _house(s, 100, 4)
    s.arrow((cherry.right + 2, 40), (96, 40), width=1)
    s.ground(0, 149)


@picture('For the time being', 3)
def for_the_time_being_3(s):
    # The old rules stay, but only until something changes.
    cow = s.add('cow', 'relaxed', 'standing', left=0)
    s.box(66, 4, 112, 40, width=2)
    s.center(89, 5, 'rules', FONT)
    for y in (20, 29, 38):
        s.tick(72, y - 2, 1)
        s.line((77, y), (104, y))
    s.line((89, 40), (89, 52), width=2)
    s.clock(131, 17, 10, (5, -5))
    s.center(131, 32, 'for now', FONT)


@picture('Pull yourself together', 2)
def pull_yourself_together_2(s):
    # Stage fright overcome: out of the curtain and into the light.
    _curtain(s, 0, 22)
    _curtain(s, 128, 150)
    s.polygon([(70, 0), (112, 0), (122, 51), (46, 51)], width=1)
    s.add('chimpanzee', 'brave', 'walking', left=44)
    s.ground(22, 128)


@picture('Pull yourself together', 3)
def pull_yourself_together_3(s):
    # A spider is nothing to be scared of.
    hare = s.add('hare', 'surprised', 'sitting', left=0)
    deer = s.add('deer', 'brave', 'upright', right=s.width)
    _spider(s, 76, 22)
    s.speech(56, 32, 104, 46, (deer.left + 4, 40), 'come on!')


@picture('Long time no see', 1)
def long_time_no_see_1(s):
    # Two old friends wave at each other.
    chimp = s.add('chimpanzee', 'happy', 'waving', left=0)
    eagle = s.add('eagle', 'happy', 'waving a wing', mirrored=True, right=s.width)
    s.center(75, 6, 'Hi!', BIG_FONT)


@picture('Long time no see', 2)
def long_time_no_see_2(s):
    # Years since they met, and a hug.
    for i in range(3):
        props.calendar_page(s, 8 + i * 14, 32 - i * 6, '')
    s.center(34, 0, 'ages!', BIG_FONT)
    s.add('cherry', 'happy', 'cheek to cheek', right=s.width - 10)


@picture('Long time no see', 3)
def long_time_no_see_3(s):
    # Measured on the wall: the same height as years ago.
    s.add('giraffe', 'happy', 'upright', left=20)
    s.line((86, 3), (86, 51), width=2)
    for y in range(8, 51, 8):
        s.line((86, y), (91, y))
    s.line((86, 14), (118, 14), width=3, fill=RED)
    s.text(122, 2, 'then', FONT)
    s.text(122, 16, 'now', FONT)


@picture('Out of the blue', 2)
def out_of_the_blue_2(s):
    # A quiet Tuesday; then a letter drops out of a clear sky.
    props.calendar_page(s, 6, 26, 'Tue')
    hare = s.add('hare', 'surprised', 'sitting', left=44)
    for x in (112, 126, 140):
        s.line((x, 4), (x, 12))
    s.box(108, 14, 146, 38, width=2)
    s.line((108, 14), (127, 28), (146, 14), width=2)
    s.line((86, 8), (86, 18), width=3, fill=RED)
    s.circle(86, 24, 2, filled=True, colour=RED)


@picture('Out of the blue', 3)
def out_of_the_blue_3(s):
    # A sister announces a move, and the other is stunned.
    tiger = s.add('tiger', 'happy', 'paw raised', left=0)
    cow = s.add('cow', 'surprised', 'standing', mirrored=True, right=s.width)
    s.speech(tiger.right + 4, 4, tiger.right + 40, 22, (tiger.right - 4, 18), 'Spain!')
