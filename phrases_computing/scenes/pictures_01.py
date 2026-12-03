"""Pictures of the phrases ranked 1 to 20 in phrases.yml: one for each example, as @picture('phrase', number)."""
import math

from . import props
from .canvas import BIG_FONT, FONT, INK, PAPER, RED, picture
from .shapes import (_battery, _curtain, _eye, _heart, _house, _pine, _pot, _spider, _stairs, _suitcase, _sun)


@picture('Take it easy', 2)
def take_it_easy_2(s):
    # A sore knee: the stairs are taken one slow step at a time.
    _stairs(s, 66, 5)
    cow = s.add('cow', 'sad', 'standing', left=0)
    s.center(cow.right + 22, 4, 'slowly...', BIG_FONT)


@picture('Take it easy', 3)
def take_it_easy_3(s):
    # A weekend with nothing to do.
    props.calendar_page(s, 14, 6, 'Sun')
    s.center(27, 32, 'free', BIG_FONT)
    s.add('koala', 'asleep', 'dozing on the tree', right=s.width)


@picture('Keep an eye on', 2)
def keep_an_eye_on_2(s):
    # The soup is on the stove: someone watches it while the door is answered.
    s.center(12, 0, 'ding', FONT)
    s.box(2, 15, 22, 52, width=2)
    s.circle(17, 34, 2, filled=True)
    s.add('otter', 'happy', 'showing the shell', left=28)
    _eye(s, 108, 9)
    _pot(s, 94, 26, 34, 20, steam=False)
    s.flame(111, 51, 22, 7, colour=RED)
    s.ground(84, 140)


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
    # Help is coming: a helicopter lowers a rope, and the one waiting holds on.
    s.add('otter', 'brave', 'waving', left=0)
    s.d.ellipse([84, 8, 116, 26], outline=INK, fill=PAPER, width=2)
    s.box(100, 11, 110, 18, filled=True)
    s.line((76, 5), (124, 5), width=2)
    s.line((100, 5), (100, 8), width=2)
    s.line((116, 15), (136, 10), width=3)
    s.line((136, 4), (136, 16), width=2)
    s.line((86, 30), (114, 30), width=2)
    s.line((92, 26), (92, 30), width=2)
    s.line((108, 26), (108, 30), width=2)
    s.line((100, 30), (100, 40), width=3, fill=RED)
    s.circle(100, 44, 4, width=3, colour=RED)
    s.text(116, 34, 'help!', FONT)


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
    s.add('cherry', 'happy', 'hanging together', left=34)
    s.center(16, 16, 'story', BIG_FONT)
    s.center(16, 30, 'time', BIG_FONT)
    s.ground(0, 76)


@picture('Once upon a time', 3)
def once_upon_a_time_3(s):
    # As a child, a dream of flying.
    tiger = s.add('daisy', 'happy', 'standing', left=0)
    s.thought(tiger.right + 12, 2, 146, 36, (tiger.right - 8, 22))
    s.line((84, 19), (122, 19), width=3)
    s.polygon([(100, 19), (88, 6), (95, 6), (112, 19)], filled=True)
    s.polygon([(100, 19), (88, 32), (95, 32), (112, 19)], filled=True)
    s.polygon([(84, 19), (82, 10), (88, 19)], filled=True)
    s.center(98, 40, 'a pilot', FONT)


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
    # Two who have not met for ages wave across the gap.
    s.add('chimpanzee', 'happy', 'waving', left=0)
    s.add('otter', 'happy', 'waving', mirrored=True, right=s.width)
    s.center(75, 0, 'ages', FONT)
    props.calendar_page(s, 62, 15, '')
    s.center(75, 38, 'hello!', FONT)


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
    hare = s.add('cherry', 'surprised', 'hanging together', left=44)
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


