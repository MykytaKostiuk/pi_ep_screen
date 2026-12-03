"""Pictures of the phrases ranked 161 to 180 in phrases.yml: one for each example, as @picture('phrase', number)."""
from . import props
from .canvas import BIG_FONT, FONT, INK, PAPER, RED, picture
from .shapes import (_apple, _ball, _bell, _boat, _bridge, _bruise, _burst, _curtain, _dark, _fish, _heart, _house, _lamb, _no, _phone, _pot, _sheep, _suitcase, _sun, _tree, _trophy, _wait_snail)


@picture('Kept in the dark', 1)
def kept_in_the_dark_1(s):
    # The staff do not know about the sale: it is locked in a sealed envelope.
    dog = s.add('dachshund', 'sad', 'sitting', left=0)
    s.thought(dog.right - 4, 0, dog.right + 24, 16, (dog.right + 6, 24), '?')
    s.box(76, 14, 128, 46, width=2)
    s.line((76, 14), (102, 31), (128, 14), width=2)
    s.circle(102, 31, 4, filled=True, colour=RED)
    s.center(102, 0, 'SALE', FONT)


@picture('Kept in the dark', 2)
def kept_in_the_dark_2(s):
    # Please tell me: a dark room, and someone asking what happened.
    hare = s.add('hare', 'surprised', 'both paws up', left=0)
    s.box(94, 0, 149, 52, filled=True)
    s.speech(hare.right + 4, 4, hare.right + 46, 22, (hare.right + 2, 20), 'what?')
    s.center(121, 16, '?', BIG_FONT, fill=PAPER)


@picture('Kept in the dark', 3)
def kept_in_the_dark_3(s):
    # The risks are on a clipboard, hidden under a black bar.
    cow = s.add('cow', 'sad', left=0)
    s.box(78, 2, 128, 50, width=2)
    s.box(94, 0, 112, 5, filled=True)
    s.line((88, 15), (118, 15), width=2)
    _dark(s, 84, 22, 122, 34)
    s.line((88, 42), (118, 42), width=2)
    s.line((133, 14), (141, 22), width=3, fill=RED)
    s.line((141, 14), (133, 22), width=3, fill=RED)


@picture('Too much time on your hands', 1)
def too_much_time_1(s):
    # Ironing socks, with nothing better to do.
    s.add('tiger', 'flat', 'sitting', left=0)
    s.line((56, 36), (146, 36), width=2)
    s.line((72, 36), (66, 51), width=2)
    s.line((130, 36), (136, 51), width=2)
    s.polygon([(84, 24), (108, 24), (112, 33), (84, 33)], filled=True)
    s.line((88, 21), (104, 21), width=2)
    s.box(120, 26, 130, 35, filled=True, colour=RED)
    s.line((78, 14), (80, 8), (78, 3))
    s.line((92, 14), (94, 8), (92, 3))


@picture('Too much time on your hands', 2)
def too_much_time_2(s):
    # Retired: a big clock ticking and a calendar of empty days.
    hippo = s.add('hippo', 'relaxed', 'yawning', left=0)
    s.clock(hippo.right + 24, 26, 15, (6, 3))
    left = 106
    s.box(left, 6, left + 40, 44, width=2)
    s.box(left, 6, left + 40, 14, filled=True)
    for row in range(3):
        for col in range(3):
            s.box(left + 5 + col * 12, 19 + row * 8, left + 11 + col * 12, 23 + row * 8)


@picture('Too much time on your hands', 3)
def too_much_time_3(s):
    # Free time breeds a silly invention: a machine on wheels with a flag.
    s.add('paperclip', 'happy', 'wire raised', left=0)
    s.bulb(66, 14)
    s.box(80, 22, 130, 42, width=2)
    s.line((105, 22), (105, 8), width=2)
    s.polygon([(105, 4), (118, 8), (105, 12)], filled=True, colour=RED)
    s.circle(90, 44, 6, width=2)
    s.circle(120, 44, 6, width=2)
    s.circle(105, 32, 4, width=2)


