"""Pictures of the phrases ranked 81 to 100 in phrases.yml: one for each example, as @picture('phrase', number)."""
from . import props
from .canvas import BIG_FONT, FONT, INK, PAPER, RED, picture
from .shapes import (_ball, _bell, _boat, _bus, _cloud_3, _grey, _heart, _knot, _plug, _red_plug, _red_question, _rising_sun, _suitcase, _wall)


@picture('Get it out of your system', 1)
def out_of_system_1(s):
    # A good shout lets the anger out.
    s.add('chimpanzee', 'angry', 'raised fist', left=0)
    s.speech(62, 2, 132, 28, (56, 16), 'AAAH!')
    s.text(66, 36, 'let it out', FONT)


@picture('Get it out of your system', 2)
def out_of_system_2(s):
    # A huge cake eaten up to the last crumb.
    s.add('hippo', 'happy', 'yawning', left=0)
    s.d.ellipse([70, 34, 130, 48], outline=INK, fill=PAPER, width=2)
    s.polygon([(74, 36), (74, 22), (126, 22), (126, 36)], width=2)
    s.line((74, 30), (126, 30), width=2)
    s.circle(100, 16, 4, filled=True, colour=RED)
    s.polygon([(100, 36), (126, 36), (126, 22), (100, 22)], filled=True, colour=PAPER)
    s.line((100, 22), (100, 36), width=2)
    s.text(106, 4, 'all gone', FONT)


@picture('Get it out of your system', 3)
def out_of_system_3(s):
    # Running off the urge: it floats away like a balloon.
    s.add('deer', 'brave', 'leaning right', left=22)
    for y in (16, 26, 36):
        s.line((2, y), (12, y), width=2)
    s.d.ellipse([84, 4, 136, 28], outline=RED, width=2)
    s.center(110, 9, 'urge', FONT)
    s.line((110, 28), (106, 36), (112, 44), width=1)


@picture('Off the hook', 2)
def off_hook_2(s):
    # The boss believes me: the hook drops away.
    s.add('giraffe', 'happy', 'upright', left=0)
    s.speech(50, 2, 146, 24, (42, 12), 'I believe you')
    s.line((100, 30), (100, 40), width=3, fill=RED)
    s.d.arc([92, 36, 108, 50], 0, 180, fill=RED, width=3)
    s.line((92, 43), (89, 38), width=3, fill=RED)
    s.arrow((124, 32), (124, 46), width=2)


@picture('Off the hook', 3)
def off_the_hook_3(s):
    # Only a warning this time.
    s.add('tiger', 'relaxed', 'sitting', left=0)
    s.polygon([(70, 40), (88, 10), (106, 40)], width=3, colour=RED)
    s.line((88, 19), (88, 31), width=3, fill=RED)
    s.circle(88, 36, 1, filled=True, colour=RED)
    s.text(112, 20, 'only', FONT)
    s.text(112, 31, 'a sign', FONT)


@picture('On the ball', 1)
def on_the_ball_1(s):
    # A new assistant who is quick and alert.
    s.add('daisy', 'brave', 'standing', left=0)
    _ball(s, 74, 38, 11)
    s.bulb(104, 18)
    s.spark(122, 10, 3)
    s.text(96, 36, 'quick!', FONT)


@picture('On the ball', 2)
def on_the_ball_2(s):
    # Sharp with money.
    s.add('cow', 'wink', 'standing', left=0)
    _ball(s, 76, 38, 9)
    s.circle(108, 20, 10, width=2)
    s.center(108, 13, '$', BIG_FONT)
    s.tick(132, 16, 4)


@picture('On the ball', 3)
def on_the_ball_3(s):
    # Wake up: an alarm rings and the day starts.
    s.add('deer', 'surprised', 'upright', left=0)
    s.circle(80, 28, 12, width=2)
    s.line((80, 28), (80, 21), width=2)
    s.line((72, 14), (78, 17), width=2)
    s.line((88, 14), (82, 17), width=2)
    s.line((68, 22), (64, 20))
    s.line((92, 22), (96, 20))
    _ball(s, 124, 38, 9)
    s.text(110, 8, 'today!', FONT)


