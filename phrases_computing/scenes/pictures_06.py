"""Pictures of the phrases ranked 101 to 120 in phrases.yml: one for each example, as @picture('phrase', number)."""
import math

from . import props
from .canvas import BIG_FONT, FONT, INK, PAPER, RED, picture
from .shapes import (_heart, _hourglass, _house, _no, _notes, _phone, _pot, _pressed_clock, _red_paw, _rocker, _star, _stops)


@picture('Catch someone red-handed', 1)
def red_handed_1(s):
    # A paw in the biscuit tin: caught in the act.
    s.add('eagle', 'surprised', 'perched', left=0)
    s.box(72, 26, 112, 48, width=2)
    s.box(68, 20, 116, 27, width=2)
    _red_paw(s, 92, 12)
    s.line((92, 24), (92, 28), width=2, fill=RED)
    s.text(110, 4, 'caught!', FONT)


@picture('Catch someone red-handed', 2)
def red_handed_2(s):
    # The guard's torch finds the thief with a red hand.
    s.add('dachshund', 'angry', 'sitting', left=0)
    s.polygon([(44, 24), (112, 8), (112, 46)], width=1)
    s.box(84, 26, 112, 44, width=2)
    _red_paw(s, 98, 18)
    s.text(116, 12, 'thief!', FONT)


@picture('Catch someone red-handed', 3)
def red_handed_3(s):
    # Cookies, and a red paw in the jar, seen by Mother.
    s.add('hippo', 'surprised', 'peeking out', left=0)
    s.box(54, 26, 82, 48, width=2)
    s.box(52, 20, 84, 26, width=2)
    for x, y in ((62, 38), (73, 42), (70, 33)):
        s.circle(x, y, 3)
    _red_paw(s, 68, 6)
    s.add('cow', 'angry', 'standing', mirrored=True, right=s.width)


@picture('Miss the boat', 2)
def miss_boat_2(s):
    # The application is late: the ship has gone.
    s.add('hare', 'surprised', 'sitting', left=0)
    s.box(54, 10, 84, 40, width=2)
    s.text(59, 13, 'apply', FONT)
    for y in (26, 32):
        s.line((59, y), (79, y))
    s.polygon([(100, 36), (140, 36), (134, 48), (106, 48)], filled=True)
    s.line((120, 12), (120, 36), width=2)
    s.polygon([(122, 14), (122, 32), (140, 32)], width=2)
    s.line((90, 50), (100, 50), width=1)


@picture('Miss the boat', 3)
def miss_boat_3(s):
    # Investors who waited too long watch the ship, full of profit, leave.
    s.add('cow', 'sad', 'standing', left=0)
    s.line((0, 51), (62, 51), width=3)
    s.polygon([(96, 34), (140, 34), (134, 46), (102, 46)], filled=True)
    s.line((118, 12), (118, 34), width=2)
    s.polygon([(120, 14), (120, 32), (140, 32)], width=2)
    s.text(100, 2, '$$$', BIG_FONT)
    s.line((70, 46), (80, 43), (90, 46), width=1)


@picture('The elephant in the room', 1)
def elephant_1(s):
    # The missing money: a big problem that nobody mentions.
    s.add('hippo', 'sad', 'peeking out', left=50)
    s.add('daisy', 'flat', 'standing', left=0)
    s.box(112, 8, 146, 36, width=2)
    s.text(114, 11, 'money', FONT)
    s.center(129, 22, '?', BIG_FONT)
    s.text(112, 40, 'shh...', FONT)


@picture('The elephant in the room', 2)
def elephant_2(s):
    # Let's talk about it: our debt.
    s.add('hippo', 'sad', 'peeking out', left=50)
    s.add('paperclip', 'brave', 'pointing', left=0)
    s.box(112, 10, 146, 34, width=2)
    s.text(116, 13, 'debt', FONT)
    s.text(116, 22, '- $$', FONT)


@picture('The elephant in the room', 3)
def elephant_3(s):
    # An illness that nobody mentions at the dinner table.
    s.add('hippo', 'sad', 'peeking out', left=50)
    s.add('dachshund', 'flat', 'sitting', mirrored=True, left=0)
    s.line((2, 47), (48, 47), width=2)
    s.line((120, 8), (120, 30), width=2)
    s.circle(120, 34, 5, filled=True, colour=RED)
    s.text(112, 40, 'ill', FONT)