@picture('Raring to go', 1)
def raring_to_go_1(s):
    # The team has its bags packed and is ready to leave.
    s.add('deer', 'brave', left=0)
    _suitcase(s, 60, 32)
    _suitcase(s, 90, 32)
    s.arrow((120, 40), (146, 40))
    s.center(104, 4, 'READY!', BIG_FONT)


@picture('Raring to go', 2)
def raring_to_go_2(s):
    # Rested after a night's sleep: the bed is empty and the sun is up.
    s.add('koala', 'happy', 'waving', left=0)
    s.box(74, 34, 124, 46, width=2)
    s.box(74, 28, 84, 34, filled=True)
    s.line((74, 46), (74, 51), width=2)
    s.line((124, 46), (124, 51), width=2)
    _sun(s, 124, 12, 7, colour=RED)


@picture('Raring to go', 3)
def raring_to_go_3(s):
    # First day of camp: a tent with a flag, and the kids are eager.
    s.add('cherry', 'happy', 'swinging', left=0)
    s.polygon([(94, 12), (68, 50), (120, 50)], width=2)
    s.polygon([(94, 30), (86, 50), (102, 50)], filled=True)
    s.line((94, 12), (94, 2), width=2)
    s.polygon([(94, 0), (106, 3), (94, 6)], filled=True, colour=RED)
    s.text(121, 10, 'day 1', FONT)


@picture('Not your cup of tea', 1)
def cup_of_tea_1(s):
    # Horror films: a ghost on the screen, and a hand pushing it away.
    s.add('daisy', 'flat', 'standing', left=0)
    s.box(64, 6, 124, 40, width=2)
    s.line((82, 40), (82, 48), width=2)
    s.line((106, 40), (106, 48), width=2)
    s.line((74, 48), (114, 48), width=2)
    s.polygon([(86, 36), (86, 20), (94, 12), (102, 20), (102, 36), (98, 32), (94, 36), (90, 32)], width=2)
    s.circle(90, 21, 1, filled=True)
    s.circle(98, 21, 1, filled=True)
    _no(s, 134, 24, 10)


@picture('Not your cup of tea', 2)
def cup_of_tea_2(s):
    # Sailing is not for him: a boat on the waves.
    s.add('giraffe', 'flat', left=0)
    s.line((98, 6), (98, 34), width=2)
    s.polygon([(100, 6), (100, 30), (124, 30)], filled=True)
    _boat(s, 82, 118, 36)
    for x in range(64, 140, 12):
        s.d.arc([x, 44, x + 12, 52], 180, 360, fill=INK)
    _no(s, 132, 18, 10)


@picture('Not your cup of tea', 3)
def cup_of_tea_3(s):
    # Opera: loud notes, and a tea cup stays untouched.
    s.add('beetroot', 'flat', 'hiding', left=0)
    for x, y in ((66, 14), (88, 8), (110, 16)):
        s.circle(x, y + 12, 4, filled=True)
        s.line((x + 4, y + 12), (x + 4, y), width=2)
        s.line((x + 4, y), (x + 9, y + 3), width=2)
    s.box(80, 34, 98, 48, width=2)
    s.d.arc([95, 36, 105, 46], 270, 90, fill=INK, width=2)
    _no(s, 132, 30, 11)


@picture('Dwell on the past', 1)
def dwell_on_the_past_1(s):
    # An old photo in a thought bubble, while the road goes on ahead.
    s.add('otter', 'sad', 'floating with a shell', left=0)
    s.thought(60, 0, 100, 32, (56, 40))
    s.box(70, 6, 90, 24, width=2)
    s.circle(80, 12, 3, filled=True)
    s.line((72, 24), (80, 16), (88, 24))
    s.arrow((106, 44), (146, 44))
    s.text(112, 24, 'now', FONT)


@picture('Dwell on the past', 2)
def dwell_on_the_past_2(s):
    # After a breakup: a broken heart.
    s.add('deer', 'sad', 'leaning left', left=0)
    _heart(s, 90, 12, 16)
    s.line((90, 12), (86, 22), (94, 28), (88, 38), width=2, fill=PAPER)
    s.thought(110, 0, 142, 16, (104, 24), '...')


