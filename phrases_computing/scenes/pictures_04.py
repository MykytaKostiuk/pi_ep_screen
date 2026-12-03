"""Pictures of the phrases ranked 61 to 80 in phrases.yml: one for each example, as @picture('phrase', number)."""
from . import props
from .canvas import BIG_FONT, FONT, INK, PAPER, RED, picture
from .shapes import (_bird, _bus, _cloud_3, _countdown, _hard_hat, _heart, _house, _knot, _leaf, _no, _phone, _pine, _plane, _rising_sun, _scale, _suitcase, _tree, _two_goals, _vase, _wall)
from .money import _shop


@picture('White lie', 1)
def white_lie_1(s):
    # "I love the gift" - said with a wink, though it was not true.
    cat = s.add('cat', 'wink', 'sitting', left=0)
    s.gift(62, 30, 20)
    s.speech(cat.right + 2, 2, cat.right + 58, 18, (cat.right - 4, 20), 'I love it!')
    s.text(104, 36, 'meh...', FONT)


@picture('White lie', 2)
def white_lie_2(s):
    # A kind untruth protects someone's feelings, shown as a heart.
    s.add('eagle', 'wink', 'perched', left=0)
    s.speech(54, 2, 96, 18, (48, 24), "it's fine")
    _heart(s, 118, 12, 10)
    s.d.arc([102, 6, 134, 38], 180, 360, fill=INK, width=2)
    s.text(100, 40, 'spared', FONT)


@picture('White lie', 3)
def white_lie_3(s):
    # "Yummy!" - while thinking something else about the soup.
    tiger = s.add('chimpanzee', 'wink', 'walking', left=0)
    s.speech(tiger.right + 4, 2, tiger.right + 40, 18, (tiger.right - 4, 20), 'yum!')
    s.d.pieslice([104, 14, 142, 50], 0, 180, outline=INK, fill=PAPER, width=2)
    s.line((102, 32), (144, 32), width=2)
    s.text(114, 8, 'yuck', FONT)


@picture('In the heat of the moment', 1)
def heat_of_the_moment_1(s):
    # Something hot said in anger, then sorry.
    s.add('cat', 'angry', 'sitting', left=0)
    s.flame(70, 40, 20, 26, colour=RED)
    s.text(100, 6, 'sorry!', BIG_FONT)
    s.arrow((98, 30), (84, 30), width=1)


@picture('In the heat of the moment', 2)
def heat_of_the_moment_2(s):
    # A phone thrown in anger.
    tiger = s.add('tiger', 'angry', 'paw raised', left=0)
    _phone(s, 92, 8, 12, 20)
    for y in (14, 22, 30):
        s.line((68, y), (86, y))
    s.flame(130, 48, 20, 28, colour=RED)


@picture('In the heat of the moment', 3)
def heat_of_the_moment_3(s):
    # Not a time to decide: the box stays crossed out while it is hot.
    s.add('deer', 'brave', 'upright', left=0)
    s.flame(66, 50, 20, 28, colour=RED)
    s.box(94, 6, 140, 38, width=2)
    s.cross(117, 22, 11, 4)


@picture('Kill two birds with one stone', 1)
def two_birds_1(s):
    # Cycling to work is also exercise.
    s.add('hare', 'happy', 'both paws up', left=0)
    _two_goals(s, 58, 'work', 'fit')


@picture('Kill two birds with one stone', 2)
def two_birds_2(s):
    # Shopping on the way home: one bag, two ticks.
    s.add('cat', 'happy', 'carrying', left=0)
    s.polygon([(70, 20), (96, 20), (100, 50), (66, 50)], width=2)
    s.d.arc([75, 8, 91, 28], 180, 360, fill=INK, width=2)
    for y, word in ((2, 'shop'), (28, 'home')):
        s.text(106, y, word)
        s.line((112, y + 18), (116, y + 22), (126, y + 13), width=3)