@picture('In due course', 1)
def due_course_1(s):
    # The results will come, in time.
    s.add('eagle', 'relaxed', 'perched', left=0)
    _hourglass(s, 66, 14)
    s.box(92, 18, 130, 42, width=2)
    s.line((92, 18), (111, 32), (130, 18), width=2)
    s.text(96, 4, 'results', FONT)


@picture('In due course', 2)
def due_course_2(s):
    # The manager will call when the time comes.
    s.add('cow', 'relaxed', 'standing', left=0)
    _hourglass(s, 80, 14)
    _phone(s, 104, 12, 18, 30)
    s.text(126, 22, 'soon', FONT)


@picture('In due course', 3)
def due_course_3(s):
    # The parcel is on its way.
    s.add('cherry', 'relaxed', 'hanging together', left=0)
    props.car(s, 58, 26)
    s.box(66, 14, 84, 26, width=2)
    s.line((75, 14), (75, 26))
    _hourglass(s, 134, 14)


@picture('Golden opportunity', 1)
def golden_opportunity_1(s):
    # An open door to a job abroad.
    s.add('hare', 'happy', 'both paws up', left=0)
    s.box(58, 8, 92, 50, width=2)
    s.polygon([(92, 8), (110, 14), (110, 46), (92, 50)], width=2)
    props.star(s, 75, 28, fill=RED)
    for y in (18, 28, 38):
        s.line((114, y), (128, y))
    s.text(112, 40, 'abroad', FONT)


@picture('Golden opportunity', 2)
def golden_opportunity_2(s):
    # Meeting the director.
    giraffe = s.add('giraffe', 'brave', 'upright', left=0)
    hare = s.add('hare', 'happy', 'paw raised', mirrored=True, right=s.width - 2)
    mid = (giraffe.right + hare.left) // 2
    _star(s, mid, 14, 11)
    s.box(mid - 25, 30, mid + 25, 46, width=2)
    s.center(mid, 32, 'director', FONT)


@picture('Golden opportunity', 3)
def golden_opportunity_3(s):
    # A chance to learn Spanish.
    s.add('otter', 'happy', 'showing the shell', left=0)
    s.box(60, 6, 94, 51, width=2)
    s.circle(87, 30, 2, filled=True)
    _star(s, 77, 22, 11)
    s.text(102, 20, 'Spanish', FONT)


@picture('In the right place at the right time', 1)
def right_place_1(s):
    # The spotlight finds the right one.
    s.polygon([(50, 0), (78, 0), (96, 51), (32, 51)], width=1)
    s.add('cat', 'surprised', 'sitting', left=44)
    props.star(s, 120, 12, fill=RED)
    s.text(104, 28, 'the part!', FONT)
    s.ground(32, 96)


@picture('In the right place at the right time', 2)
def right_place_2(s):
    # A coin falls exactly on the spot marked with a cross.
    s.add('dachshund', 'happy', 'begging', left=0)
    s.circle(92, 10, 6, width=2)
    s.line((92, 18), (92, 30), width=1)
    s.cross(92, 46, 6, 3)
    s.text(106, 36, 'here!', FONT)


@picture('In the right place at the right time', 3)
def right_place_3(s):
    # Success: the pin on the map and the clock agree.
    s.add('cherry', 'happy', 'hanging together', left=0)
    s.circle(76, 14, 6, filled=True, colour=RED)
    s.polygon([(70, 16), (82, 16), (76, 28)], filled=True, colour=RED)
    s.text(60, 34, 'here', FONT)
    s.text(96, 14, '+', BIG_FONT)
    s.clock(126, 20, 12, (4, -4))
    s.text(112, 38, 'now', FONT)


@picture('Hour of need', 1)
def hour_of_need_1(s):
    # A neighbour brings help to the house.
    _house(s, 90, 8, 44)
    s.add('cat', 'happy', 'carrying', left=0)
    s.line((140, 4), (140, 14), width=3, fill=RED)
    s.line((135, 9), (145, 9), width=3, fill=RED)


@picture('Hour of need', 2)
def hour_of_need_2(s):
    # A true friend comforts you.
    s.add('hippo', 'sad', 'almost under water', left=0)
    s.add('hare', 'happy', 'paw raised', right=s.width)
    _heart(s, 75, 8, 9)
    s.text(62, 34, 'help', FONT)