@picture('Dwell on the past', 3)
def dwell_on_the_past_3(s):
    # Do not look back at the faded photo: the way is ahead.
    s.box(4, 8, 40, 38)
    s.d.ellipse([16, 16, 28, 28], outline=INK)
    eagle = s.add('eagle', 'sad', 'pointing', left=50)
    s.arrow((eagle.right + 10, 40), (146, 40), width=2)
    s.text(eagle.right + 16, 20, 'ahead', FONT)


@picture('Back to basics', 1)
def back_to_basics_1(s):
    # The new coach starts again with a ball and a cone.
    s.add('chimpanzee', 'happy', 'waving', left=0)
    _ball(s, 82, 40, 9)
    s.polygon([(112, 50), (118, 28), (124, 50)], filled=True, colour=RED)
    s.line((108, 50), (128, 50), width=2)
    s.text(70, 6, 'step 1', FONT)


@picture('Back to basics', 2)
def back_to_basics_2(s):
    # Short sentences on a lined note.
    s.add('paperclip', 'happy', 'on a lined note', left=0)
    s.box(76, 4, 142, 48, width=2)
    for y, end in ((14, 104), (24, 118), (34, 98)):
        s.line((84, y), (end, y), width=2)
    s.tick(120, 40)


@picture('Back to basics', 3)
def back_to_basics_3(s):
    # A simple soup in one pot.
    s.add('daisy', 'happy', 'standing', left=0)
    _pot(s, 80, 28, 40, 22)
    s.line((130, 6), (146, 34), width=3)
    s.circle(148, 38, 3, filled=True)
    s.text(84, 0, 'simple', FONT)


@picture('Fish out of water', 1)
def fish_out_of_water_1(s):
    # A fish at a fancy party: the chimpanzee in a party hat stares at it.
    s.add('chimpanzee', 'surprised', 'walking', left=0)
    s.polygon([(27, 13), (49, 13), (38, 0)], width=2)
    s.line((33, 8), (43, 8), width=1)
    s.ground(60, 149, 51)
    _fish(s, 96, 46)
    s.center(98, 6, 'party', FONT)
    for x, y in ((126, 18), (140, 12)):
        s.circle(x, y, 6, width=2)
        s.line((x, y + 6), (x, y + 30))


@picture('Fish out of water', 2)
def fish_out_of_water_2(s):
    # A new school, and a lonely one at its door.
    s.add('tiger', 'sad', 'sitting', left=0)
    s.box(76, 18, 146, 51, width=2)
    s.line((76, 18), (111, 6), (146, 18), width=2)
    s.line((111, 6), (111, 0))
    s.box(104, 36, 118, 51, filled=True)
    s.center(111, 22, 'SCHOOL')
    _fish(s, 64, 44)


@picture('Fish out of water', 3)
def fish_out_of_water_3(s):
    # A fish in a farm field, with a cow staring at it.
    s.add('cow', 'surprised', left=0)
    s.ground(30, 149, 51)
    _fish(s, 90, 46)
    for x in (120, 134, 146):
        s.line((x, 51), (x - 2, 42))
        s.line((x, 51), (x + 2, 42))
    s.text(104, 14, 'farm', FONT)


@picture('Cross that bridge when you come to it', 1)
def cross_bridge_1(s):
    # The bridge is far ahead and may never matter: a hare does not worry.
    s.add('chimpanzee', 'relaxed', 'walking', left=0)
    s.thought(60, 2, 92, 20, (64, 30), '?')
    _bridge(s, 108, 138, 40)


@picture('Cross that bridge when you come to it', 2)
def cross_bridge_2(s):
    # It may rain: a cloud far off, and the bridge waits.
    s.add('chimpanzee', 'relaxed', 'walking', left=0)
    s.d.ellipse([64, 4, 96, 18], outline=INK, fill=PAPER, width=2)
    for x in (70, 80, 90):
        s.line((x, 22), (x - 2, 28), width=2)
    _bridge(s, 108, 138, 40)
    s.text(100, 6, 'if', FONT)