@picture('Kill two birds with one stone', 3)
def two_birds_3(s):
    # One stone hits two birds on a branch: one trip, and Gran is visited too.
    s.add('tiger', 'happy', 'sitting', left=0)
    s.line((70, 46), (148, 46), width=3)
    _bird(s, 94, 42, False)
    _bird(s, 132, 42, True)
    s.circle(113, 14, 5, filled=True, colour=RED)
    for step in range(5):
        s.circle(54 + step * 11, 4 + step * 2, 1, filled=True)


@picture('So far, so good', 1)
def so_far_so_good_1(s):
    # Halfway up the hill.
    s.add('hare', 'happy', 'sitting', left=0)
    s.polygon([(44, 51), (110, 8), (148, 51)], filled=True)
    s.line((110, 8), (110, 0), width=2)
    s.polygon([(110, 0), (124, 3), (110, 6)], filled=True, colour=RED)
    s.circle(82, 30, 4, filled=True, colour=PAPER)
    s.circle(82, 30, 4, width=2, colour=RED)
    s.text(48, 6, 'so far', FONT)


@picture('So far, so good', 2)
def so_far_so_good_2(s):
    # The engine starts and runs.
    s.add('otter', 'happy', 'waving', left=0)
    props.car(s, 62, 26)
    s.tick(138, 24, 4)
    s.text(112, 6, 'vroom', FONT)


@picture('So far, so good', 3)
def so_far_so_good_3(s):
    # The first week at college went well: a calendar page with a big tick.
    s.add('otter', 'happy', 'waving', left=0)
    s.box(70, 4, 128, 49, width=2)
    s.box(70, 4, 128, 14, filled=True)
    s.line((80, 0), (80, 8), width=2)
    s.line((118, 0), (118, 8), width=2)
    s.line((80, 32), (92, 44), (118, 20), width=4, fill=RED)


@picture('Your days are numbered', 1)
def days_numbered_1(s):
    # The old printer is counting down its last days.
    s.add('paperclip', 'sad', 'standing', left=0)
    s.box(46, 24, 90, 46, width=2)
    s.box(54, 14, 82, 24, width=2)
    s.line((54, 38), (82, 38), width=2)
    _countdown(s, 98, 18, (3, 2, 1))


@picture('Your days are numbered', 2)
def days_numbered_2(s):
    # Days at work crossed out, one after another.
    s.add('cat', 'sad', 'sitting', left=0)
    for i in range(4):
        x = 56 + i * 24
        s.box(x, 14, x + 20, 34, width=2, colour=RED if i == 3 else INK)
        s.cross(x + 10, 24, 5, 2)
    s.text(56, 40, 'missed work', FONT)


@picture('Your days are numbered', 3)
def days_numbered_3(s):
    # The old bridge has cracks.
    s.line((42, 40), (148, 40), width=3)
    s.d.arc([54, 20, 136, 68], 180, 360, fill=INK, width=3)
    for x in (62, 128):
        s.line((x, 40), (x, 51), width=3)
    s.line((92, 22), (97, 30), (91, 36), (96, 41), width=3, fill=RED)
    s.add('tiger', 'sad', 'sitting', left=0)
    s.center(95, 2, '2 days')


@picture('Crack of dawn', 1)
def crack_of_dawn_1(s):
    # Leaving by car while the sun is just rising.
    for x, y in ((14, 6), (34, 14), (50, 4)):
        s.spark(x, y, 2)
    _rising_sun(s, 110, 40)
    props.car(s, 6, 24)
    s.ground(0, 149, 51)


@picture('Crack of dawn', 2)
def crack_of_dawn_2(s):
    # The farmer is up with the sun; the cow is still sleepy.
    s.add('cow', 'asleep', 'standing', left=0)
    _rising_sun(s, 104, 40)
    s.clock(66, 12, 8, (0, -5))
    s.text(58, 24, '5:00', FONT)


