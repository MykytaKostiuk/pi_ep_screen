"""Pictures of the phrases ranked 181 to 200 in phrases.yml: one for each example, as @picture('phrase', number)."""
from . import props
from .canvas import BIG_FONT, FONT, INK, PAPER, RED, picture
from .shapes import (_ball, _books, _bus, _castle, _cloud_2, _cup_2, _flag, _gear, _heart, _hourglass, _house, _key, _no, _phone, _plane, _potato, _slack, _squiggle, _sun, _target, _tower, _train_2)


@picture('Face the music', 2)
def face_the_music_2(s):
    hare = s.add('hare', 'sad', left=4)
    s.speech(hare.right + 4, 3, hare.right + 62, 19, (hare.right + 2, 24), 'I lied.')
    s.polygon([(110, 48), (122, 28), (134, 48)], width=2, colour=RED)
    s.line((122, 34), (122, 42), width=2, fill=RED)


@picture('Face the music', 3)
def face_the_music_3(s):
    # A broken lamp; someone points at it.
    s.polygon([(14, 8), (34, 8), (40, 24), (8, 24)], width=2)
    s.line((24, 24), (24, 44), width=2)
    s.box(14, 45, 34, 50, filled=True)
    s.line((22, 8), (26, 15), (21, 20), width=2, fill=RED)
    s.line((10, 30), (16, 34), width=1)
    s.line((38, 30), (32, 34), width=1)
    cat = s.add('paperclip', 'angry', 'pointing', mirrored=True, left=56)
    s.arrow((cat.left - 2, 26), (44, 26), width=1)
    s.add('dachshund', 'sad', 'sitting', right=s.width)


@picture('Far cry from', 1)
def far_cry_from_1(s):
    s.box(4, 30, 38, 51, width=2)
    s.center(21, 36, 'old', FONT)
    s.box(88, 4, 140, 51, width=2)
    for y in (10, 22, 34):
        for x in (94, 108, 122):
            s.box(x, y, x + 8, y + 7)
    s.box(110, 42, 118, 51, filled=True)
    for x in range(46, 80, 8):
        s.line((x, 40), (x + 4, 40), width=2)
    s.arrow((74, 40), (84, 40), width=2)
    s.center(62, 20, 'far', BIG_FONT, fill=RED)
    s.ground(0, 149)


@picture('Far cry from', 2)
def far_cry_from_2(s):
    dog = s.add('dachshund', 'sad', 'sitting', left=0)
    s.box(dog.right + 4, 38, dog.right + 24, 51, width=2)
    s.center(dog.right + 14, 25, 'tiny', FONT)
    _house(s, 96, 10, 44)
    for x in range(dog.right + 30, 90, 8):
        s.line((x, 44), (x + 4, 44), width=2)
    s.ground(dog.right + 2, 149)


@picture('Far cry from', 3)
def far_cry_from_3(s):
    _target(s, 112, 27, 22)
    s.line((20, 40), (50, 28), width=2)
    s.polygon([(50, 28), (44, 25), (45, 31)], filled=True)
    s.line((20, 40), (14, 36), width=1)
    s.line((20, 40), (14, 44), width=1)
    s.center(34, 4, 'hoped', FONT)
    s.circle(86, 27, 2, filled=True)
    for x in range(54, 80, 8):
        s.line((x, 27), (x + 4, 27))
    s.cross(70, 44, 3, 2)


@picture('Hold the fort', 1)
def hold_the_fort_1(s):
    s.add('tiger', 'brave', 'paw raised', left=0)
    s.box(66, 24, 92, 40, width=2)
    s.line((70, 20), (88, 20), width=2)
    s.center(79, 26, 'open', FONT)
    s.circle(122, 36, 12, width=2)
    s.circle(122, 36, 5)
    s.line((104, 20), (104, 44))
    s.line((140, 20), (140, 44))
    s.center(122, 3, 'lunch', FONT)