@picture('Cross that bridge when you come to it', 3)
def cross_bridge_3(s):
    # Walking calmly towards the bridge with a "later" sign.
    s.add('dachshund', 'happy', 'wagging its tail', left=0)
    _bridge(s, 100, 130, 40)
    s.center(114, 4, 'later', BIG_FONT)
    s.arrow((66, 28), (86, 28))


@picture('A drop in the ocean', 2)
def drop_in_the_ocean_2(s):
    # A few trees on a huge bare plain.
    s.add('koala', 'sad', 'hugging', left=0)
    s.ground(40, 149, 51)
    _tree(s, 58, 51, 26)
    for x in range(86, 150, 14):
        s.line((x, 51), (x, 46))
        s.line((x - 3, 51), (x - 3, 48))
    s.center(112, 8, 'a few trees', FONT)
    s.line((66, 30), (146, 30), width=1)
    s.line((66, 30), (70, 27))
    s.line((66, 30), (70, 33))
    s.line((146, 30), (142, 27))
    s.line((146, 30), (142, 33))


@picture('A drop in the ocean', 3)
def drop_in_the_ocean_3(s):
    # One small drop of help into a wide sea.
    s.add('otter', 'sad', 'floating with a shell', left=0)
    s.box(62, 28, 149, 52, filled=True)
    for y in (34, 42, 48):
        for x in range(64, 148, 14):
            s.d.arc([x, y - 3, x + 8, y + 3], 180, 360, fill=PAPER)
    s.drop(100, 12)
    s.circle(100, 14, 3, filled=True, colour=RED)
    s.polygon([(100, 6), (97, 13), (103, 13)], filled=True, colour=RED)
    s.arrow((100, 20), (100, 27), width=1)
    s.text(108, 6, 'help', FONT)


@picture('Bad apple', 1)
def bad_apple_1(s):
    # One rotten apple among good ones.
    for x in (22, 50, 106, 134):
        _apple(s, x, 34)
    _apple(s, 78, 34, bad=True)
    s.ground(8, 142, 44)
    s.center(78, 4, 'team', FONT)


@picture('Bad apple', 2)
def bad_apple_2(s):
    # The coach takes the rotten one out of the team's crate.
    s.add('paperclip', 'brave', 'pointing', left=0)
    s.box(66, 26, 116, 50, width=2)
    for x in (78, 95, 112):
        _apple(s, x, 24)
    _apple(s, 134, 14, bad=True)
    s.arrow((120, 22), (126, 18), width=1)
    s.line((126, 28), (146, 28))
    s.text(122, 32, 'out', FONT)


@picture('Bad apple', 3)
def bad_apple_3(s):
    # A whole basket looks bad because of one.
    s.add('giraffe', 'sad', 'bending down', left=0)
    s.box(76, 32, 136, 51, width=2)
    for x in (88, 124):
        _apple(s, x, 26)
    _apple(s, 106, 26, bad=True)
    s.line((100, 14), (96, 8))
    s.line((106, 12), (106, 5))
    s.line((112, 14), (116, 8))


@picture('Bells and whistles', 1)
def bells_whistles_1(s):
    # A plain phone is fine; the fancy one is loaded with extras, and crossed out.
    _phone(s, 16, 6, 20, 40)
    s.tick(46, 28, width=3)
    _phone(s, 104, 6, 20, 40)
    _bell(s, 84, 8)
    props.star(s, 140, 12)
    props.star(s, 140, 40)
    props.star(s, 90, 44)
    s.line((106, 18), (122, 34), width=3, fill=RED)
    s.line((122, 18), (106, 34), width=3, fill=RED)


@picture('Bells and whistles', 2)
def bells_whistles_2(s):
    # A basic car with a tick; the bell is not wanted.
    s.text(8, 4, 'basic', BIG_FONT)
    props.car(s, 6, 26)
    s.tick(70, 36, width=3)
    _bell(s, 118, 14)
    _no(s, 118, 25, 14)