@picture('Get out of hand', 1)
def get_out_of_hand_1(s):
    # A wild party in the house, and the police light outside.
    s.add('chimpanzee', 'happy', 'raised fist', left=18)
    for x, y in ((8, 8), (84, 12), (92, 28)):
        s.spark(x, y, 3)
    s.box(112, 36, 142, 51, filled=True)
    s.circle(127, 31, 9, filled=True, colour=RED)
    for dx in (-15, 15):
        s.line((127 + dx, 31), (127 + dx * 4 // 3, 31), width=2)
    s.line((127, 15), (127, 18), width=2)
    s.center(98, 2, 'police', FONT)


@picture('Get out of hand', 2)
def get_out_of_hand_2(s):
    # Spending that grows and grows.
    s.add('beetroot', 'surprised', 'peeking out', left=0)
    s.line((54, 6), (54, 51), (148, 51), width=2)
    for i, height in enumerate((8, 14, 22, 32, 44)):
        left = 62 + i * 17
        s.box(left, 51 - height, left + 11, 50, filled=True, colour=RED if i == 4 else INK)
    s.text(60, 2, 'spending', FONT)


@picture('Get out of hand', 3)
def get_out_of_hand_3(s):
    # An argument: sparks fly between two angry faces.
    cat = s.add('cat', 'angry', 'paw raised', left=0)
    tiger = s.add('tiger', 'angry', 'paw raised', mirrored=True, right=s.width)
    s.line((cat.right + 6, 30), (cat.right + 14, 14), (cat.right + 22, 30), (tiger.left - 6, 12), width=2, fill=RED)
    s.center(75, 36, '!?', BIG_FONT)


@picture('Look on the bright side', 1)
def look_on_the_bright_side_1(s):
    # No rain: the sun peeks out behind the cloud, and the raindrop is crossed out.
    s.circle(30, 14, 11, filled=True, colour=RED)
    s.d.ellipse([10, 16, 52, 34], outline=INK, fill=PAPER, width=2)
    s.d.ellipse([28, 10, 58, 32], outline=INK, fill=PAPER, width=2)
    s.d.ellipse([12, 18, 54, 32], fill=PAPER)
    s.line((12, 28), (56, 28), width=2)
    s.circle(74, 30, 15, width=2)
    s.line((64, 40), (84, 20), width=3)
    s.circle(74, 31, 8, filled=True, colour=PAPER)
    s.d.polygon([(74, 23), (69, 31), (79, 31)], fill=INK)
    s.circle(74, 33, 5, filled=True)
    s.add('otter', 'happy', 'waving', right=s.width)


@picture('Look on the bright side', 2)
def look_on_the_bright_side_2(s):
    # The flight is late, but there is time for a book.
    s.box(4, 4, 62, 30, width=2)
    s.text(9, 6, 'flight', FONT)
    s.text(9, 18, 'LATE', FONT)
    s.line((40, 24), (56, 24), width=2, fill=RED)
    cat = s.add('cat', 'relaxed', right=s.width)
    s.polygon([(66, 40), (88, 44), (88, 52), (66, 48)], width=2)
    s.polygon([(88, 44), (110, 40), (110, 48), (88, 52)], width=2)
    s.center(88, 28, 'book', FONT)


@picture('Look on the bright side', 3)
def look_on_the_bright_side_3(s):
    # Something went wrong, but there is still good health.
    s.add('daisy', 'happy', 'standing', left=8)
    _heart(s, 96, 8, 12)
    s.tick(126, 20, 3)
    s.center(96, 34, 'health', BIG_FONT)


@picture('Around the clock', 1)
def around_the_clock_1(s):
    # Care by day and by night, with a red cross.
    s.add('daisy', 'happy', 'standing', left=0)
    _sun(s, 62, 9, 4)
    s.clock(92, 29, 17, (5, -5))
    s.moon(124, 9, 6)
    s.line((138, 28), (138, 46), width=4, fill=RED)
    s.line((129, 37), (147, 37), width=4, fill=RED)


@picture('Around the clock', 2)
def around_the_clock_2(s):
    # A shop whose sign always says open.
    s.box(40, 8, 110, 36, width=2)
    s.center(75, 11, 'OPEN', BIG_FONT)
    s.center(75, 24, '24 h', FONT)
    s.line((75, 36), (75, 52), width=2)
    _sun(s, 14, 12, 4)
    s.moon(134, 12, 6)


@picture('Around the clock', 3)
def around_the_clock_3(s):
    # Firefighters keep going until the fire is out.
    s.add('tiger', 'brave', 'carrying', left=0)
    s.flame(92, 51, 24, 30, colour=RED)
    s.line((58, 32), (84, 36), width=3)
    s.clock(131, 14, 8, (2, -4))
    s.text(120, 26, '24 h', FONT)


@picture('Get the hang of it', 2)
def get_the_hang_of_it_2(s):
    # The board wobbles at first, then rolls smoothly.
    s.line((2, 24), (6, 18), (10, 30), (14, 18), (18, 30), (22, 24), width=1)
    s.d.rounded_rectangle([4, 42, 50, 46], radius=2, fill=INK)
    for x in (14, 40):
        s.circle(x, 49, 2, filled=True)
    s.arrow((54, 44), (70, 44))
    s.line((74, 26), (98, 26), width=2, fill=RED)
    s.add('hare', 'happy', 'both paws up', right=s.width)


@picture('Get the hang of it', 3)
def get_the_hang_of_it_3(s):
    # New software: at first confusing, after a week easy.
    clip = s.add('paperclip', 'happy', 'pointing', left=0)
    s.box(56, 6, 104, 34, width=2)
    s.box(60, 10, 78, 14, filled=True)
    s.tick(92, 24, 3)
    s.line((72, 40), (88, 40), width=3)
    props.calendar_page(s, 116, 12, 'week')


@picture('Out of your league', 1)
def out_of_your_league_1(s):
    # Out of reach: a star high on a tall pedestal.
    s.add('hare', 'sad', 'sitting', left=4)
    s.box(96, 22, 114, 51, width=2)
    s.box(92, 16, 118, 22, filled=True)
    s.d.polygon([(105, 0), (108, 7), (115, 7), (110, 12), (112, 19), (105, 14), (98, 19), (100, 12),
                 (95, 7), (102, 7)], fill=RED)
    s.ground(60, 140)


@picture('Out of your league', 2)
def out_of_your_league_2(s):
    # A mountain far too high.
    s.polygon([(46, 51), (100, 4), (150, 51)], filled=True)
    s.polygon([(88, 15), (100, 4), (112, 15), (104, 12), (100, 17), (94, 12)], filled=True, colour=PAPER)
    s.line((100, 4), (100, -1))
    s.add('deer', 'sad', 'leaning right', left=2)


@picture('Out of your league', 3)
def out_of_your_league_3(s):
    # One small beginner between tall experts.
    s.add('giraffe', 'brave', 'upright', left=0)
    s.add('cherry', 'sad', 'hanging together', center=75)
    s.add('deer', 'brave', 'upright', right=s.width)
    s.center(75, 0, '?', FONT)


@picture('Call the shots', 2)
def call_the_shots_2(s):
    # In the family one decides, the others listen.
    s.add('hare', 'flat', 'sitting', left=0)
    s.add('cherry', 'flat', 'hanging together', left=44)
    tiger = s.add('tiger', 'brave', 'pointing', mirrored=True, right=s.width)


@picture('Call the shots', 3)
def call_the_shots_3(s):
    # The manager at the top decides; ask her.
    s.box(18, 4, 74, 18, width=2, colour=RED)
    s.center(46, 5, 'manager', FONT)
    s.line((46, 18), (46, 26))
    s.line((24, 26), (68, 26))
    for x, label in ((24, 'you'), (68, 'me')):
        s.line((x, 26), (x, 32))
        s.box(x - 12, 32, x + 12, 46, width=1)
        s.center(x, 34, label, FONT)
    s.add('paperclip', 'happy', 'pointing', right=s.width)


@picture('Cut to the chase', 1)
def cut_to_the_chase_1(s):
    # A winding path is skipped: a straight arrow goes to the money.
    s.add('hare', 'brave', 'pointing', left=0)
    s.line((56, 18), (66, 6), (78, 18), (90, 6), (102, 18), (112, 8), width=2)
    s.arrow((56, 44), (112, 44), width=3)
    s.circle(130, 30, 12, width=2, colour=RED)
    s.center(130, 22, '$', BIG_FONT)


@picture('Cut to the chase', 2)
def cut_to_the_chase_2(s):
    # A direct question about the price.
    s.add('giraffe', 'brave', 'upright', left=0)
    s.box(80, 12, 124, 36, width=2)
    s.circle(86, 18, 2)
    s.center(106, 15, '? $', BIG_FONT)
    s.arrow((50, 24), (74, 24), width=3)


@picture('Cut to the chase', 3)
def cut_to_the_chase_3(s):
    # Said straight: it is time to leave.
    s.add('eagle', 'brave', 'pointing', left=0)
    s.box(92, 4, 130, 52, width=2)
    s.polygon([(130, 4), (146, 10), (146, 46), (130, 52)], width=2)
    s.arrow((66, 28), (90, 28), width=3)
    s.center(111, 22, 'out', BIG_FONT)


@picture('Time of your life', 1)
def time_of_your_life_1(s):
    # Sun, sea and palm trees in Spain.
    _sun(s, 26, 14, 8, colour=RED)
    s.line((62, 51), (65, 30), (68, 16), width=3)
    for dx, dy in ((-14, 4), (-10, -3), (12, 2), (9, -5)):
        s.line((68, 16), (68 + dx, 16 + dy), width=2)
    s.add('koala', 'happy', 'waving', right=s.width)
    s.ground()


@picture('Time of your life', 2)
def time_of_your_life_2(s):
    # A ferris wheel at the fair.
    s.circle(44, 26, 22, width=2)
    for angle in range(0, 360, 60):
        dx = round(22 * math.cos(math.radians(angle)))
        dy = round(22 * math.sin(math.radians(angle)))
        s.line((44, 26), (44 + dx, 26 + dy))
        s.circle(44 + dx, 26 + dy, 3, filled=True)
    s.line((44, 26), (34, 51), width=2)
    s.line((44, 26), (54, 51), width=2)
    s.add('chimpanzee', 'happy', 'raised fist', right=s.width)


@picture('Time of your life', 3)
def time_of_your_life_3(s):
    # A party with balloons.
    for x, y, fill in ((12, 8, INK), (30, 4, RED), (122, 6, RED), (138, 14, INK)):
        s.d.ellipse([x - 6, y, x + 6, y + 16], fill=fill)
        s.line((x, y + 16), (x + 2, y + 34))
    s.add('cherry', 'happy', 'swinging', center=75)
    for x, y in ((50, 6), (98, 8), (52, 40), (100, 38)):
        s.spark(x, y, 2)


@picture('Call it a day', 2)
def call_it_a_day_2(s):
    # The sun is setting, so work ends.
    s.d.pieslice([92, 28, 140, 76], 180, 360, fill=RED)
    for dx, dy in ((-30, -4), (-22, -14), (0, -20), (22, -14), (30, -4)):
        pass
    s.moon(30, 10, 6)
    s.add('cow', 'relaxed', 'standing', left=34)
    s.ground()


@picture('Call it a day', 3)
def call_it_a_day_3(s):
    # Ten hours of work, then a yawn.
    s.add('hippo', 'sad', 'yawning', left=0)
    s.clock(88, 24, 14, (0, -9))
    s.text(110, 6, '10 h', BIG_FONT)
    s.text(110, 24, 'done', BIG_FONT)


@picture('Love at first sight', 1)
def love_at_first_sight_1(s):
    # Two animals look at each other, and a heart appears.
    s.add('cat', 'happy', 'sitting', left=4)
    s.add('cherry', 'happy', 'hanging together', mirrored=True, right=s.width - 4)
    _heart(s, 75, 14, 12)


@picture('Love at first sight', 2)
def love_at_first_sight_2(s):
    # He sees her, and his heart jumps.
    eagle = s.add('eagle', 'wink', 'perched', left=0)
    s.add('daisy', 'happy', 'standing', right=s.width - 6)
    _heart(s, 78, 6, 9)
    s.line((eagle.right + 4, 30), (96, 30), width=1)


@picture('Love at first sight', 3)
def love_at_first_sight_3(s):
    # No belief in it: a heart crossed out.
    s.add('cow', 'flat', 'standing', left=0)
    _heart(s, 100, 8, 14)
    s.line((78, 6), (122, 46), width=3, fill=RED)