@picture('Crack of dawn', 3)
def crack_of_dawn_3(s):
    # An early flight, with the sun barely up.
    s.add('eagle', 'brave', 'wings spread', left=0)
    _rising_sun(s, 82, 40, 11)
    _suitcase(s, 112, 30)
    s.text(66, 4, 'flight', FONT)


@picture('Neck of the woods', 1)
def neck_of_the_woods_1(s):
    # A house among the trees, with a welcome sign.
    s.add('eagle', 'happy', 'waving a wing', left=0)
    _house(s, 62, 20, 30)
    _pine(s, 108, 51, 28)
    s.line((136, 26), (136, 51), width=2)
    s.box(122, 8, 148, 22, width=2)
    s.center(135, 7, 'hi!')


@picture('Neck of the woods', 2)
def neck_of_the_woods_2(s):
    # Asking someone whether they live around here: a pond among the trees.
    otter = s.add('otter', 'happy', 'waving', left=0)
    s.bubble(otter.right + 4, 2, otter.right + 40, 18, (otter.right - 2, 24), '?')
    _pine(s, 74, 51, 28)
    s.d.ellipse([86, 38, 120, 50], outline=INK, fill=PAPER, width=2)
    s.line((94, 44), (102, 44))
    s.line((106, 46), (114, 46))
    _pine(s, 134, 51, 28)


@picture('Neck of the woods', 3)
def neck_of_the_woods_3(s):
    # Someone from my area: a red pin on the map among the trees.
    s.add('dachshund', 'happy', 'wagging its tail', left=0)
    for x, size in ((78, 30), (102, 34), (132, 30)):
        _pine(s, x, 51, size)
    s.circle(116, 10, 5, filled=True, colour=RED)
    s.polygon([(111, 12), (121, 12), (116, 22)], filled=True, colour=RED)


@picture('Break even', 1)
def break_even_1(s):
    # The shop's takings and costs balance on level scales.
    _shop(s, 1)
    s.center(90, 0, '$0', BIG_FONT)
    s.line((90, 22), (90, 50), width=3)
    s.box(83, 50, 97, 52, filled=True)
    s.line((64, 23), (116, 23), width=3)
    s.polygon([(90, 18), (86, 23), (94, 23)], filled=True, colour=RED)
    for x, label in ((64, '+50'), (116, '-50')):
        s.line((x - 11, 36), (x, 23), (x + 11, 36))
        s.box(x - 14, 36, x + 14, 38, filled=True)
        s.center(x, 40, label)


@picture('Break even', 2)
def break_even_2(s):
    # Ten customers a day make the scales level.
    s.add('daisy', 'relaxed', 'standing', left=0)
    _scale(s, 90, 12)
    s.text(106, 36, '10/day', FONT)
    s.circle(76, 18, 3, width=1)
    s.circle(106, 18, 3, width=1)


@picture('Break even', 3)
def break_even_3(s):
    # By the end of the year the line reaches zero.
    s.add('hare', 'happy', 'sitting', left=0)
    s.line((46, 6), (46, 51), width=2)
    s.line((46, 30), (132, 30), width=1)
    s.line((52, 48), (74, 44), (92, 38), (110, 30), width=3)
    s.circle(110, 30, 4, filled=True, colour=RED)
    s.text(116, 12, '0', BIG_FONT)
    s.text(50, 4, 'Dec', FONT)


@picture('Wrap your head around something', 1)
def wrap_head_1(s):
    # A pile of tax papers that makes no sense.
    s.add('beetroot', 'flat', 'peeking out', left=0)
    for i in range(4):
        top = 34 - i * 6
        left = 68 + (i % 2) * 4
        s.box(left, top, left + 44, top + 16, width=2)
    s.center(92, 17, 'tax')
    s.center(132, 10, '?', BIG_FONT)


@picture('Wrap your head around something', 2)
def wrap_head_2(s):
    # A shocking piece of news takes a week to sink in.
    s.add('cow', 'surprised', 'standing', left=0)
    s.box(66, 8, 102, 44, width=2)
    s.center(84, 10, 'NEWS', FONT)
    for y in (24, 30, 36):
        s.line((70, y), (98, y))
    props.calendar_page(s, 116, 12, 'week')