@picture('Hour of need', 3)
def hour_of_need_3(s):
    # The whole village comes together.
    for x in (12, 120):
        _house(s, x, 14, 26)
    _house(s, 66, 20, 20)
    s.arrow((42, 40), (64, 40), width=2)
    s.arrow((112, 40), (90, 40), width=2)
    s.line((78, 4), (78, 16), width=3, fill=RED)
    s.line((72, 10), (84, 10), width=3, fill=RED)
    s.ground(0, 149)


@picture('Works like a charm', 1)
def works_like_a_charm_1(s):
    # An old recipe that always works.
    s.add('cherry', 'happy', 'hanging together', left=0)
    s.box(58, 8, 92, 44, width=2)
    s.text(62, 11, 'recipe', FONT)
    for y in (26, 32, 38):
        s.line((64, y), (86, y))
    s.tick(108, 24, 4)
    s.spark(124, 10, 3)
    s.spark(134, 28, 3)


@picture('Works like a charm', 2)
def works_like_a_charm_2(s):
    # A cream that works at once.
    s.add('daisy', 'relaxed', 'standing', left=0)
    s.polygon([(64, 12), (90, 12), (86, 46), (68, 46)], width=2)
    s.box(70, 6, 84, 12, filled=True)
    s.text(70, 22, 'cream', FONT)
    s.spark(108, 12, 3)
    s.spark(122, 26, 3)
    s.tick(132, 14, 4)


@picture('Works like a charm', 3)
def works_like_a_charm_3(s):
    # A new lock that clicks shut.
    s.add('chimpanzee', 'happy', 'waving', left=0)
    s.box(70, 26, 106, 48, width=2)
    s.d.arc([76, 8, 100, 40], 180, 360, fill=INK, width=3)
    s.circle(88, 36, 2, filled=True)
    s.text(110, 14, 'click!', FONT)
    s.tick(124, 32, 4)


@picture('Smell a rat', 1)
def smell_a_rat_1(s):
    # An offer too good to be true.
    dog = s.add('dachshund', 'surprised', 'sitting', left=0)
    s.center(dog.right + 6, 0, '?', BIG_FONT)
    for y in (22, 28, 34):
        s.line((dog.right + 2, y), (dog.right + 12, y - 2))
    s.d.rounded_rectangle([64, 14, 122, 44], radius=4, outline=INK, fill=PAPER, width=2)
    s.center(88, 20, '$1', BIG_FONT)
    s.polygon([(116, 4), (142, 4), (148, 12), (142, 20), (116, 20)], filled=True, colour=RED)
    s.circle(140, 12, 1, colour=PAPER, filled=True)
    s.line((122, 20), (118, 16))


@picture('Smell a rat', 2)
def smell_a_rat_2(s):
    # The door is open when it should be shut.
    s.add('cat', 'surprised', 'sitting', left=0)
    s.box(62, 8, 92, 51, width=2)
    s.polygon([(92, 8), (112, 16), (112, 46), (92, 51)], width=2)
    s.text(118, 20, '?!', BIG_FONT)
    for y in (22, 28):
        s.line((46, y), (56, y - 3), width=1)


@picture('Smell a rat', 3)
def smell_a_rat_3(s):
    # Two essays that match word for word.
    s.add('giraffe', 'surprised', 'upright', left=0)
    for left in (54, 98):
        s.box(left, 8, left + 34, 44, width=2)
        for y in (16, 22, 28, 34):
            s.line((left + 5, y), (left + 29, y))
    s.line((88, 22), (96, 22), width=3)
    s.line((88, 30), (96, 30), width=3)


@picture('Off your rocker', 1)
def off_rocker_1(s):
    # A long walk: it is far too far.
    s.add('hare', 'surprised', 'sitting', left=0)
    _rocker(s, 76)
    s.line((98, 40), (130, 40), width=2)
    for x in range(100, 130, 8):
        s.line((x, 36), (x, 44))
    s.text(104, 14, '20 km!', FONT)


@picture('Off your rocker', 2)
def off_rocker_2(s):
    # Freezing outside, yet someone wants to go out.
    s.add('koala', 'surprised', 'hugging', left=0)
    _rocker(s, 76)
    for x, y in ((104, 8), (120, 22), (110, 36), (134, 12)):
        s.spark(x, y, 3)
    s.text(100, 40, 'brr', FONT)