@picture('On time', 1)
def on_time_1(s):
    # The meeting begins exactly when the clock says nine.
    s.add('eagle', 'happy', 'perched', left=0)
    s.clock(78, 20, 13, (0, -9))
    s.text(68, 38, '9:00', FONT)
    s.box(100, 8, 148, 28, width=2)
    s.text(105, 11, 'meeting', FONT)
    s.tick(124, 38, 4)


@picture('On time', 2)
def on_time_2(s):
    # Tomorrow at eight, on time.
    s.add('beetroot', 'happy', 'popping up', left=0)
    s.circle(80, 26, 13, width=2)
    s.line((80, 26), (80, 16), width=2)
    s.line((80, 26), (72, 30), width=2)
    s.line((68, 11), (74, 14), width=2)
    s.line((92, 11), (86, 14), width=2)
    s.text(106, 12, '8:00', BIG_FONT)
    s.tick(130, 34, 4)


@picture('On time', 3)
def on_time_3(s):
    # For once the train is exactly on time.
    s.add('tiger', 'surprised', 'sitting', left=0)
    _bus(s, 62, 26)
    s.clock(130, 12, 7, (0, -4))
    s.tick(132, 32, 3)
    s.line((56, 51), (140, 51), width=2)
    s.text(64, 4, 'on time', FONT)


@picture('Piece of cake', 2)
def piece_of_cake_2(s):
    # Nothing to worry about: the test is as easy as a cake.
    s.add('cow', 'relaxed', 'standing', left=0)
    s.box(66, 8, 96, 44, width=2)
    s.text(72, 12, 'A+', BIG_FONT)
    for y in (32, 38):
        s.line((72, y), (90, y))
    s.arrow((102, 26), (112, 26), width=1)
    s.polygon([(118, 40), (118, 28), (146, 24), (146, 40)], width=2)
    s.circle(132, 22, 3, filled=True, colour=RED)


@picture('Piece of cake', 3)
def piece_of_cake_3(s):
    # Baking bread is as easy as eating a slice of cake.
    s.add('koala', 'happy', 'waving', left=0)
    s.d.ellipse([62, 28, 104, 46], outline=INK, fill=PAPER, width=2)
    for x in (74, 84, 94):
        s.line((x, 31), (x + 4, 38))
    for x in (74, 84, 94):
        s.line((x, 22), (x + 2, 18), (x, 12))
    s.text(110, 22, '= easy', FONT)


@picture('Ring a bell', 2)
def ring_a_bell_2(s):
    # A book title that sounds familiar.
    hare = s.add('paperclip', 'flat', 'standing', left=0)
    s.box(66, 20, 96, 48, width=2)
    s.line((72, 20), (72, 48))
    s.text(76, 26, 'The', FONT)
    _bell(s, 122, 14)
    s.text(110, 40, 'bell?', FONT)


@picture('Ring a bell', 3)
def ring_a_bell_3(s):
    # Does the name Carter ring a bell?
    s.add('giraffe', 'surprised', 'upright', left=0)
    s.box(52, 22, 94, 38, width=2)
    s.text(57, 25, 'Carter', FONT)
    _bell(s, 120, 12)
    s.text(106, 36, '?', BIG_FONT)


@picture('Rock the boat', 1)
def rock_boat_1(s):
    # Everyone is happy in the calm boat.
    s.add('hippo', 'happy', 'peeking out', left=30, dy=-6)
    _boat(s, 20, 120, 28)
    s.line((10, 46), (24, 43), (38, 46), (52, 43), (66, 46), (80, 43), (94, 46), (108, 43), (122, 46), (136, 43), width=1)
    s.text(124, 12, "shh!", FONT)