@picture('Bells and whistles', 3)
def bells_whistles_3(s):
    # The app works well as it is: a plain window with a tick.
    s.add('paperclip', 'happy', 'pointing', left=0)
    s.box(52, 6, 106, 48, width=2)
    s.box(52, 6, 106, 14, filled=True)
    s.tick(72, 32, width=3)
    _bell(s, 128, 14)
    _no(s, 128, 25, 14)


@picture('Black and blue', 1)
def black_and_blue_1(s):
    # A fall from a bike: it lies on its side, and a bruise is left.
    s.add('hippo', 'sad', 'peeking out', left=0)
    s.circle(84, 42, 8, width=2)
    s.circle(116, 42, 8, width=2)
    s.line((84, 42), (96, 28), (112, 28), (116, 42), width=2)
    s.line((96, 28), (102, 42), (84, 42), width=2)
    s.line((108, 22), (116, 22), width=2)
    s.d.ellipse([126, 6, 146, 22], fill=RED)
    s.d.ellipse([131, 9, 140, 16], fill=INK)


@picture('Black and blue', 2)
def black_and_blue_2(s):
    # A bruised knee.
    s.add('cat', 'sad', 'paw raised', left=0)
    s.polygon([(74, 0), (96, 0), (132, 26), (114, 52), (92, 52), (108, 28)], width=2)
    _bruise(s, 119, 26, 9, 11)


@picture('Black and blue', 3)
def black_and_blue_3(s):
    # Back from a rough football game, with the ball and two bruises.
    deer = s.add('deer', 'sad', 'leaning right', left=0)
    _ball(s, 94, 42, 9)
    _bruise(s, 20, 38, 5, 4)
    _bruise(s, 34, 30, 5, 4)


@picture('Black sheep', 1)
def black_sheep_1(s):
    # One black sheep among white ones.
    for x in (24, 56, 122):
        _sheep(s, x, 44)
    _sheep(s, 90, 44, black=True)
    s.ground(0, 149, 45)
    s.center(75, 0, 'family', FONT)


@picture('Black sheep', 2)
def black_sheep_2(s):
    # It leaves the house for art, with a brush.
    _house(s, 8, 16, 36)
    s.arrow((54, 36), (74, 36))
    _sheep(s, 100, 44, black=True)
    s.line((110, 30), (130, 6), width=2)
    s.circle(132, 6, 3, filled=True, colour=RED)
    s.text(120, 36, 'art', FONT)


@picture('Black sheep', 3)
def black_sheep_3(s):
    # A family photo with one black sheep, turned away from the rest.
    cow = s.add('cow', 'relaxed', left=0)
    left = cow.right + 8
    s.box(left, 4, 148, 49, width=3)
    for x in (left + 20, left + 44):
        _lamb(s, x, 42)
    _lamb(s, left + 66, 42, black=True, right=True)


@picture('Blow up in your face', 1)
def blow_up_1(s):
    # A trick: a gift that explodes.
    s.add('chimpanzee', 'surprised', 'raised fist', left=0)
    s.gift(86, 28, 16)
    _burst(s, 120, 26, 7, 17)
    s.text(76, 4, 'trick', FONT)


@picture('Blow up in your face', 2)
def blow_up_2(s):
    # The plan on paper falls apart when the truth comes out.
    s.add('cat', 'surprised', left=0)
    s.box(70, 8, 106, 46, width=2)
    s.text(74, 12, 'PLAN', FONT)
    _burst(s, 106, 30, 6, 14)
    s.speech(120, 4, 148, 22, (118, 28), 'lie')


@picture('Blow up in your face', 3)
def blow_up_3(s):
    # Cheating with a note on the test: the fuse is lit.
    s.add('tiger', 'surprised', left=0)
    s.box(72, 18, 112, 50, width=2)
    s.text(78, 20, 'TEST', FONT)
    s.circle(130, 34, 9, filled=True)
    s.line((130, 25), (134, 18), (140, 18), width=2)
    _burst(s, 142, 14, 3, 7)


@picture('Close to home', 1)
def close_to_home_1(s):
    # A joke about lazy people hits the napping koala.
    koala = s.add('koala', 'asleep', 'dozing on the tree', left=0)
    s.speech(66, 2, 108, 20, (62, 18), 'lazy!')
    s.arrow((112, 14), (koala.right + 6, 26))