@picture('Off your rocker', 3)
def off_rocker_3(s):
    # Buying a camel: that is crazy.
    s.add('deer', 'surprised', 'upright', left=0)
    s.d.ellipse([58, 22, 108, 38], fill=INK)
    s.circle(72, 22, 6, filled=True)
    s.circle(92, 22, 6, filled=True)
    for x in (62, 72, 94, 104):
        s.line((x, 34), (x, 50), width=3)
    s.line((104, 28), (114, 14), width=7)
    s.d.ellipse([108, 6, 124, 17], fill=INK)
    s.d.rounded_rectangle([120, 9, 130, 17], radius=3, fill=INK)
    s.d.point((116, 10), fill=PAPER)
    s.line((58, 26), (52, 36), width=2)
    s.text(50, 0, 'bought!', FONT)


@picture('Keeping up appearances', 1)
def appearances_1(s):
    # Smiling and well dressed, but the wallet is empty.
    s.add('cat', 'happy', 'sitting', left=0)
    s.box(62, 10, 80, 18, filled=True)
    s.line((58, 18), (84, 18), width=3)
    s.d.rounded_rectangle([90, 24, 126, 44], radius=3, outline=INK, fill=PAPER, width=2)
    s.text(100, 27, '$0', BIG_FONT)
    s.text(60, 30, 'fine!', FONT)


@picture('Keeping up appearances', 2)
def appearances_2(s):
    # No job any more, but still the briefcase every morning.
    s.add('giraffe', 'happy', 'upright', left=0)
    props.briefcase(s, 56, 24)
    s.cross(71, 34, 11, 2)
    props.calendar_page(s, 104, 8, 'May')
    s.text(100, 34, 'months', FONT)


@picture('Keeping up appearances', 3)
def appearances_3(s):
    # Smiling all the time is tiring.
    hippo = s.add('hippo', 'sad', 'yawning', left=0)
    s.speech(hippo.right + 4, 4, hippo.right + 44, 20, (hippo.right - 2, 22), 'fine!')
    s.drop(104, 30)
    s.drop(114, 38)


@picture('Hit the sack', 2)
def hit_sack_2(s):
    # Exhausted: straight to bed.
    s.add('hippo', 'sad', 'yawning', left=0)
    s.box(62, 30, 112, 38, width=2)
    s.box(62, 24, 76, 30, width=2)
    s.line((62, 38), (62, 46), width=2)
    s.line((112, 38), (112, 46), width=2)
    s.text(96, 8, 'z z z', FONT)


@picture('Hit the sack', 3)
def hit_sack_3(s):
    # Children's bedtime is at eight.
    s.add('dachshund', 'asleep', 'sitting', left=0)
    s.clock(70, 18, 11, (-6, 0))
    s.text(60, 33, '8:00', FONT)
    s.box(94, 32, 146, 40, width=2)
    s.box(94, 24, 108, 32, width=2)
    s.box(112, 24, 126, 32, width=2)
    s.line((94, 40), (94, 48), width=2)
    s.line((146, 40), (146, 48), width=2)


@picture('It takes one to know one', 1)
def takes_one_1(s):
    # Both call each other lazy.
    s.add('tiger', 'angry', 'pointing', left=0)
    s.add('eagle', 'angry', 'pointing', mirrored=True, right=s.width)
    s.text(58, 6, 'lazy!', FONT)
    s.text(58, 24, 'you too!', FONT)


@picture('It takes one to know one', 2)
def takes_one_2(s):
    # A gossip calls another a gossip.
    s.add('hare', 'wink', 'pointing', left=0)
    s.add('eagle', 'wink', 'pointing', mirrored=True, right=s.width)
    s.text(56, 6, 'gossip!', FONT)
    s.text(58, 24, '...you!', FONT)


@picture('It takes one to know one', 3)
def takes_one_3(s):
    # "You are a liar!" - "So are you."
    s.add('eagle', 'angry', 'pointing', left=0)
    s.add('tiger', 'wink', 'pointing', mirrored=True, right=s.width)
    s.text(58, 4, 'liar!', FONT)
    s.text(58, 20, 'it takes', FONT)
    s.text(58, 32, 'one...', FONT)