@picture('Hold the fort', 2)
def hold_the_fort_2(s):
    koala = s.add('koala', 'brave', 'hugging', left=0)
    _castle(s, koala.right + 6, 26, 24)
    _plane(s, 118, 14, 14)
    s.arrow((130, 24), (146, 24), width=1)
    s.center(120, 30, 'boss', FONT)


@picture('Hold the fort', 3)
def hold_the_fort_3(s):
    giraffe = s.add('giraffe', 'brave', 'upright', left=0)
    _castle(s, giraffe.right + 6, 26, 26)
    _bus(s, 86, 28)
    s.arrow((100, 16), (144, 16), width=2)


@picture('Hot potato', 1)
def hot_potato_1(s):
    _potato(s, 48, 36)
    s.box(92, 6, 140, 30, width=2)
    s.center(116, 12, 'new tax', FONT)
    s.arrow((86, 28), (66, 34), width=1)
    s.line((100, 36), (140, 36), width=2)
    s.line((100, 44), (130, 44), width=2)


@picture('Hot potato', 2)
def hot_potato_2(s):
    hippo = s.add('hippo', 'flat', 'peeking out', mirrored=True, left=0)
    s.ground(0, 148)
    cow = s.add('cow', 'flat', 'standing', right=s.width)
    _potato(s, (hippo.right + cow.left) // 2, 46)


@picture('Hot potato', 3)
def hot_potato_3(s):
    chimp = s.add('chimpanzee', 'surprised', 'raised fist', left=0)
    _potato(s, 100, 30)
    s.arrow((100, 4), (100, 7), width=1)
    for x in (82, 118):
        s.line((x, 22), (x, 34), width=1)
    s.line((70, 48), (130, 48), width=2)
    s.line((chimp.right + 8, 10), (chimp.right + 24, 10), width=1)


@picture('Kill time', 1)
def kill_time_1(s):
    s.add('koala', 'relaxed', 'hugging', left=0)
    s.box(52, 26, 80, 50, width=2)
    s.line((56, 32), (76, 32))
    s.line((56, 38), (76, 38))
    s.line((56, 44), (70, 44))
    _plane(s, 112, 14, 16)
    s.center(112, 28, 'wait', FONT)
    s.ground(50, 149)


@picture('Kill time', 2)
def kill_time_2(s):
    s.add('otter', 'happy', 'showing the shell', left=0)
    for x in (56, 78):
        s.box(x, 14, x + 18, 40, width=2)
    _heart(s, 65, 20, 5)
    s.line((87, 22), (87, 32), width=2)
    s.circle(87, 27, 4, filled=True)
    _train_2(s, 96, 18)
    s.center(124, 5, 'train', FONT)
    s.ground(96, 149, 46)


@picture('Kill time', 3)
def kill_time_3(s):
    clip = s.add('paperclip', 'relaxed', 'pointing', left=0)
    _phone(s, 78, 8, 26, 42)
    for y in (22, 32):
        s.line((84, y), (98, y), width=2)
    s.arrow((118, 40), (118, 12), width=2)
    s.arrow((132, 12), (132, 40), width=2)


@picture('Let slip through your fingers', 1)
def let_slip_1(s):
    # A chance falls through the gap between two bars.
    s.add('beetroot', 'sad', 'peeking out', left=0)
    s.box(66, 26, 96, 33, filled=True)
    s.box(116, 26, 146, 33, filled=True)
    s.box(100, 34, 112, 46, filled=True, colour=RED)
    s.line((106, 34), (106, 46), width=2, fill=PAPER)
    s.line((100, 40), (112, 40), width=2, fill=PAPER)
    s.arrow((106, 4), (106, 22), width=2)
    s.text(66, 4, 'chance', FONT)


@picture('Let slip through your fingers', 2)
def let_slip_2(s):
    s.add('eagle', 'sad', 'perched', left=0)
    _cup_2(s, 84, 24)
    s.arrow((100, 36), (118, 46), width=1)
    s.clock(126, 18, 10, (4, 0))
    s.line((126, 18), (126, 11), width=2, fill=RED)
    s.ground(56, 149)


@picture('Let slip through your fingers', 3)
def let_slip_3(s):
    from . import props
    deer = s.add('deer', 'sad', 'leaning right', left=0)
    props.briefcase(s, 84, 24)
    for y in (26, 34, 42):
        s.line((72, y), (80, y), width=1)
    s.arrow((120, 34), (146, 34), width=2)
    s.center(100, 6, 'deal', FONT)


@picture('Lick your wounds', 1)
def lick_wounds_1(s):
    # A lost game, a plaster on the cherry, and off home.
    cherry = s.add('cherry', 'sad', 'hanging together', left=0)
    s.box(cherry.right + 6, 6, cherry.right + 44, 26, width=2)
    s.center(cherry.right + 25, 8, '0:3', BIG_FONT)
    s.line((cherry.right + 25, 26), (cherry.right + 25, 40), width=2)
    s.arrow((cherry.right + 52, 44), (cherry.right + 72, 44), width=2)
    _house(s, 118, 18, 28)
    s.d.rectangle([18, 30, 30, 36], fill=PAPER, outline=INK)


@picture('Lick your wounds', 2)
def lick_wounds_2(s):
    cow = s.add('cow', 'sad', 'head down', left=0)
    s.line((cow.left + 10, 22), (cow.left + 18, 30), width=3, fill=RED)
    s.box(70, 8, 120, 32, width=2)
    s.center(95, 13, '0 : 3', BIG_FONT)
    s.line((84, 32), (84, 46), width=2)
    s.line((106, 32), (106, 46), width=2)
    s.ground(60, 149)


@picture('Lick your wounds', 3)
def lick_wounds_3(s):
    koala = s.add('koala', 'sad', 'hugging', left=0)
    hippo = s.add('hippo', 'sad', 'peeking out', left=koala.right + 6)
    s.line((hippo.left + 12, 20), (hippo.left + 20, 28), width=3, fill=RED)
    s.line((koala.right - 14, 32), (koala.right - 6, 40), width=3, fill=RED)
    s.center(hippo.right + 18, 20, '0:5', BIG_FONT)


@picture('Like clockwork', 1)
def like_clockwork_1(s):
    s.clock(24, 18, 14, (-7, 3))
    s.center(24, 36, '8:00', FONT)
    s.arrow((46, 20), (62, 20), width=2)
    _bus(s, 70, 26)
    s.ground(60, 149)


@picture('Like clockwork', 2)
def like_clockwork_2(s):
    s.add('paperclip', 'happy', 'on a lined note', left=0)
    _gear(s, 80, 28, 12)
    _gear(s, 105, 22, 8, colour=RED)
    _gear(s, 124, 36, 6)
    s.tick(130, 8)


@picture('Like clockwork', 3)
def like_clockwork_3(s):
    # Up at six every morning: the sun rises and the clock shows six.
    dog = s.add('dachshund', 'happy', 'wagging its tail', left=0)
    s.clock(74, 32, 16, (0, 8))
    s.line((74, 32), (74, 40), width=2, fill=RED)
    s.center(74, 0, '6:00', FONT)
    s.d.pieslice([104, 32, 132, 60], 180, 360, fill=INK)
    for dx, dy in ((-1, 0), (-1, -1), (0, -1), (1, -1), (1, 0)):
        s.line((118 + dx * 17, 46 + dy * 17 - 1), (118 + dx * 22, 46 + dy * 22 - 1))
    s.line((100, 46), (140, 46), width=2)


@picture('Living in an ivory tower', 1)
def ivory_tower_1(s):
    _tower(s, 4, 20)
    giraffe = s.add('giraffe', 'happy', 'upright', left=36)
    s.speech(giraffe.right + 6, 2, giraffe.right + 42, 16, (giraffe.right + 2, 20), 'plan!')
    from . import props
    props.car(s, 96, 28)
    s.ground(0, 149)


@picture('Living in an ivory tower', 2)
def ivory_tower_2(s):
    _tower(s, 4, 20)
    s.add('eagle', 'relaxed', 'perched', left=40)
    _books(s, 100, 51, 4)
    s.ground(0, 149)


@picture('Living in an ivory tower', 3)
def ivory_tower_3(s):
    from . import props
    deer = s.add('deer', 'happy', 'upright', left=0)
    s.thought(deer.right + 6, 2, deer.right + 76, 40, (deer.right + 2, 28))
    props.car(s, deer.right + 16, 8)
    _no(s, 126, 26, 12)


@picture('Make or break', 1)
def make_or_break_1(s):
    _ball(s, 30, 26, 11)
    s.arrow((46, 20), (84, 12), width=2)
    s.arrow((46, 32), (84, 40), width=2)
    _cup_2(s, 104, 2)
    s.center(132, 8, 'win', FONT)
    s.line((96, 36), (112, 48), width=4, fill=RED)
    s.line((96, 48), (112, 36), width=4, fill=RED)
    s.center(132, 36, 'out', FONT)


@picture('Make or break', 2)
def make_or_break_2(s):
    tiger = s.add('tiger', 'brave', 'sitting', left=0)
    _ball(s, tiger.right + 14, 42, 8)
    s.box(108, 14, 146, 51, width=2)
    for x in range(114, 146, 8):
        s.line((x, 14), (x, 51))
    for y in (24, 34, 44):
        s.line((108, y), (146, y))
    s.arrow((tiger.right + 26, 36), (104, 30), width=2)
    s.center(80, 3, 'tonight', FONT)


@picture('Make or break', 3)
def make_or_break_3(s):
    hippo = s.add('hippo', 'happy', 'yawning', left=0)
    s.circle(hippo.right + 10, 18, 3, filled=True)
    s.line((hippo.right + 13, 18), (hippo.right + 13, 8), width=2)
    s.line((hippo.right + 16, 14), (hippo.right + 24, 12), width=2)
    s.line((hippo.right + 30, 26), (hippo.right + 44, 26), width=2)
    s.arrow((hippo.right + 44, 26), (hippo.right + 60, 12), width=2)
    s.arrow((hippo.right + 44, 26), (hippo.right + 60, 42), width=2)
    from . import props
    props.star(s, hippo.right + 74, 10)
    s.line((hippo.right + 68, 40), (hippo.right + 80, 48), width=3, fill=RED)
    s.line((hippo.right + 68, 48), (hippo.right + 80, 40), width=3, fill=RED)


@picture('Never in a million years', 1)
def never_million_1(s):
    s.add('hare', 'angry', 'paw raised', left=0)
    s.d.ellipse([70, 24, 126, 46], outline=INK, fill=PAPER, width=2)
    _squiggle(s, 82, 114, 35)
    _no(s, 98, 28, 14)


@picture('Never in a million years', 2)
def never_million_2(s):
    s.add('beetroot', 'surprised', 'popping up', left=0)
    _cup_2(s, 90, 8)
    s.center(90, 32, '1st', BIG_FONT)
    s.spark(66, 12)
    s.spark(118, 12)


@picture('Never in a million years', 3)
def never_million_3(s):
    s.add('koala', 'surprised', 'hugging', left=0)
    _plane(s, 96, 10, 14)
    s.d.arc([114, 16, 144, 40], 180, 360, fill=INK, width=2)
    s.line((114, 28), (129, 44))
    s.line((144, 28), (129, 44))
    s.box(124, 44, 134, 50, filled=True)
    _no(s, 129, 33, 15)


@picture('No time to lose', 1)
def no_time_1(s):
    s.add('chimpanzee', 'surprised', 'walking', left=0)
    _train_2(s, 88, 22)
    s.arrow((62, 30), (82, 30), width=2)
    s.clock(72, 10, 8, (3, -2))
    s.line((72, 10), (72, 5), width=2, fill=RED)
    s.ground(60, 149)


@picture('No time to lose', 2)
def no_time_2(s):
    s.add('deer', 'surprised', 'leaning right', left=0)
    _cloud_2(s, 64, 14)
    s.line((64, 24), (60, 32), (66, 32), (62, 42), width=3, fill=RED)
    _house(s, 96, 20, 36)
    for x in (52, 76):
        s.drop(x, 30)
    s.arrow((50, 46), (90, 46), width=1)


@picture('No time to lose', 3)
def no_time_3(s):
    s.add('cat', 'surprised', 'carrying', left=0)
    s.box(80, 26, 126, 51, width=2)
    s.polygon([(76, 26), (130, 26), (126, 16), (80, 16)], width=2)
    for x in (88, 100, 112):
        s.line((x, 16), (x - 2, 26))
    s.center(103, 32, 'SHOP', FONT)
    s.clock(138, 10, 8, (3, -2))
    s.line((138, 10), (138, 4), width=2, fill=RED)


@picture('Now or never', 1)
def now_or_never_1(s):
    s.add('daisy', 'surprised', 'standing', left=0)
    _hourglass(s, 78, 14, colour=RED)
    s.box(106, 20, 144, 51, width=2)
    s.line((102, 18), (148, 18), width=3)
    s.center(125, 28, 'SHOP', FONT)


@picture('Now or never', 2)
def now_or_never_2(s):
    # Ask her out before time runs out: reach the heart before the sand is gone.
    cherry = s.add('cherry', None, 'two feelings', left=0)
    _hourglass(s, 74, 4)
    _heart(s, 112, 8, 14)
    s.arrow((cherry.right + 4, 46), (100, 46), width=2)


@picture('Now or never', 3)
def now_or_never_3(s):
    s.add('otter', 'surprised', 'waving', left=0)
    s.box(80, 8, 126, 51, width=2)
    s.polygon([(126, 8), (126, 51), (112, 46), (112, 12)], filled=True)
    s.arrow((76, 24), (90, 24), width=2)
    s.arrow((148, 24), (134, 24), width=2)
    s.line((108, 12), (108, 46), width=3, fill=RED)


@picture('Under your nose', 2)
def under_nose_2(s):
    s.add('giraffe', 'surprised', 'bending down', left=0)
    s.box(70, 34, 126, 51, width=2)
    s.center(98, 37, 'answer', FONT)
    s.bulb(98, 16)
    s.spark(80, 14)
    s.spark(116, 14)


@picture('Under your nose', 3)
def under_nose_3(s):
    cat = s.add('cat', 'angry', 'sitting', left=0)
    s.ground(cat.right + 4, 149)
    _key(s, cat.right + 8, 40)
    dog = s.add('dachshund', 'wink', 'sitting', right=s.width)
    s.line((cat.right + 12, 30), (cat.right + 16, 38), width=1)
    s.center(90, 14, 'hidden', FONT)


@picture('With flying colours', 2)
def flying_colours_2(s):
    s.add('daisy', 'happy', 'standing', left=0)
    s.box(78, 10, 124, 51, width=2)
    s.circle(101, 28, 11, width=3, colour=RED)
    s.center(101, 22, 'A', BIG_FONT)
    s.line((84, 44), (118, 44), width=1)
    s.line((130, 14), (146, 14), width=2)
    s.line((130, 20), (140, 20), width=2)


@picture('With flying colours', 3)
def flying_colours_3(s):
    s.add('chimpanzee', 'happy', 'raised fist', left=0)
    _flag(s, 80, 6)
    _flag(s, 112, 14, 40)
    s.line((80, 8), (112, 16), width=1)
    s.ground(70, 149)


@picture('Bend over backwards', 2)
def bend_backwards_2(s):
    deer = s.add('deer', 'happy', 'leaning left', left=0)
    _house(s, 80, 12, 40)
    _key(s, 128, 36)
    s.arrow((deer.right + 4, 44), (74, 44), width=1)


@picture('Bend over backwards', 3)
def bend_backwards_3(s):
    from . import props
    giraffe = s.add('giraffe', 'happy', 'leaning right', left=0)
    s.gift(70, 28, 14)
    s.line((76, 14), (82, 18), width=1)
    for i in range(3):
        props.star(s, 108 + i * 14, 14, fill=RED if i == 0 else INK)
    s.center(122, 30, 'customers', FONT)


@picture('Hit the books', 2)
def hit_books_2(s):
    from . import props
    cow = s.add('cow', 'brave', 'head down', left=0)
    _books(s, 62, 51, 4)
    props.calendar_page(s, 112, 22, '!')
    s.line((112, 12), (138, 12), width=3, fill=RED)


@picture('Hit the books', 3)
def hit_books_3(s):
    from . import props
    s.add('cherry', 'flat', 'hanging together', left=0)
    props.calendar_page(s, 56, 6, 'Sat')
    props.calendar_page(s, 56, 30, 'Sun')
    _books(s, 96, 51, 5, 40)
    _sun(s, 140, 10, 3)


@picture('Burn the midnight oil', 2)
def midnight_oil_2(s):
    # Late at night before an exam: a yawn at the desk, lamp on, books, midnight.
    hippo = s.add('hippo', 'flat', 'yawning', left=0)
    s.moon(142, 9, 6)
    s.clock(112, 12, 9, (0, -4))
    s.line((60, 42), (148, 42), width=2)
    s.line((64, 42), (64, 51), width=2)
    s.line((144, 42), (144, 51), width=2)
    s.line((74, 41), (74, 28), (86, 20), width=2)
    s.box(70, 38, 80, 41, filled=True)
    s.polygon([(82, 14), (96, 20), (88, 26)], filled=True, colour=RED)
    _books(s, 108, 41, 2, 28)


@picture('Burn the midnight oil', 3)
def midnight_oil_3(s):
    s.add('hippo', 'flat', 'peeking out', left=0)
    s.clock(80, 18, 14, (0, -6))
    s.line((80, 18), (80, 8), width=2, fill=RED)
    s.moon(112, 12, 6)
    from . import props
    props.calendar_page(s, 112, 28, 'Fri')
    s.center(80, 38, '12:00', FONT)


@picture('Learn the ropes', 2)
def learn_ropes_2(s):
    from . import props
    s.add('paperclip', 'flat', 'standing', left=0)
    _slack(s, 70, 108, 22)
    props.calendar_page(s, 120, 18, '7')


@picture('Learn the ropes', 3)
def learn_ropes_3(s):
    bee = s.add('beetroot', 'happy', 'peeking out', left=0)
    eagle = s.add('eagle', 'happy', 'pointing', mirrored=True, right=s.width)
    s.speech(bee.right + 4, 2, bee.right + 48, 18, (bee.right + 8, 24), 'Ask Sam')


@picture('Hit the nail on the head', 2)
def nail_head_2(s):
    # The hammer face lands squarely on the nail head.
    s.box(40, 43, 130, 51, filled=True)
    s.line((94, 30), (94, 43), width=3)
    s.box(86, 26, 102, 30, filled=True, colour=RED)
    s.box(76, 12, 112, 24, filled=True)
    s.line((104, 12), (114, 0), width=4)
    s.line((74, 31), (79, 28))
    s.line((114, 31), (109, 28))
    s.tick(124, 34, width=3)


@picture('Hit the nail on the head', 3)
def nail_head_3(s):
    s.box(70, 6, 112, 50, width=2)
    for y in (14, 20, 26):
        s.line((76, y), (106, y))
    s.line((76, 34), (106, 34), width=3, fill=RED)
    _target(s, 134, 26, 14)
    s.arrow((116, 26), (130, 26), width=1)
