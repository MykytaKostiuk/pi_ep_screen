"""Pictures of the phrases ranked 21 to 40 in phrases.yml: one for each example, as @picture('phrase', number)."""
from . import props
from .canvas import BIG_FONT, FONT, INK, PAPER, RED, picture
from .shapes import (_bus, _heart, _key, _nutshell, _plane, _scale, _scissors, _slack, _squiggle, _suitcase, _sun)


@picture('Lend a hand', 2)
def lend_a_hand_2(s):
    # Nobody can put up the tent alone.
    hare = s.add('paperclip', 'sad', 'wire raised', left=0)
    s.speech(hare.right + 4, 4, hare.right + 48, 20, (hare.right - 2, 22), 'anyone?')
    s.polygon([(76, 51), (108, 12), (140, 51)], width=2)
    s.line((108, 12), (108, 51), width=2)
    s.polygon([(100, 51), (108, 34), (116, 51)], filled=True)


@picture('Lend a hand', 3)
def lend_a_hand_3(s):
    # After the storm: a fallen branch is carried away by two.
    s.add('deer', 'happy', 'bending down', left=0)
    s.add('giraffe', 'happy', 'bending down', right=s.width)
    s.box(46, 42, 104, 50, filled=True)
    s.circle(46, 46, 5, colour=PAPER, filled=True)
    s.circle(46, 46, 5)
    for x, y in ((58, 32), (74, 28), (90, 33)):
        s.line((x, 42), (x, y + 4), width=2)
        s.circle(x, y, 4, width=2)


@picture('Speak of the devil', 2)
def speak_of_the_devil_2(s):
    # Two friends gossip about someone, who walks in just then.
    cat = s.add('paperclip', 'wink', 'standing', left=0)
    tiger = s.add('beetroot', 'wink', 'peeking out', mirrored=True, left=cat.right + 2)
    s.thought(tiger.right + 4, 2, tiger.right + 34, 18, (tiger.right - 4, 18), '...')
    s.box(116, 4, 146, 52, width=2)
    s.circle(122, 30, 1, filled=True)
    s.center(131, 22, '!', BIG_FONT)


@picture('Speak of the devil', 3)
def speak_of_the_devil_3(s):
    # The phone rings: it is the person they were talking about.
    hare = s.add('eagle', 'surprised', 'perched', left=0)
    s.d.rounded_rectangle([70, 8, 104, 50], radius=4, outline=INK, fill=PAPER, width=2)
    s.center(87, 14, 'Mom', FONT)
    s.circle(87, 43, 2)
    for dy in (-3, 5):
        s.line((60, 22 + dy), (66, 22 + dy), width=2, fill=RED)
        s.line((108, 22 + dy), (114, 22 + dy), width=2, fill=RED)
    s.text(118, 20, 'ring!', FONT)


@picture('You can say that again', 1)
def you_can_say_that_again_1(s):
    # A bowl of great soup, and both agree.
    cat = s.add('chimpanzee', 'happy', 'walking', left=0)
    tiger = s.add('tiger', 'happy', 'sitting', mirrored=True, right=s.width)
    s.d.pieslice([56, 22, 94, 58], 0, 180, outline=INK, fill=PAPER, width=2)
    s.line((54, 40), (96, 40), width=2)
    for x in (66, 75, 84):
        s.line((x, 18), (x + 2, 23), (x, 28))
    s.center(75, 2, 'yum!', FONT)


@picture('You can say that again', 2)
def you_can_say_that_again_2(s):
    # Too hot in here, and both say it.
    s.add('hippo', 'sad', 'yawning', left=0)
    s.add('otter', 'sad', 'waving', right=s.width)
    s.speech(56, 1, 90, 15, (52, 14), 'hot!')
    s.speech(56, 38, 90, 52, (94, 46), 'hot!')
    _sun(s, 73, 27, 5, colour=RED)