@picture('Close to home', 2)
def close_to_home_2(s):
    # A comment about money hits home: it flinches at the "$".
    _house(s, 6, 12, 40)
    deer = s.add('deer', 'surprised', 'leaning left', left=58)
    s.speech(deer.right + 6, 8, deer.right + 40, 30, (deer.right + 1, 24))
    s.center(deer.right + 23, 10, '$', BIG_FONT)


@picture('Close to home', 3)
def close_to_home_3(s):
    # A film about loneliness: one empty seat before the screen.
    s.add('hippo', 'sad', 'peeking out', left=0)
    s.box(66, 2, 144, 24, width=2)
    s.center(105, 5, 'lonely', FONT)
    s.line((92, 28), (92, 51), width=3)
    s.line((92, 40), (120, 40), width=3)
    s.line((120, 40), (120, 51), width=3)
    s.line((92, 40), (92, 36), width=3)


@picture('Dead in the water', 1)
def dead_in_the_water_1(s):
    # A boat on flat water with a limp sail: the deal goes nowhere.
    s.line((75, 6), (75, 34), width=2)
    s.line((75, 10), (68, 20), (72, 28), (75, 30), width=3, fill=RED)
    _boat(s, 48, 102, 34)
    s.line((20, 48), (140, 48), width=2)
    s.text(100, 10, 'deal', BIG_FONT)
    s.cross(138, 36, 5, 3)


@picture('Dead in the water', 2)
def dead_in_the_water_2(s):
    # A stall with a sale sign and nobody to buy.
    s.add('beetroot', 'sad', 'popping up', left=0)
    s.line((64, 30), (136, 30), width=3)
    s.line((70, 30), (70, 50), width=2)
    s.line((130, 30), (130, 50), width=2)
    s.box(80, 4, 122, 20, width=2)
    s.center(101, 5, 'SALE', FONT)
    s.line((101, 20), (101, 30))
    s.line((138, 34), (148, 44), width=3, fill=RED)
    s.line((148, 34), (138, 44), width=3, fill=RED)


@picture('Dead in the water', 3)
def dead_in_the_water_3(s):
    # After the argument the talks are over: two angry ones with a broken line.
    s.add('eagle', 'angry', left=0)
    s.add('dachshund', 'angry', mirrored=True, right=s.width)
    s.polygon([(70, 6), (82, 6), (76, 20), (84, 20), (72, 38), (76, 24), (68, 24)], filled=True, colour=RED)
    s.text(96, 4, 'talks', FONT)


@picture('Deep down', 1)
def deep_down_1(s):
    # He says no, but far inside he knows she is right.
    s.add('giraffe', 'flat', left=0)
    s.speech(66, 2, 98, 20, (50, 14), 'no!')
    s.line((120, 6), (120, 30), width=2)
    s.line((120, 38), (112, 30), width=2)
    s.line((120, 38), (128, 30), width=2)
    _heart(s, 120, 38, 6)
    s.line((100, 50), (140, 50), width=2)


@picture('Deep down', 2)
def deep_down_2(s):
    # The mistake sits at the bottom of the mind.
    s.add('dachshund', 'sad', 'sitting', left=0)
    s.thought(74, 24, 126, 50, (36, 34), '!')
    s.arrow((100, 2), (100, 22), width=3)
    s.text(112, 4, 'deep', FONT)


@picture('Deep down', 3)
def deep_down_3(s):
    # Tough on the outside, shy inside: two feelings.
    s.add('cherry', 'happy', 'two feelings', left=0)
    s.text(66, 4, 'tough', BIG_FONT)
    s.text(100, 28, 'shy', BIG_FONT)


@picture('Deliver the goods', 1)
def deliver_goods_1(s):
    # The team promised a win and brings home the cup.
    s.add('eagle', 'happy', 'wings spread', left=0)
    _trophy(s, 96, 10)
    s.text(116, 12, 'WIN', BIG_FONT)
    s.tick(118, 38)