@picture('Rock the boat', 2)
def rock_boat_2(s):
    # She keeps the complaint to herself: the water stays calm.
    s.add('koala', 'relaxed', 'hugging', left=4)
    _boat(s, 0, 68, 30)
    s.line((4, 46), (18, 43), (32, 46), (46, 43), (60, 46), (74, 43), (88, 46), width=1)
    s.thought(80, 6, 134, 24, (70, 30), 'complain')
    s.line((138, 8), (148, 20), width=3, fill=RED)
    s.line((138, 20), (148, 8), width=3, fill=RED)


@picture('Rock the boat', 3)
def rock_boat_3(s):
    # A new rule makes waves in a calm boat.
    s.add('daisy', 'surprised', 'standing', left=26)
    s.polygon([(8, 30), (62, 38), (56, 49), (16, 46)], width=2)
    s.line((2, 51), (12, 47), (22, 51), width=1)
    s.line((56, 51), (66, 47), (76, 51), width=1)
    s.line((90, 14), (90, 50), width=3)
    s.box(80, 2, 148, 24, width=2)
    s.center(115, 6, 'new rule', FONT)


@picture('True colours', 1)
def true_colours_1(s):
    # He hides when help is needed.
    s.add('beetroot', 'sad', 'hiding', left=0)
    s.add('chimpanzee', 'sad', 'waving', right=s.width)
    s.speech(38, 4, 112, 26, (116, 18), 'help me!')


@picture('True colours', 2)
def true_colours_2(s):
    # When things get tough, the nice mask falls off.
    s.add('cherry', 'angry', 'two feelings', left=0)
    s.d.ellipse([58, 26, 92, 42], outline=INK, width=2)
    s.center(75, 28, 'nice', FONT)
    s.arrow((75, 4), (75, 22), width=2)
    _cloud_3(s, 118, 12, 50, 18)
    for x in (100, 110, 138):
        s.line((x, 26), (x - 2, 32), width=2)
    s.polygon([(124, 24), (116, 36), (123, 36), (118, 48), (134, 32), (126, 32), (130, 24)], filled=True, colour=RED)


@picture('True colours', 3)
def true_colours_3(s):
    # Refusing to share: the real self shows.
    s.add('cat', 'flat', 'sitting', left=0)
    s.polygon([(60, 42), (60, 30), (92, 26), (92, 42)], width=2)
    s.circle(76, 24, 3, filled=True, colour=RED)
    s.speech(100, 4, 140, 20, (94, 28), 'mine!')


@picture("Twist someone's arm", 2)
def twist_arm_2(s):
    # "Another slice?" - "Oh, all right."
    s.add('tiger', 'wink', 'carrying', left=0)
    s.polygon([(66, 44), (66, 34), (92, 30), (92, 44)], width=2)
    s.circle(80, 28, 3, filled=True, colour=RED)
    s.add('cow', 'happy', 'standing', mirrored=True, right=s.width)
    s.text(60, 4, 'OK!', BIG_FONT)


@picture("Twist someone's arm", 3)
def twist_arm_3(s):
    # Talked into joining the trip: "Please!" - "OK".
    s.add('paperclip', 'brave', 'pointing', left=0)
    s.speech(34, 2, 84, 20, (30, 14), 'Please!')
    s.add('dachshund', 'happy', 'sitting', right=s.width - 36)
    s.speech(92, 4, 124, 20, (100, 30), 'OK')
    _suitcase(s, 122, 30)


@picture('Up in the air', 2)
def up_in_air_2(s):
    # Camping is not decided: the koala stands between the tent and a question.
    s.polygon([(2, 50), (22, 12), (42, 50)], width=3)
    s.polygon([(22, 50), (22, 34), (30, 50)], filled=True)
    s.add('koala', 'flat', 'waving', center=75)
    s.line((126, 14), (126, 51), width=3)
    s.box(108, 2, 144, 32, width=2)
    _red_question(s, 126, 6)