@picture('You can say that again', 3)
def you_can_say_that_again_3(s):
    # A long film: one says it was too long, the other agrees.
    cow = s.add('cow', 'flat', 'standing', left=0)
    s.box(66, 10, 120, 34, width=2)
    for x in range(70, 118, 8):
        s.box(x, 12, x + 3, 15, filled=True)
        s.box(x, 29, x + 3, 32, filled=True)
    s.center(93, 17, 'film', FONT)
    s.text(126, 14, 'too', FONT)
    s.text(126, 26, 'long!', FONT)
    s.tick(100, 44, 3)
    s.tick(112, 44, 3)


@picture('Time after time', 1)
def time_after_time_1(s):
    # The gate has been left open again and again.
    for i in range(3):
        left = 6 + i * 31
        s.line((left, 24), (left, 51), width=2)
        s.line((left + 22, 24), (left + 22, 51), width=2)
        s.line((left, 28), (left + 12, 36), width=2)
        s.line((left, 44), (left + 12, 50), width=2)
    s.add('paperclip', 'angry', 'pointing', right=s.width)
    s.center(48, 2, 'again!', BIG_FONT)


@picture('Time after time', 2)
def time_after_time_2(s):
    # The keys are forgotten, once more.
    s.add('hare', 'sad', 'sitting', left=0)
    for i in range(3):
        _key(s, 48 + i * 34, 6 + i * 14)
        s.cross(48 + i * 34 + 12, 38 + i * 4, 3, 2)


@picture('Time after time', 3)
def time_after_time_3(s):
    # The old car breaks down once more.
    props.car(s, 0, 28)
    for x in (12, 22, 32):
        s.line((x, 22), (x + 2, 16), (x, 10))
    s.text(60, 8, '3x', BIG_FONT)
    s.add('tiger', 'sad', 'sitting', right=s.width)
    s.line((64, 36), (86, 36), width=2, fill=RED)


@picture('In the long run', 1)
def in_the_long_run_1(s):
    # Good shoes cost more, but the coins pile up over the years.
    s.polygon([(4, 42), (4, 24), (16, 24), (20, 34), (38, 38), (38, 46), (4, 46)], filled=True)
    s.center(20, 2, 'shoes', FONT)
    for x in range(50, 100, 8):
        s.line((x, 36), (x + 4, 36), width=2)
    s.arrow((96, 36), (104, 36))
    for i in range(4):
        s.d.ellipse([112, 42 - i * 7, 144, 50 - i * 7], outline=INK, fill=PAPER, width=2)
    s.text(60, 14, 'years', FONT)


@picture('In the long run', 2)
def in_the_long_run_2(s):
    # Training now pays off with a healthy heart later.
    s.add('giraffe', 'brave', 'upright', left=0)
    s.line((46, 20), (72, 20), width=2)
    s.box(42, 14, 46, 26, filled=True)
    s.box(72, 14, 76, 26, filled=True)
    for x in range(82, 112, 8):
        s.line((x, 36), (x + 4, 36), width=2)
    s.arrow((110, 36), (116, 36))
    _heart(s, 134, 22, 8)


@picture('In the long run', 3)
def in_the_long_run_3(s):
    # The new road is a short straight line instead of a winding one.
    s.text(2, 2, 'old', FONT)
    s.line((26, 12), (40, 4), (56, 16), (72, 4), (88, 16), (104, 8), (120, 14), (140, 6), width=2)
    s.text(2, 30, 'new', FONT)
    s.line((26, 40), (140, 40), width=3)
    s.clock(132, 26, 6, (0, -3))
    s.center(76, 41, '-10 min', FONT)


@picture('The moment of truth', 1)
def the_moment_of_truth_1(s):
    # The envelope is about to be opened.
    cherry = s.add('cherry', 'happy', 'two feelings', left=0)
    s.box(74, 14, 130, 46, width=2)
    s.line((74, 14), (102, 34), (130, 14), width=2)
    s.center(102, 36, '?', BIG_FONT)