@picture('Wrap your head around something', 3)
def wrap_head_3(s):
    # Helping to untangle a problem.
    s.add('tiger', 'happy', 'paw raised', left=0)
    s.add('paperclip', 'happy', 'pointing', mirrored=True, right=148)
    _knot(s, 84, 20)
    s.center(84, 38, 'problem')


@picture('Read between the lines', 2)
def read_between_2(s):
    # Polite words, but between them: no.
    s.add('daisy', 'flat', 'standing', left=0)
    s.box(60, 4, 118, 48, width=2)
    for y in (12, 28, 42):
        s.line((66, y), (112, y))
    s.text(80, 16, 'no', FONT)
    props.magnifier(s, 130, 20, 10, (12, 14))


@picture('Read between the lines', 3)
def read_between_3(s):
    # A polite email with a hidden anger.
    s.add('deer', 'brave', 'upright', left=0)
    s.box(46, 6, 100, 36, width=2)
    s.line((46, 6), (73, 24), (100, 6), width=2)
    s.center(73, 38, 'angry')
    props.magnifier(s, 124, 18, 10, (12, 14))
    s.line((124, 13), (124, 19), width=2, fill=RED)
    s.line((124, 22), (124, 23), width=2, fill=RED)


@picture('Barking up the wrong tree', 1)
def wrong_tree_1(s):
    # The pen is somewhere else entirely.
    s.add('dachshund', 'angry', 'sitting', left=0)
    _tree(s, 66, 51, 44)
    s.line((100, 44), (130, 44), width=3)
    s.polygon([(130, 44), (136, 42), (136, 46)], filled=True)
    s.text(104, 28, 'pen', FONT)
    s.cross(48, 14, 4, 2)


@picture('Barking up the wrong tree', 2)
def wrong_tree_2(s):
    # Blaming the cat: the dog barks at one tree, but the cat sits in another.
    s.add('dachshund', 'angry', 'sitting', left=0)
    s.arrow((46, 36), (62, 36), width=2)
    s.line((50, 32), (58, 40), width=3, fill=RED)
    s.line((50, 40), (58, 32), width=3, fill=RED)
    _tree(s, 82, 51, 44)
    s.text(78, 12, '?', BIG_FONT)
    _tree(s, 130, 51, 44)
    # The cat among the branches: head with ears, body, tail.
    s.d.ellipse([121, 22, 139, 38], fill=INK)
    s.d.ellipse([123, 12, 135, 24], fill=INK)
    s.d.polygon([(123, 15), (123, 8), (128, 12)], fill=INK)
    s.d.polygon([(135, 15), (135, 8), (130, 12)], fill=INK)
    s.d.rectangle([126, 16, 127, 17], fill=PAPER)
    s.d.rectangle([131, 16, 132, 17], fill=PAPER)
    s.line((139, 34), (143, 28), width=2)


@picture('Barking up the wrong tree', 3)
def wrong_tree_3(s):
    # The search went to the wrong place for weeks.
    s.add('tiger', 'flat', 'sitting', left=0)
    props.magnifier(s, 62, 20, 8, (10, 12))
    _tree(s, 112, 51, 44)
    s.cross(112, 14, 6, 2)
    s.text(76, 40, 'weeks', FONT)


@picture('Think outside the box', 2)
def think_outside_2(s):
    # A different tool for the job: a spoon instead of a screwdriver.
    s.add('paperclip', 'happy', 'pointing', left=0)
    for x in range(44, 90, 8):
        s.line((x, 8), (x + 4, 8))
        s.line((x, 46), (x + 4, 46))
    for y in range(8, 46, 8):
        s.line((44, y), (44, y + 4))
        s.line((88, y), (88, y + 4))
    s.text(52, 22, 'tool?', FONT)
    s.circle(112, 14, 6, width=2)
    s.line((112, 20), (112, 48), width=3)
    s.tick(138, 24, 4)