@picture('Up in the air', 3)
def up_in_air_3(s):
    # The wedding date floats with the balloons.
    s.add('dachshund', 'sad', 'begging', left=0)
    for x in (66, 82, 98):
        s.d.ellipse([x - 7, 2, x + 7, 18], fill=RED if x == 82 else INK)
        s.line((x, 18), (82, 28))
    props.calendar_page(s, 70, 28, '?')
    s.circle(124, 26, 6, width=2)
    s.polygon([(124, 16), (128, 20), (124, 22), (120, 20)], filled=True)


@picture('Break a leg', 2)
def break_a_leg_2(s):
    # Good luck on the stage tonight, Sam!
    for left, right in ((0, 22), (128, 150)):
        s.box(left, 0, right - 1, 51, filled=True)
        for x in range(left + 4, right, 6):
            s.line((x, 0), (x, 51), fill=PAPER)
    s.add('cat', 'brave', 'paw raised', center=75)
    props.star(s, 106, 12, fill=RED)
    s.text(98, 22, 'Sam', FONT)
    s.ground(24, 126)


@picture('Break a leg', 3)
def break_a_leg_3(s):
    # An audition: the clapperboard.
    s.add('chimpanzee', 'wink', 'waving', left=0)
    s.box(70, 24, 118, 46, width=2)
    s.polygon([(70, 12), (118, 8), (118, 20), (70, 24)], filled=True)
    for x in (78, 92, 106):
        s.line((x, 12), (x + 6, 22), width=2, fill=PAPER)
    s.text(76, 30, 'audition', FONT)
    props.star(s, 134, 22, fill=RED)


@picture('All ears', 1)
def all_ears_1(s):
    # Listening with big ears; the words arrive as waves.
    s.add('hare', 'happy', 'sitting', left=60)
    for r in (8, 16, 24):
        s.d.arc([26 - r, 24 - r, 26 + r, 24 + r], 300, 60, fill=INK, width=2)
    s.text(100, 20, 'tell me!', FONT)


@picture('All ears', 2)
def all_ears_2(s):
    # News is coming, and the ears are open.
    deer = s.add('deer', 'surprised', 'upright', left=0)
    s.box(60, 12, 110, 40, width=2)
    s.text(70, 15, 'NEWS?', FONT)
    for y in (28, 34):
        s.line((66, y), (104, y))
    s.arrow((116, 26), (130, 26), width=1)


@picture('All ears', 3)
def all_ears_3(s):
    # Children listening to Grandpa's story.
    s.add('hare', 'happy', 'sitting', left=0)
    s.add('dachshund', 'happy', 'sitting', left=40)
    s.add('cat', 'happy', 'sitting', right=s.width)


@picture('Around the corner', 1)
def around_corner_1(s):
    # Summer, with its sun, is just around the corner.
    s.add('daisy', 'relaxed', 'standing', left=0)
    _rising_sun(s, 118, 44, 12)
    _wall(s, 76, 100)
    s.text(106, 4, 'soon', FONT)


@picture('Around the corner', 2)
def around_corner_2(s):
    # The bakery just beyond the corner.
    s.add('dachshund', 'happy', 'wagging its tail', left=0)
    s.box(120, 14, 146, 51, width=2)
    s.line((116, 14), (150, 14), width=3, fill=RED)
    s.d.ellipse([126, 32, 140, 40], outline=INK, fill=PAPER, width=2)
    _wall(s, 66, 92)
    s.arrow((96, 30), (112, 30), width=1)


@picture('Around the corner', 3)
def around_corner_3(s):
    # Big changes wait just beyond the corner.
    s.add('tiger', 'surprised', 'paw raised', left=0)
    s.polygon([(120, 8), (146, 14), (120, 20)], filled=True, colour=RED)
    s.line((120, 8), (120, 40), width=2)
    _wall(s, 70, 98)
    s.text(104, 28, 'new!', FONT)