@picture('The moment of truth', 2)
def the_moment_of_truth_2(s):
    # The scales of justice before the verdict.
    s.add('eagle', 'flat', 'perched', left=0)
    s.line((100, 10), (100, 48), width=2)
    s.line((72, 16), (128, 16), width=2)
    for x in (72, 128):
        s.line((x, 16), (x - 8, 32))
        s.line((x, 16), (x + 8, 32))
        s.line((x - 10, 32), (x + 10, 32), width=2)
    s.line((90, 49), (110, 49), width=3)
    s.center(100, 0, 'verdict?', FONT)


@picture('The moment of truth', 3)
def the_moment_of_truth_3(s):
    # About to run: nervous at the start line.
    s.add('beetroot', 'surprised', 'peeking out', left=0)
    s.line((46, 12), (46, 51), width=2)
    for y in range(12, 50, 8):
        s.box(46, y, 52, y + 3, filled=True)
    s.circle(96, 30, 12, width=3)
    s.line((96, 30), (96, 22), width=2)
    s.box(93, 14, 99, 17, filled=True)
    s.text(116, 22, 'GO!', BIG_FONT)


@picture('Time flies', 2)
def time_flies_2(s):
    # A clock with wings flies by while someone is dancing.
    s.add('cherry', 'happy', 'swinging', left=0)
    s.clock(94, 28, 10, (4, -4))
    for sign in (-1, 1):
        s.polygon([(94 + sign * 10, 24), (94 + sign * 26, 14), (94 + sign * 22, 26), (94 + sign * 10, 30)], width=2)


@picture('Time flies', 3)
def time_flies_3(s):
    # Pages of the calendar fly by: it is June already.
    s.add('daisy', 'surprised', 'standing', left=0)
    for i, month in enumerate(('Jan', 'Mar', 'Jun')):
        props.calendar_page(s, 46 + i * 33, 22 - i * 3, month)


@picture('Easy does it', 1)
def easy_does_it_1(s):
    # A heavy shelf is carried carefully.
    giraffe = s.add('giraffe', 'brave', 'leaning right', left=0)
    deer = s.add('paperclip', 'brave', 'standing', right=s.width)
    s.box(46, 14, 110, 46, width=2)
    for y in (26, 38):
        s.line((46, y), (110, y), width=2)
    for x in range(52, 106, 9):
        s.box(x, 18, x + 4, 25, filled=True)
    s.center(78, 0, 'easy...', FONT)


@picture('Easy does it', 2)
def easy_does_it_2(s):
    # A full glass of milk, carried carefully.
    cat = s.add('cat', 'brave', 'carrying', left=0)
    s.polygon([(70, 14), (92, 14), (88, 40), (74, 40)], width=2)
    s.polygon([(72, 26), (90, 26), (88, 40), (74, 40)], filled=True)
    s.line((64, 42), (98, 42), width=3)
    s.drop(104, 18)
    s.text(112, 24, 'slow', FONT)


@picture('Easy does it', 3)
def easy_does_it_3(s):
    # A mug with a cracked handle: hold it carefully.
    s.add('deer', 'brave', 'leaning left', left=0)
    s.d.ellipse([78, 16, 106, 40], outline=INK, fill=PAPER, width=4)
    s.box(52, 10, 90, 48, width=2)
    s.line((98, 18), (104, 24), (98, 28), width=3, fill=RED)
    s.text(112, 6, 'gently', FONT)


@picture('Make a long story short', 1)
def make_a_long_story_short_1(s):
    # The short version: we were late, and the plane was gone.
    s.circle(28, 33, 17, width=2)
    s.line((28, 33), (28, 21), width=3, fill=RED)
    s.line((28, 33), (40, 37), width=3, fill=RED)
    s.center(28, 0, 'late', FONT)
    _plane(s, 106, 18, 16)
    for x in (62, 74):
        s.line((x, 18), (x + 6, 18), width=2)
    s.center(112, 36, 'missed', FONT)


@picture('Make a long story short', 2)
def make_a_long_story_short_2(s):
    # A long story cut down to the good news: the job.
    _squiggle(s, 2, 62, 14)
    _scissors(s, 66, 14)
    props.briefcase(s, 100, 26)
    s.tick(138, 24, 4)