@picture('Think outside the box', 3)
def think_outside_3(s):
    # Fresh ideas come from outside the box.
    s.add('otter', 'wink', 'waving', left=0)
    for x in range(64, 100, 8):
        s.line((x, 28), (x + 4, 28))
        s.line((x, 50), (x + 4, 50))
    for y in range(28, 50, 8):
        s.line((64, y), (64, y + 4))
        s.line((98, y), (98, y + 4))
    s.bulb(124, 20)
    s.spark(110, 8, 3)
    s.spark(140, 10, 3)
    s.text(112, 38, 'fresh!', FONT)


@picture('Having your heart set on something', 1)
def heart_set_1(s):
    # A boy's dream of flying, with the heart on it.
    s.add('eagle', 'happy', 'pointing', left=0)
    _plane(s, 96, 14, 18)
    _heart(s, 128, 8, 8)
    s.text(70, 34, 'pilot', BIG_FONT)


@picture('Having your heart set on something', 2)
def heart_set_2(s):
    # A red bike wanted more than anything.
    s.add('daisy', 'happy', 'standing', left=0)
    s.circle(76, 38, 9, width=3, colour=RED)
    s.circle(116, 38, 9, width=3, colour=RED)
    s.line((76, 38), (92, 22), (108, 22), (116, 38), width=3, fill=RED)
    s.line((92, 22), (98, 38), (76, 38), width=3, fill=RED)
    s.line((108, 22), (112, 14), (120, 14), width=3, fill=RED)
    _heart(s, 134, 4, 6, colour=INK)


@picture('Having your heart set on something', 3)
def heart_set_3(s):
    # Wanting to win, but it is the first race.
    deer = s.add('deer', 'sad', 'upright', left=0)
    s.thought(deer.right + 10, 2, 100, 26, (deer.right - 4, 12), 'win?')
    s.line((112, 8), (112, 40), width=2)
    for y in range(8, 24, 8):
        s.box(112, y, 120, y + 4, filled=True)
    s.text(106, 40, 'race 1', FONT)


@picture('In the nick of time', 1)
def nick_of_time_1(s):
    # Reaching the station as the train starts to leave.
    s.add('chimpanzee', 'surprised', 'walking', left=0)
    _bus(s, 80, 26)
    s.clock(134, 12, 7, (0, -4))
    s.text(84, 6, 'last call', FONT)


@picture('In the nick of time', 2)
def nick_of_time_2(s):
    # The ambulance arrives at the last moment.
    s.add('hippo', 'sad', 'peeking out', left=0)
    props.car(s, 74, 24)
    s.line((100, 30), (100, 40), width=3, fill=RED)
    s.line((95, 35), (105, 35), width=3, fill=RED)
    s.circle(100, 18, 3, filled=True, colour=RED)
    s.clock(138, 12, 7, (0, -4))


@picture('In the nick of time', 3)
def nick_of_time_3(s):
    # A falling vase is caught by the cat's paw just before it hits the floor.
    s.add('cat', 'surprised', 'paw raised', right=s.width)
    _vase(s, 92, 4)
    for x in (66, 74):
        s.line((x, 6), (x, 24), width=2)
    s.line((50, 51), (118, 51), width=3)


@picture('Your guess is as good as mine', 1)
def guess_1(s):
    # The shop is closed and nobody knows why.
    s.add('hare', 'flat', 'both paws up', left=0)
    s.text(50, 6, '?', BIG_FONT)
    s.polygon([(66, 14), (146, 14), (146, 51), (66, 51)], width=2)
    for x in range(68, 146, 16):
        s.box(x, 14, x + 7, 22, filled=True)
    s.box(74, 28, 114, 44, width=2, colour=RED)
    s.center(94, 29, 'closed', FONT)
    s.box(124, 28, 140, 51, width=2)
    s.circle(135, 40, 1, filled=True)