@picture('Get cold feet', 2)
def cold_feet_2(s):
    # A nervous bride before the big day at the church.
    s.add('daisy', 'sad', 'standing', left=0)
    s.text(50, 20, 'big day', FONT)
    s.box(104, 22, 146, 51, width=2)
    s.polygon([(100, 22), (125, 10), (150, 22)], width=2)
    s.box(114, 36, 126, 51, filled=True)
    s.box(92, 12, 104, 51, width=2)
    s.line((98, 0), (98, 10), width=3, fill=RED)
    s.line((93, 4), (103, 4), width=3, fill=RED)


@picture('Get cold feet', 3)
def cold_feet_3(s):
    # At the edge, too scared to jump.
    s.polygon([(0, 41), (60, 41), (60, 51), (0, 51)], filled=True)
    s.add('dachshund', 'sad', 'sitting', left=20, dy=-12)
    s.drop(10, 2)
    s.line((78, 46), (90, 42), (102, 46), (114, 42), (126, 46), (138, 42), width=1)
    s.text(80, 8, 'jump?', FONT)


@picture('Grey area', 1)
def grey_area_1(s):
    # Not black, not white: the rule is unclear.
    s.add('cherry', 'flat', 'hanging together', left=0)
    s.box(62, 8, 82, 44, filled=True)
    _grey(s, 88, 8, 112, 44, '?')
    s.box(118, 8, 138, 44, width=2)


@picture('Grey area', 2)
def grey_area_2(s):
    # A friend's photo: may it be used or not?
    s.add('otter', 'flat', 'showing the shell', left=0)
    s.box(66, 8, 104, 36, width=2)
    s.circle(76, 16, 3, width=1)
    s.polygon([(66, 36), (82, 22), (92, 30), (98, 26), (104, 36)], filled=True)
    _grey(s, 112, 14, 146, 38, '?')
    s.text(66, 40, 'legal?', FONT)


@picture('Grey area', 3)
def grey_area_3(s):
    # Ask the teacher about the unclear rule.
    s.add('beetroot', 'flat', 'popping up', left=0)
    _grey(s, 56, 6, 120, 34, 'rule?')
    s.line((88, 34), (88, 46), width=2)
    s.text(100, 40, 'ask', FONT)


@picture('Hit the road', 2)
def hit_the_road_2(s):
    # Off at six, with a long drive ahead.
    s.add('dachshund', 'happy', 'sitting', left=0)
    props.car(s, 52, 22)
    s.clock(132, 14, 9, (-4, 0))
    s.text(120, 28, '6:00', FONT)
    for x in range(44, 100, 12):
        s.line((x, 50), (x + 6, 50), width=2)


@picture('Hit the road', 3)
def hit_the_road_3(s):
    # The band is back on tour.
    s.add('chimpanzee', 'happy', 'walking', left=0)
    props.car(s, 70, 24)
    for x, y in ((64, 6), (122, 8), (134, 22)):
        s.spark(x, y, 3)
    s.text(96, 2, 'tour', FONT)
    s.ground(62, 149)


@picture('In the same boat', 2)
def same_boat_2(s):
    # Neither can pay the rent: the same boat.
    s.add('cat', 'sad', 'sitting', left=18, dy=0)
    s.add('hare', 'sad', 'sitting', left=62)
    _boat(s, 8, 112, 34)
    s.line((14, 46), (28, 43), (42, 46), (56, 43), (70, 46), (84, 43), (98, 46), (112, 43), width=1)
    s.box(118, 6, 146, 26, width=2)
    s.text(122, 9, 'rent?', FONT)


@picture('In the same boat', 3)
def same_boat_3(s):
    # Both lost their jobs, and sit in one boat.
    s.add('otter', 'sad', 'waving', left=10, dy=-6)
    s.add('koala', 'sad', 'hugging', right=s.width - 10)
    _boat(s, 0, 150, 34)
    s.line((4, 51), (20, 47), (36, 51), (52, 47), (68, 51), (84, 47), (100, 51), (116, 47), (132, 51), (146, 47), width=1)
    for top in (7, 21):
        s.d.arc([70, top - 5, 82, top + 3], 180, 360, fill=INK, width=2)
        s.box(64, top, 88, top + 11, width=2)
        s.line((76, top), (76, top + 11))
    s.line((66, 3), (86, 33), width=3, fill=RED)
    s.line((66, 33), (86, 3), width=3, fill=RED)