@picture('Make a long story short', 3)
def make_a_long_story_short_3(s):
    # A long story cut down to: the bus broke down.
    s.add('dachshund', 'sad', 'sitting', left=0)
    _squiggle(s, 42, 82, 8)
    _scissors(s, 86, 8)
    s.box(60, 26, 128, 46, width=2)
    for x in (66, 84, 102):
        s.box(x, 30, x + 12, 38, width=1)
    for x in (76, 112):
        s.circle(x, 47, 4, filled=True)
    s.line((130, 30), (146, 22), width=2, fill=RED)


@picture("Pull someone's leg", 2)
def pull_someones_leg_2(s):
    # One asks whether it is serious; the other winks: it is a joke.
    cat = s.add('daisy', 'surprised', 'standing', left=0)
    tiger = s.add('tiger', 'wink', 'sitting', mirrored=True, right=s.width)
    s.center(75, 6, 'serious?', FONT)
    s.center(75, 20, 'ha ha!', FONT)


@picture("Pull someone's leg", 3)
def pull_someones_leg_3(s):
    # Teasing about the cooking: a burnt pan, and a wink.
    tiger = s.add('tiger', 'wink', 'pointing', left=0)
    s.speech(tiger.right + 4, 2, tiger.right + 50, 18, (tiger.right - 2, 14), 'kidding!')
    s.circle(78, 34, 13, width=3)
    s.line((90, 32), (110, 28), width=4)
    s.flame(78, 52, 18, 6, colour=RED)
    s.add('cat', 'sad', 'sitting', right=s.width)


@picture('Cut someone some slack', 1)
def cut_someone_some_slack_1(s):
    # A newcomer on the first day: the rope is left loose.
    s.add('beetroot', 'happy', 'peeking out', left=0)
    props.calendar_page(s, 44, 6, 'Mon')
    _slack(s, 82, 146, 30)


@picture('Cut someone some slack', 2)
def cut_someone_some_slack_2(s):
    # Someone who has been ill asks for a looser rope.
    s.add('beetroot', 'sad', 'peeking out', left=0)
    s.box(56, 6, 62, 30, width=2)
    s.circle(59, 34, 5, filled=True, colour=RED)
    s.line((59, 12), (59, 32), width=2, fill=RED)
    _slack(s, 84, 146, 32)
    s.text(70, 8, 'ill', FONT)


@picture('Cut someone some slack', 3)
def cut_someone_some_slack_3(s):
    # Before the holidays the class gets a looser rope.
    s.add('giraffe', 'happy', 'upright', left=0)
    _sun(s, 62, 14, 7, colour=RED)
    _slack(s, 86, 146, 32)
    s.text(96, 6, 'holiday', FONT)


@picture('Make ends meet', 2)
def make_ends_meet_2(s):
    # Prices go up, and the purse stays nearly empty.
    s.add('cow', 'sad', 'standing', left=0)
    s.line((64, 40), (80, 28), (92, 34), (110, 12), width=3, fill=RED)
    s.text(66, 2, 'prices', FONT)
    s.box(118, 30, 146, 48, width=2)
    s.line((118, 36), (146, 36), width=2)
    s.circle(132, 42, 2)


@picture('Make ends meet', 3)
def make_ends_meet_3(s):
    # A second job: driving a taxi at night.
    s.moon(20, 14, 8)
    for x, y in ((46, 8), (60, 18), (34, 4)):
        s.spark(x, y, 2)
    props.car(s, 80, 28)
    s.box(98, 14, 122, 24, width=2)
    s.center(110, 12, 'TAXI', FONT)
    s.ground(0, 149)
    s.center(30, 34, 'at night', FONT)


@picture('Give the benefit of the doubt', 1)
def give_the_benefit_of_the_doubt_1(s):
    # The scales are not certain, but the decision is: this time, yes.
    s.add('giraffe', 'happy', 'upright', left=0)
    _scale(s, 92, 10, tilt=3)
    s.center(92, 0, '?', FONT)
    s.tick(130, 20, 4)