@picture('Deliver the goods', 2)
def deliver_goods_2(s):
    # A striker scores: the ball is in the net.
    s.box(12, 6, 100, 50, width=3)
    for x in range(26, 100, 14):
        s.line((x, 8), (x, 50))
    for y in range(18, 50, 12):
        s.line((13, y), (99, y))
    s.circle(56, 36, 10, filled=False, width=2)
    s.d.ellipse([46, 26, 66, 46], fill=PAPER, outline=INK, width=2)
    s.polygon([(56, 31), (61, 35), (59, 41), (53, 41), (51, 35)], filled=True)
    s.tick(116, 28, width=3)
    s.ground(0, 149, 51)


@picture('Deliver the goods', 3)
def deliver_goods_3(s):
    # A great show was promised, and here it is on stage.
    _curtain(s, 0, 24)
    _curtain(s, 126, 150)
    s.add('otter', 'happy', 'showing the shell', center=75)
    s.d.pieslice([98, 6, 116, 24], 0, 360, fill=RED)
    s.ground(24, 126, 51)


@picture('Drag your feet', 1)
def drag_your_feet_1(s):
    # Stop dragging your feet and sign: the koala keeps putting it off.
    koala = s.add('koala', 'relaxed', 'dozing on the tree', mirrored=True, left=0)
    s.speech(koala.right + 6, 2, koala.right + 54, 20, (koala.right + 2, 16), 'later...')
    left = 108
    s.box(left, 14, left + 32, 50, width=2)
    s.center(left + 16, 16, 'form')
    for y in (32, 37):
        s.line((left + 5, y), (left + 27, y))
    s.cross(left + 8, 44, 3, 2)
    s.line((left + 14, 45), (left + 27, 45))


@picture('Drag your feet', 2)
def drag_your_feet_2(s):
    # The road has a hole and a cone; the repairs crawl along like a snail.
    s.line((0, 40), (46, 40), width=3)
    s.d.ellipse([46, 38, 92, 52], fill=INK)
    s.line((92, 40), (149, 40), width=3)
    s.polygon([(110, 40), (118, 14), (126, 40)], filled=True, colour=RED)
    s.line((113, 28), (123, 28), width=3, fill=PAPER)
    s.line((106, 40), (130, 40), width=3)
    _wait_snail(s, 24, 51)
    s.clock(138, 14, 10, (4, 4))
    s.line((136, 25), (140, 25), width=1)


@picture('Drag your feet', 3)
def drag_your_feet_3(s):
    # A slow snail, but the answer is needed today.
    _wait_snail(s, 28, 51)
    s.arrow((64, 44), (84, 44), width=2)
    s.box(92, 2, 146, 34, width=2)
    s.box(92, 2, 146, 10, filled=True, colour=RED)
    s.center(119, 14, 'today', BIG_FONT)
    s.center(119, 36, 'now!', BIG_FONT)


@picture('Drawing a blank', 1)
def drawing_blank_1(s):
    # A surname that will not come: an empty name card.
    s.add('daisy', 'flat', 'standing', left=0)
    s.thought(60, 0, 82, 20, (54, 26), '?')
    s.box(92, 14, 146, 42, width=2)
    s.text(98, 16, 'name:', FONT)
    s.line((98, 36), (140, 36), width=2)


@picture('Drawing a blank', 2)
def drawing_blank_2(s):
    # Nothing comes to mind: an empty thought, and "later".
    s.add('giraffe', 'sad', 'leaning right', left=0)
    s.thought(64, 0, 96, 22, (60, 30))
    s.center(122, 8, 'later', BIG_FONT)
    s.clock(122, 36, 9, (4, -2))


@picture('Drawing a blank', 3)
def drawing_blank_3(s):
    # The last question on the test stays empty.
    s.add('beetroot', 'sad', 'peeking out', left=0)
    s.box(72, 2, 134, 50, width=2)
    for y in (10, 20):
        s.line((78, y), (110, y), width=2)
    s.box(78, 30, 128, 44, width=3, colour=RED)
    s.text(116, 10, '9', FONT)