@picture('On the same page', 2)
def same_page_2(s):
    # Two teams read from one page.
    s.add('cow', 'happy', 'standing', left=0)
    s.add('tiger', 'happy', 'sitting', mirrored=True, right=s.width)
    s.box(62, 12, 88, 42, width=2)
    for y in (20, 26, 32):
        s.line((66, y), (84, y))
    s.tick(75, 8, 3)


@picture('On the same page', 3)
def same_page_3(s):
    # Not agreed on the budget: two different pages.
    s.box(8, 6, 58, 46, width=2)
    s.text(14, 10, 'budget', FONT)
    for y in (24, 30, 36):
        s.line((14, y), (52, y))
    s.cross(75, 26, 6, 3)
    s.box(92, 6, 142, 46, width=2)
    s.text(100, 10, '$ ? $', FONT)
    for y in (24, 30, 36):
        s.line((98, y), (136, y + (y % 2) * 2))


@picture('Pull the plug', 1)
def pull_plug_1(s):
    # The sponsor ends the show: the television goes dark.
    s.add('cow', 'surprised', 'standing', left=0)
    s.box(62, 12, 104, 42, width=2)
    s.line((72, 12), (66, 4), width=1)
    s.line((94, 12), (100, 4), width=1)
    s.text(70, 20, 'show', FONT)
    s.line((74, 42), (74, 48), width=2)
    _plug(s, 124, 40, flip=True)
    s.spark(114, 30, 3)


@picture('Pull the plug', 2)
def pull_plug_2(s):
    # The film is stopped before it is finished: the cord is pulled out.
    s.add('chimpanzee', 'angry', 'raised fist', left=0)
    s.box(78, 2, 138, 22, width=2)
    s.polygon([(78, 2), (138, 2), (138, 10), (78, 10)], filled=True)
    s.center(108, 10, 'film', FONT)
    s.line((84, 24), (100, 30), width=1)
    _red_plug(s, 80, 38)
    s.line((80, 38), (68, 42), (52, 40), width=2)
    s.box(106, 32, 118, 46, filled=True)
    s.spark(100, 38, 3)


@picture('Pull the plug', 3)
def pull_plug_3(s):
    # Stopping a losing plan before more money is lost.
    s.add('giraffe', 'brave', 'upright', left=0)
    s.box(46, 4, 90, 28, width=2)
    s.center(68, 7, 'plan', FONT)
    s.line((52, 22), (84, 22), width=1)
    for x, y in ((56, 38), (72, 46), (86, 36)):
        s.circle(x, y, 4, filled=True)
    s.box(100, 28, 110, 44, filled=True)
    _red_plug(s, 134, 36, flip=True)
    s.line((134, 36), (142, 44), (148, 40), width=2)


@picture('Tie the knot', 1)
def tie_the_knot_1(s):
    # A June wedding: a calendar, two rings.
    props.calendar_page(s, 8, 14, 'Jun')
    s.circle(86, 28, 11, width=3)
    s.circle(104, 28, 11, width=3, colour=RED)
    _heart(s, 130, 18, 8)


@picture('Tie the knot', 2)
def tie_the_knot_2(s):
    # A wedding in a garden: the pair stands under an arch.
    s.add('cherry', 'happy', 'hanging together', center=75)
    s.d.arc([40, 2, 110, 60], 180, 360, fill=INK, width=3)
    for x in (14, 28, 120, 134):
        s.line((x, 51), (x, 40), width=2)
        s.circle(x, 36, 4, width=2)
    s.ground(0, 149)


@picture('Tie the knot', 3)
def tie_the_knot_3(s):
    # A spring wedding: a flower and a knot.
    s.add('daisy', 'happy', 'standing', left=0)
    _knot(s, 90, 28)
    _heart(s, 128, 12, 8)