@picture('Pressed for time', 1)
def pressed_1(s):
    # No time to chat.
    s.add('beetroot', 'surprised', 'peeking out', left=0)
    _pressed_clock(s, 98, 22)
    s.text(64, 42, 'no time to chat', FONT)


@picture('Pressed for time', 2)
def pressed_2(s):
    # So just a quick salad.
    s.add('cat', 'surprised', 'sitting', left=0)
    _pressed_clock(s, 98, 18, 9)
    s.d.pieslice([62, 28, 100, 62], 0, 180, outline=INK, fill=PAPER, width=2)
    s.line((60, 44), (102, 44), width=2)
    s.circle(74, 28, 4, width=2)
    s.circle(86, 26, 4, width=2)
    s.text(108, 30, 'quick!', FONT)


@picture('Pressed for time', 3)
def pressed_3(s):
    # A short email instead of a meeting.
    s.add('eagle', 'surprised', 'wings spread', left=0)
    _pressed_clock(s, 98, 16, 9)
    s.box(78, 32, 118, 50, width=2)
    s.line((78, 32), (98, 44), (118, 32), width=2)
    s.text(122, 36, 'email', FONT)


@picture('Tongue-tied', 1)
def tongue_tied_1(s):
    # Meeting a famous singer: nothing comes out.
    beet = s.add('beetroot', 'sad', 'hiding', left=0)
    s.thought(beet.right + 4, 2, beet.right + 38, 20, (beet.right - 10, 18), '...')
    s.circle(100, 14, 7, filled=True)
    s.line((100, 22), (100, 46), width=3)
    s.line((92, 50), (108, 50), width=3)
    _notes(s, 122, 6)
    s.text(114, 28, 'singer', FONT)


@picture('Tongue-tied', 2)
def tongue_tied_2(s):
    # On a first date, speechless.
    deer = s.add('deer', 'flat', 'upright', left=0)
    s.thought(deer.right + 8, 2, 100, 22, (deer.right - 4, 14), '...')
    _heart(s, 124, 14, 9)
    s.text(104, 38, 'date', FONT)


@picture('Tongue-tied', 3)
def tongue_tied_3(s):
    # Speaking in public: the words stick.
    hippo = s.add('hippo', 'sad', 'peeking out', left=22)
    s.polygon([(18, 30), (70, 30), (66, 51), (22, 51)], width=2)
    s.box(18, 28, 70, 32, filled=True)
    s.thought(hippo.right + 6, 2, hippo.right + 36, 20, (hippo.right + 2, 14), '...')
    for top in (30, 44):
        for x in (100, 114, 128):
            s.d.rounded_rectangle([x, top, x + 10, top + 6], radius=2, fill=INK)


@picture('In hot water', 2)
def hot_water_2(s):
    # Missed a meeting: the boss is angry.
    s.add('deer', 'sad', 'upright', left=0)
    s.flame(70, 51, 24, 14)
    _pot(s, 52, 16, 36, 20)
    s.clock(114, 20, 13, (-9, 0))
    s.center(114, 36, 'late', FONT)
    s.line((136, 14), (146, 26), width=3, fill=RED)
    s.line((136, 26), (146, 14), width=3, fill=RED)


@picture('In hot water', 3)
def hot_water_3(s):
    # If mother finds out, there will be trouble.
    s.add('hare', 'surprised', 'sitting', left=0)
    _pot(s, 56, 18, 36, 24)
    s.flame(74, 51, 18, 8, colour=RED)
    s.text(104, 14, 'if Mom', FONT)
    s.text(104, 26, 'finds out', FONT)


@picture("Teacher's pet", 1)
def teachers_pet_1(s):
    # The dog beside the teacher's desk with an apple.
    s.box(6, 4, 54, 30, width=2)
    s.text(12, 8, 'ABC', BIG_FONT)
    s.add('dachshund', 'happy', 'wagging its tail', left=70)
    s.circle(130, 36, 8, filled=True, colour=RED)
    s.line((130, 28), (132, 22), width=2)
    s.text(60, 2, 'pet', FONT)


@picture("Teacher's pet", 2)
def teachers_pet_2(s):
    # The newcomer gets the favourite's place by Friday.
    s.add('koala', 'happy', 'waving', left=0)
    props.calendar_page(s, 66, 8, 'Fri')
    s.circle(108, 30, 7, filled=True, colour=RED)
    s.line((108, 23), (110, 18), width=2)
    props.star(s, 134, 14)