@picture('Your guess is as good as mine', 2)
def guess_2(s):
    # An empty desk and an empty chair: where is the manager?
    s.add('tiger', 'flat', 'both paws up', left=0)
    s.center(88, 2, 'manager', FONT)
    s.line((64, 30), (118, 30), width=4)
    s.line((68, 32), (68, 51), width=3)
    s.line((114, 32), (114, 51), width=3)
    s.box(78, 34, 104, 44, width=2)
    s.line((124, 22), (124, 44), width=3, fill=RED)
    s.line((124, 44), (142, 44), width=3, fill=RED)
    s.line((126, 44), (126, 51), width=3, fill=RED)
    s.line((141, 44), (141, 51), width=3, fill=RED)


@picture('Your guess is as good as mine', 3)
def guess_3(s):
    # An empty platform and an empty track: when will the train come?
    s.add('cow', 'flat', 'standing', left=0)
    s.line((92, 6), (92, 38), width=3)
    s.box(74, 4, 112, 18, width=2)
    s.center(93, 4, 'train', FONT)
    s.text(122, 8, '?', BIG_FONT)
    s.box(60, 38, 149, 41, filled=True)
    s.line((64, 49), (149, 49), width=2, fill=RED)
    for x in range(66, 149, 10):
        s.line((x, 45), (x, 51), width=2)


@picture('Turn over a new leaf', 2)
def new_leaf_2(s):
    # After the accident, a fresh start: no more accidents, a new leaf.
    s.add('hippo', 'sad', 'peeking out', left=0)
    s.polygon([(70, 40), (82, 16), (94, 40)], width=3)
    s.line((82, 24), (82, 32), width=3)
    s.box(81, 36, 83, 37, filled=True)
    _no(s, 82, 28, 14)
    s.arrow((106, 28), (118, 28), width=2)
    _leaf(s, 124, 42, 26, 14)


@picture('Turn over a new leaf', 3)
def new_leaf_3(s):
    # A new year, a new leaf, and daily exercise.
    s.add('beetroot', 'brave', 'peeking out', left=0)
    _leaf(s, 60, 36, 34, 16)
    s.line((100, 20), (126, 20), width=2)
    s.box(96, 14, 100, 26, filled=True)
    s.box(126, 14, 130, 26, filled=True)
    s.text(100, 34, 'daily', FONT)


@picture('Cut corners', 2)
def cut_corners_2(s):
    # A wheel whose bolt is missing: skipping brake care is dangerous.
    s.add('giraffe', 'angry', 'upright', left=0)
    s.circle(74, 28, 20, width=3)
    s.circle(74, 28, 8, width=2)
    for dx, dy in ((0, -14), (13, -4), (-13, -4), (8, 11)):
        s.circle(74 + dx, 28 + dy, 2, filled=True)
    s.box(96, 38, 105, 48, filled=True, colour=RED)
    s.line((105, 43), (114, 43), width=4, fill=RED)
    s.polygon([(120, 40), (132, 12), (144, 40)], width=3)
    s.line((132, 20), (132, 30), width=3)
    s.box(131, 34, 133, 36, filled=True)


@picture('Cut corners', 3)
def cut_corners_3(s):
    # A company saves money by taking the short way.
    s.add('cow', 'wink', 'standing', left=0)
    s.line((66, 40), (66, 10), (106, 10), width=2)
    s.line((66, 40), (106, 10), width=3, fill=RED)
    s.arrow((100, 14), (106, 10), width=1)
    s.circle(128, 28, 10, width=2)
    s.center(128, 21, '$', BIG_FONT)


@picture('First out of the gate', 1)
def first_gate_1(s):
    # The first with the new idea: already far ahead of the start line.
    s.add('hippo', 'sad', 'yawning', left=0)
    s.line((56, 4), (56, 51), width=3, fill=RED)
    s.add('eagle', 'brave', 'wings spread', left=70)
    s.bulb(132, 14)
    s.spark(144, 6, 3)