@picture('Give the benefit of the doubt', 2)
def give_the_benefit_of_the_doubt_2(s):
    # She says she is ill, and is believed.
    koala = s.add('koala', 'sad', 'dozing on the tree', left=0)
    s.speech(koala.right + 4, 4, koala.right + 40, 20, (koala.right - 6, 22), 'ill')
    s.add('deer', 'happy', 'upright', right=s.width)
    s.tick(koala.right + 22, 36, 4)


@picture('Give the benefit of the doubt', 3)
def give_the_benefit_of_the_doubt_3(s):
    # Believe me, I did not know: the scale leans towards "yes".
    s.add('cherry', 'sad', 'two feelings', left=0)
    _scale(s, 100, 14, 5)
    s.center(86, 6, '?', FONT)
    s.tick(132, 24, 4)


@picture('Standing your ground', 1)
def standing_your_ground_1(s):
    # The price will not go down.
    s.add('cow', 'brave', 'standing', center=60)
    s.box(106, 14, 142, 36, width=2)
    s.center(124, 17, '$50', BIG_FONT)
    s.arrow((100, 25), (86, 25), width=3)
    s.cross(12, 26, 5, 2)


@picture('Standing your ground', 2)
def standing_your_ground_2(s):
    # Both sides at the table; one will not move.
    chimp = s.add('chimpanzee', 'brave', 'raised fist', left=0)
    tiger = s.add('tiger', 'brave', 'sitting', mirrored=True, right=s.width)
    s.box(66, 28, 84, 31, filled=True)
    s.line((70, 31), (70, 40), width=2)
    s.line((80, 31), (80, 40), width=2)
    s.center(75, 8, 'NO!', BIG_FONT)


@picture('Standing your ground', 3)
def standing_your_ground_3(s):
    # Pushed from both sides, but standing firm.
    s.add('deer', 'brave', 'upright', center=75)
    for y in (18, 32):
        s.arrow((26, y), (48, y), width=3)
        s.arrow((124, y), (102, y), width=3)
    s.line((54, 51), (96, 51), width=3)


@picture('Getting the show on the road', 1)
def getting_the_show_on_the_road_1(s):
    # Everyone is ready: off we go.
    hare = s.add('hare', 'happy', 'pointing', left=0)
    props.car(s, 70, 26)
    for y in (32, 38, 44):
        s.line((50, y), (64, y))
    s.line((126, 12), (126, 4), width=2)
    s.polygon([(126, 4), (146, 8), (126, 12)], filled=True, colour=RED)
    s.text(74, 6, "let's go!", FONT)


@picture('Getting the show on the road', 2)
def getting_the_show_on_the_road_2(s):
    # The bus leaves at nine.
    s.clock(18, 16, 10, (0, -6))
    s.center(18, 30, '9:00', FONT)
    _bus(s, 40, 22)
    s.arrow((106, 34), (124, 34), width=3)
    for y in (28, 34, 40):
        s.line((130, y), (146, y))


@picture('Getting the show on the road', 3)
def getting_the_show_on_the_road_3(s):
    # After months of planning, the plan is carried out.
    s.box(4, 8, 40, 44, width=2)
    for y in (16, 24, 32):
        s.line((10, y), (34, y))
    s.arrow((46, 26), (68, 26), width=3)
    s.add('eagle', 'brave', 'wings spread', right=s.width)


@picture('In a nutshell', 2)
def in_a_nutshell_2(s):
    # All that is needed, in a nutshell: time and money.
    _nutshell(s, 46, 36)
    s.center(46, 4, 'time + $', BIG_FONT)
    s.add('paperclip', 'happy', 'pointing', right=s.width)


@picture('In a nutshell', 3)
def in_a_nutshell_3(s):
    # A long plan squeezed into one small shell.
    s.add('giraffe', 'happy', 'upright', left=0)
    s.box(50, 6, 80, 46, width=2)
    for y in range(12, 42, 6):
        s.line((55, y), (75, y))
    s.arrow((86, 28), (100, 28), width=3)
    _nutshell(s, 126, 36)
    s.center(126, 8, 'plan', FONT)