@picture("Teacher's pet", 3)
def teachers_pet_3(s):
    # Never wanted to be the favourite.
    s.add('giraffe', 'flat', 'upright', left=0)
    s.circle(86, 28, 7, filled=True, colour=RED)
    s.line((86, 21), (88, 16), width=2)
    _no(s, 86, 26, 16)
    s.text(110, 24, 'pet?', BIG_FONT)


@picture('Whole nine yards', 1)
def nine_yards_1(s):
    # A band, a cake, balloons, the lot.
    s.add('chimpanzee', 'happy', 'waving', left=0)
    s.polygon([(66, 44), (66, 32), (92, 28), (92, 44)], width=2)
    s.circle(79, 24, 3, filled=True, colour=RED)
    s.d.ellipse([100, 8, 114, 26], fill=INK)
    s.line((107, 26), (107, 40))
    s.d.ellipse([120, 12, 134, 30], fill=RED)
    s.line((127, 30), (127, 42))
    s.text(64, 8, 'band', FONT)


@picture('Whole nine yards', 2)
def nine_yards_2(s):
    # Flowers, music and a limo.
    s.add('daisy', 'happy', 'standing', left=0)
    props.car(s, 64, 26)
    s.line((72, 26), (122, 26), width=1)
    s.spark(70, 8, 3)
    s.spark(84, 14, 3)
    s.text(96, 6, 'limo!', FONT)


@picture('Whole nine yards', 3)
def nine_yards_3(s):
    # A pizza with extra cheese on everything.
    s.add('cow', 'happy', 'standing', left=0)
    s.circle(92, 26, 20, width=3)
    for angle in range(0, 180, 45):
        dx = round(20 * math.cos(math.radians(angle)))
        dy = round(20 * math.sin(math.radians(angle)))
        s.line((92 - dx, 26 - dy), (92 + dx, 26 + dy))
    for x, y in ((84, 18), (98, 22), (88, 34), (102, 32)):
        s.circle(x, y, 3, filled=True, colour=RED)
    s.text(118, 20, 'extra', FONT)
    s.text(112, 32, 'cheese!', FONT)


@picture('Pulling out all the stops', 1)
def all_the_stops_1(s):
    # Nothing is spared for the wedding.
    _stops(s, 8, 8)
    s.circle(86, 28, 9, width=3)
    s.circle(100, 28, 9, width=3, colour=RED)
    _heart(s, 126, 16, 8)


@picture('Pulling out all the stops', 2)
def all_the_stops_2(s):
    # The chef puts everything into tonight's dinner.
    _stops(s, 6, 8)
    _pot(s, 70, 26, 34, 20)
    s.flame(87, 51, 18, 6, colour=RED)
    s.text(112, 14, 'dinner', FONT)
    props.star(s, 130, 34, fill=RED)


@picture('Pulling out all the stops', 3)
def all_the_stops_3(s):
    # A full search for the lost dog.
    _stops(s, 0, 8)
    s.add('dachshund', 'sad', 'sitting', left=62)
    props.magnifier(s, 126, 20, 10, (12, 14))
    s.text(112, 40, 'lost?', FONT)


@picture('On thin ice', 2)
def thin_ice_2(s):
    # Careful what is said: the ice is cracking.
    s.polygon([(4, 44), (62, 44), (66, 51), (0, 51)], width=2)
    s.add('cat', 'sad', 'sitting', left=8, dy=-4)
    s.line((30, 46), (36, 51), width=2, fill=RED)
    s.speech(66, 4, 116, 20, (56, 24), 'careful...')
    s.line((78, 46), (90, 50), (98, 46), width=1)


@picture('On thin ice', 3)
def thin_ice_3(s):
    # The company stands on cracking ice after the scandal.
    s.box(18, 8, 62, 42, width=2)
    for x in (26, 38, 50):
        for y in (14, 26):
            s.box(x, y, x + 6, y + 6)
    s.box(6, 42, 90, 51, width=2)
    s.line((30, 42), (38, 46), (30, 51), width=3, fill=RED)
    s.line((56, 42), (48, 46), (56, 51), width=3, fill=RED)
    s.polygon([(118, 6), (144, 46), (92, 46)], width=2)
    s.line((118, 20), (118, 33), width=4)
    s.box(117, 37, 119, 40, filled=True)