@picture('First out of the gate', 2)
def first_gate_2(s):
    # The rival is far ahead and the others chase.
    s.line((4, 8), (4, 51), width=3)
    s.add('cherry', 'sad', 'hanging together', left=12)
    s.add('hare', 'happy', 'both paws up', right=s.width)
    s.arrow((72, 26), (86, 26), width=1)
    s.text(60, 4, 'rival', FONT)


@picture('First out of the gate', 3)
def first_gate_3(s):
    # A new phone leaves the gate before all the others.
    s.add('dachshund', 'happy', 'wagging its tail', left=0)
    s.line((56, 10), (56, 51), width=4)
    s.line((84, 10), (84, 51), width=4)
    s.line((54, 10), (86, 10), width=4)
    for y in (24, 32, 40):
        s.line((96, y), (110, y), width=3, fill=RED)
    _phone(s, 116, 14, 20, 34)
    s.text(113, 1, 'new', FONT)


@picture('Blue collar', 1)
def blue_collar_1(s):
    # A family of builders: a hard hat and a wall.
    s.add('hippo', 'happy', 'peeking out', left=0)
    s.text(56, 30, 'builders', FONT)
    _wall(s, 112, 146, 26, 51)
    _hard_hat(s, 129, 8)


@picture('Blue collar', 2)
def blue_collar_2(s):
    # The people who keep the city running.
    s.add('chimpanzee', 'brave', 'raised fist', left=0)
    for x, h in ((70, 30), (86, 40), (104, 26), (120, 36)):
        s.box(x, 51 - h, x + 12, 51, width=2)
    s.circle(144, 14, 5, width=2)
    s.line((144, 8), (144, 10))
    s.line((144, 18), (144, 20))
    s.text(64, 4, 'city', FONT)


@picture('Blue collar', 3)
def blue_collar_3(s):
    # A job at the docks: a crane and a crate.
    s.add('otter', 'happy', 'showing the shell', left=0)
    s.line((86, 51), (86, 8), width=3)
    s.line((74, 8), (130, 8), width=3)
    s.line((120, 8), (120, 24))
    s.box(110, 24, 130, 40, width=2)
    s.line((60, 46), (146, 46), width=2)


@picture('To make matters worse', 1)
def worse_1(s):
    # Rain all day, and the map is torn and lost.
    s.add('hippo', 'sad', 'almost under water', left=0)
    _cloud_3(s, 24, 8, 40, 14)
    for x, y in ((12, 22), (24, 24), (36, 22)):
        s.line((x, y), (x - 2, y + 5), width=2)
    s.polygon([(78, 10), (98, 14), (118, 8), (134, 12), (130, 30), (136, 46), (116, 42), (98, 48), (80, 44), (84, 28)], width=2)
    s.line((90, 20), (124, 38), width=4, fill=RED)
    s.line((90, 38), (124, 20), width=4, fill=RED)


@picture('To make matters worse', 2)
def worse_2(s):
    # The bus breaks down.
    s.add('otter', 'sad', 'waving', left=0)
    _bus(s, 64, 28)
    for x in (80, 90, 100):
        s.line((x, 22), (x + 2, 16), (x, 10))
    s.line((130, 38), (146, 30), width=3, fill=RED)
    s.text(110, 4, 'worse!', FONT)


@picture('To make matters worse', 3)
def worse_3(s):
    # Late, and the tickets are forgotten.
    s.add('koala', 'sad', 'hugging', left=0)
    s.clock(70, 18, 11, (4, 2))
    s.text(58, 34, 'late', FONT)
    s.polygon([(100, 12), (140, 12), (140, 22), (144, 26), (140, 30), (140, 40), (100, 40),
               (100, 30), (96, 26), (100, 22)], width=2)
    s.line((118, 14), (118, 38), width=1)
    s.line((104, 26), (114, 26), width=2)
    s.line((108, 14), (132, 38), width=4, fill=RED)
    s.line((108, 38), (132, 14), width=4, fill=RED)