@picture('Back to square one', 2)
def back_to_square_one_2(s):
    # The key snapped off in the lock.
    s.box(70, 22, 110, 46, width=2)
    s.d.arc([78, 8, 102, 36], 180, 360, fill=INK, width=3)
    s.circle(90, 33, 2, filled=True)
    _key(s, 114, 30)
    s.line((140, 34), (146, 34), width=3, fill=RED)
    s.add('hare', 'sad', 'sitting', left=0)


@picture('Back to square one', 3)
def back_to_square_one_3(s):
    # All the data is gone: back to the first square.
    s.add('hippo', 'sad', 'peeking out', left=0)
    s.box(60, 10, 96, 40, width=2)
    s.box(68, 10, 88, 20, filled=True)
    s.line((64, 12), (92, 38), width=4, fill=RED)
    s.line((92, 12), (64, 38), width=4, fill=RED)
    s.arrow((100, 26), (118, 26), width=3)
    s.box(122, 14, 146, 38, width=2)
    s.center(134, 18, '1', BIG_FONT)


@picture('Beat around the bush', 2)
def beat_around_the_bush_2(s):
    # Did you break the vase? The answer goes round and round.
    cat = s.add('cat', 'angry', 'pointing', left=0)
    s.polygon([(86, 38), (96, 26), (104, 38), (98, 46)], width=2)
    s.polygon([(106, 40), (116, 36), (120, 46), (108, 48)], width=2)
    s.add('koala', 'sad', 'hugging', right=s.width)


@picture('Beat around the bush', 3)
def beat_around_the_bush_3(s):
    # A request for a loan goes round and round the bush.
    s.add('beetroot', 'happy', 'hiding', left=0)
    blobs = ((80, 30), (92, 28), (86, 20), (74, 22), (98, 34), (70, 34))
    for x, y in blobs:
        s.circle(x, y, 8, filled=True)
    for x, y in blobs:
        s.circle(x, y, 6, filled=True, colour=PAPER)
    s.line((84, 36), (84, 44), width=3)
    for start in range(0, 360, 45):
        s.d.arc([58, 6, 112, 50], start, start + 28, fill=INK, width=2)
    s.circle(134, 24, 9, width=2, colour=RED)
    s.center(134, 16, '$', BIG_FONT)
    s.center(134, 37, 'loan', FONT)


@picture('See eye to eye', 2)
def see_eye_to_eye_2(s):
    # Two sisters lean away from each other: left against right.
    giraffe = s.add('giraffe', 'angry', 'leaning left', left=0)
    deer = s.add('beetroot', 'angry', 'peeking out', right=s.width)
    s.text(46, 6, 'left', FONT)
    s.text(78, 6, 'right', FONT)
    s.cross(75, 34, 5, 2)


@picture('See eye to eye', 3)
def see_eye_to_eye_3(s):
    # The budget is settled: both look at the same sheet and agree.
    s.add('cow', 'happy', 'standing', left=0)
    s.add('paperclip', 'happy', 'standing', right=s.width - 2)
    s.box(68, 6, 116, 46, width=2)
    s.center(92, 9, 'budget', FONT)
    s.tick(86, 32, 5)


@picture('Go with the flow', 2)
def go_with_the_flow_2(s):
    # No opinion about where to eat: just float along.
    s.add('otter', 'relaxed', 'floating with a shell', left=0)
    for y in (22, 32, 42):
        s.line((64, y), (74, y - 3), (84, y), (94, y - 3), (104, y), (114, y - 3), width=1)
    s.arrow((116, 30), (140, 30), width=3)


@picture('Go with the flow', 3)
def go_with_the_flow_3(s):
    # An easy trip: a leaf boat with a suitcase drifts with the stream.
    s.add('dachshund', 'happy', 'wagging its tail', left=0)
    s.polygon([(66, 30), (112, 30), (104, 40), (74, 40)], filled=True)
    _suitcase(s, 80, 16)
    for y in (45, 50):
        s.line((58, y), (68, y - 3), (78, y), (88, y - 3), (98, y), (108, y - 3), (118, y), width=1)
    s.arrow((122, 36), (146, 36), width=3)
