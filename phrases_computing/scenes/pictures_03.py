"""Pictures of the phrases ranked 41 to 60 in phrases.yml: one for each example, as @picture('phrase', number)."""
import math

from . import props
from .canvas import BIG_FONT, FONT, INK, PAPER, RED, picture
from .shapes import (_bus, _coin_stack, _cross, _dashed, _dashed_arc, _eye, _heart, _house, _no, _phone, _sun, _tilted, _umbrella)


@picture('In the wrong place at the wrong time', 1)
def wrong_place_1(s):
    # A flowerpot falls just where someone sits.
    s.add('koala', 'surprised', 'hugging', left=20)
    s.box(78, 4, 96, 14, width=2)
    s.line((81, 14), (93, 14), width=2)
    for x in (82, 92):
        s.line((x, 18), (x, 26))
    s.polygon([(116, 40), (130, 14), (144, 40)], width=3, colour=RED)
    s.line((130, 22), (130, 31), width=3, fill=RED)
    s.circle(130, 36, 1, filled=True, colour=RED)
    s.ground(60, 149)


@picture('In the wrong place at the wrong time', 2)
def wrong_place_2(s):
    # A tourist with a camera stands in the way of the bus.
    s.add('koala', 'happy', 'waving', left=0)
    s.box(40, 14, 52, 22, width=2)
    _bus(s, 80, 26)
    s.line((66, 12), (66, 28), width=3, fill=RED)
    s.circle(66, 36, 2, filled=True, colour=RED)


@picture('In the wrong place at the wrong time', 3)
def wrong_place_3(s):
    # A car drives through a puddle and splashes someone.
    s.add('cat', 'surprised', 'sitting', left=0)
    props.car(s, 90, 26)
    s.d.arc([48, 38, 90, 56], 0, 180, fill=INK, width=2)
    for x, y in ((58, 28), (68, 20), (78, 28), (64, 34), (74, 36)):
        s.drop(x, y)
    s.ground(46, 149)


@picture('This day and age', 1)
def this_day_and_age_1(s):
    # Everybody holds a phone today.
    s.add('tiger', 'happy', 'sitting', left=0)
    for i in range(4):
        _phone(s, 62 + i * 21, 20 + (i % 2) * 6)
    s.text(70, 2, 'everyone', FONT)


@picture('This day and age', 2)
def this_day_and_age_2(s):
    # A letter crossed out; messages go on the phone now.
    s.add('hare', 'flat', 'sitting', left=0)
    s.box(50, 18, 86, 42, width=2)
    s.line((50, 18), (68, 32), (86, 18), width=2)
    _no(s, 68, 30, 16)
    _phone(s, 110, 14, 18, 32)
    s.center(119, 20, '@', FONT)


@picture('This day and age', 3)
def this_day_and_age_3(s):
    # A typewriter, from long ago.
    s.add('paperclip', 'happy', 'pointing', left=0)
    s.box(56, 4, 94, 20, width=1)
    for y in (8, 12, 16):
        s.line((60, y), (88, y))
    s.box(46, 28, 104, 48, width=2)
    for y in (33, 40):
        for x in range(52, 100, 8):
            s.circle(x, y, 2)
    s.text(112, 20, 'now?', BIG_FONT)


@picture('Better late than never', 2)
def better_late_2(s):
    # The phone finally rings.
    cow = s.add('cow', 'happy', 'standing', left=0)
    x = cow.right + 10
    _phone(s, x, 12, 22, 36)
    for dy in (0, 8):
        s.d.arc([x + 26 + dy // 2, 18 - dy, x + 40 + dy, 32 + dy], 300, 60, fill=RED, width=2)
    s.text(x + 28, 36, 'at last', FONT)


@picture('Better late than never', 3)
def better_late_3(s):
    # A sorry, a year late, but it counts.
    dog = s.add('dachshund', 'sad', 'begging', left=0)
    s.speech(dog.right + 4, 2, dog.right + 40, 18, (dog.right - 2, 20), 'sorry')
    props.calendar_page(s, 104, 8, 'year')
    s.tick(130, 38, 4)


@picture('Break the ice', 2)
def break_the_ice_2(s):
    # A funny question cracks the ice at a party.
    s.add('cherry', 'happy', 'swinging', left=0)
    s.polygon([(72, 24), (110, 24), (116, 50), (66, 50)], width=2)
    s.line((92, 24), (88, 34), (96, 40), (92, 50), width=2, fill=RED)
    s.speech(112, 2, 148, 18, (100, 22), '?!')


@picture('Break the ice', 3)
def break_the_ice_3(s):
    # New neighbours get a plate of cookies.
    s.add('tiger', 'happy', 'carrying', left=0)
    s.d.ellipse([60, 38, 100, 48], outline=INK, fill=PAPER, width=2)
    for x in (68, 80, 92):
        s.circle(x, 34, 5, filled=True)
    _house(s, 114, 6, 32)


@picture('Off the top of your head', 1)
def off_the_top_1(s):
    # A guess: about fifty.
    giraffe = s.add('giraffe', 'happy', 'upright', left=0)
    s.thought(giraffe.right + 14, 4, 108, 28, (giraffe.right - 4, 8), '~ 50')
    s.text(112, 34, 'guess', FONT)


@picture('Off the top of your head', 2)
def off_the_top_2(s):
    # The names will not come.
    hare = s.add('hare', 'sad', 'sitting', left=0)
    s.thought(hare.right + 12, 2, 114, 26, (hare.right - 6, 8), '? ? ?')
    s.text(60, 36, 'names', FONT)


@picture('Off the top of your head', 3)
def off_the_top_3(s):
    # A price, quickly.
    cow = s.add('cow', 'happy', 'standing', left=0)
    s.thought(cow.right + 12, 2, 122, 26, (cow.right - 8, 10), '$20?')
    s.box(106, 34, 142, 50, width=2)
    s.text(113, 36, 'price', FONT)


@picture('Head over heels in love', 1)
def head_over_heels_1(s):
    # Two cherries tumbling head over heels among hearts.
    _tilted(s, 'cherry', 'happy', 'cheek to cheek', 160, 75, 27)
    for x, y, size in ((24, 10, 7), (118, 6, 9), (34, 32, 5), (112, 32, 6)):
        _heart(s, x, y, size)


@picture('Head over heels in love', 2)
def head_over_heels_2(s):
    # In love with the one next door: the house and the hearts.
    s.add('eagle', 'wink', 'perched', left=0)
    _heart(s, 64, 10, 8)
    _heart(s, 84, 24, 5)
    _house(s, 104, 8)


@picture('Head over heels in love', 3)
def head_over_heels_3(s):
    # Falling in love at nineteen: a birthday cake and a heart.
    s.add('otter', 'surprised', 'showing the shell', left=0)
    s.box(66, 34, 110, 50, width=2)
    s.box(74, 24, 102, 34, width=2)
    for x in (80, 88, 96):
        s.line((x, 17), (x, 24), width=2)
        s.line((x, 13), (x, 15))
    s.center(88, 0, '19', BIG_FONT)
    _heart(s, 130, 18, 9)


@picture('Get your act together', 2)
def get_your_act_together_2(s):
    # Getting organised for a job: a list ticked off, a briefcase ready.
    s.add('tiger', 'brave', 'sitting', left=0)
    s.box(56, 6, 92, 48, width=2)
    for y in (14, 26, 38):
        s.tick(62, y - 1, 1)
        s.line((68, y), (86, y))
    props.briefcase(s, 108, 26)
    s.arrow((96, 36), (104, 36), width=1)


@picture('Get your act together', 3)
def get_your_act_together_3(s):
    # A team that finally works together and wins the cup.
    s.add('hare', 'happy', 'both paws up', left=0)
    s.add('dachshund', 'happy', 'wagging its tail', left=50)
    s.polygon([(110, 10), (136, 10), (132, 28), (114, 28)], width=2)
    s.line((123, 28), (123, 40), width=2)
    s.line((113, 40), (133, 40), width=3)
    s.circle(108, 17, 4, width=2)
    s.circle(138, 17, 4, width=2)
    s.line((123, 14), (123, 14), width=2, fill=RED)
    props.star(s, 123, 19, fill=RED)


@picture('The last straw', 2)
def the_last_straw_2(s):
    # The broken heater is one problem too many on a cold day.
    s.add('hare', 'sad', 'sitting', left=0)
    s.box(58, 14, 100, 46, width=2)
    for x in range(66, 96, 8):
        s.line((x, 20), (x, 40), width=3)
    s.line((64, 46), (64, 51), width=3)
    s.line((94, 46), (94, 51), width=3)
    for angle in range(0, 180, 60):
        dx, dy = round(10 * math.cos(math.radians(angle))), round(10 * math.sin(math.radians(angle)))
        s.line((124 - dx, 26 - dy), (124 + dx, 26 + dy), width=3, fill=RED)


@picture('The last straw', 3)
def the_last_straw_3(s):
    # A stack of troubles, and one more block topples it.
    s.add('tiger', 'angry', 'sitting', left=0)
    for top in (41, 31, 21):
        s.box(66, top, 98, top + 10, width=2)
    s.ground(60, 149)
    s.line((110, 6), (132, 10), width=3, fill=RED)
    s.line((132, 10), (128, 26), width=3, fill=RED)
    s.line((128, 26), (106, 22), width=3, fill=RED)
    s.line((106, 22), (110, 6), width=3, fill=RED)


@picture('Jump the gun', 2)
def jump_the_gun_2(s):
    # The results are not in yet: stop and wait.
    s.add('cherry', 'brave', 'hanging together', left=0)
    s.box(60, 16, 98, 40, width=2)
    s.line((60, 16), (79, 30), (98, 16), width=2)
    s.center(79, 32, '?', FONT)
    _no(s, 126, 28, 12)


@picture('Jump the gun', 3)
def jump_the_gun_3(s):
    # The runner started before the shot.
    s.add('chimpanzee', 'surprised', 'walking', left=30)
    s.line((26, 8), (26, 51), width=2)
    s.line((98, 24), (112, 20), width=3)
    s.spark(122, 16, 4)
    s.spark(120, 28, 3)
    s.polygon([(134, 6), (148, 10), (134, 14)], filled=True, colour=RED)
    s.line((134, 6), (134, 24), width=2)


@picture("Wouldn't be caught dead", 1)
def not_caught_dead_1(s):
    # A silly party hat that will never be worn.
    s.add('cat', 'flat', 'sitting', left=0)
    s.polygon([(96, 12), (76, 46), (116, 46)], width=2)
    s.line((86, 29), (106, 29), width=2)
    s.line((81, 38), (111, 38), width=2)
    s.circle(96, 8, 5, filled=True)
    for x, y in ((92, 22), (100, 20), (92, 43), (101, 43)):
        s.circle(x, y, 1, filled=True)
    _cross(s, 134, 18, 7)


@picture("Wouldn't be caught dead", 2)
def not_caught_dead_2(s):
    # Singing into a microphone at karaoke: never.
    s.add('deer', 'flat', 'upright', left=0)
    s.circle(68, 14, 8, filled=True)
    s.line((68, 24), (68, 46), width=3)
    s.line((56, 48), (80, 48), width=3)
    s.circle(96, 36, 3, filled=True)
    s.line((99, 36), (99, 18), width=2)
    s.line((99, 18), (106, 22), width=2)
    s.center(122, 40, 'karaoke')
    _cross(s, 132, 14, 7)


@picture("Wouldn't be caught dead", 3)
def not_caught_dead_3(s):
    # Socks with sandals: not for anything.
    s.add('tiger', 'flat', 'sitting', left=0)
    s.polygon([(70, 2), (90, 2), (90, 26), (116, 34), (116, 44), (70, 44)], width=2)
    for y in (8, 14):
        s.line((70, y), (90, y), width=3)
    s.line((70, 48), (118, 48), width=3)
    s.line((98, 30), (98, 48), width=2)
    s.line((108, 33), (108, 48), width=2)
    _cross(s, 136, 12, 7)


@picture('In the blink of an eye', 1)
def blink_1(s):
    # The holiday was gone in a blink.
    s.add('koala', 'sad', 'waving', left=0)
    _eye(s, 80, 16)
    s.arrow((98, 16), (110, 16), width=1)
    _eye(s, 126, 16, closed=True)
    s.center(103, 32, 'holiday over!', FONT)


@picture('In the blink of an eye', 2)
def blink_2(s):
    # The cat was there, and then it was gone: only a dashed outline and speed lines remain.
    s.add('cherry', 'surprised', 'hanging together', left=0)
    _dashed_arc(s, [48, 28, 78, 46], 0, 360)
    _dashed_arc(s, [70, 14, 88, 32], 0, 360)
    _dashed(s, (73, 18), (75, 8))
    _dashed(s, (75, 8), (80, 15))
    _dashed(s, (82, 15), (87, 8))
    _dashed(s, (87, 8), (86, 18))
    for y in (24, 32, 40):
        s.line((92, y), (108, y))
    _eye(s, 130, 26, closed=True)


@picture('In the blink of an eye', 3)
def blink_3(s):
    # Children grow up so fast.
    s.add('deer', 'happy', 'upright', left=0)
    s.line((56, 51), (56, 4), width=2)
    for y in range(8, 51, 8):
        s.line((56, y), (61, y))
    s.line((56, 40), (74, 40), width=2, fill=RED)
    s.line((56, 12), (74, 12), width=2, fill=RED)
    s.arrow((64, 38), (64, 14), width=1)
    _eye(s, 112, 14, closed=True)
    s.text(84, 30, 'so fast', FONT)


@picture('Sweet tooth', 1)
def sweet_tooth_1(s):
    # A slice of cake with a cherry.
    s.add('paperclip', 'happy', 'standing', left=0)
    s.polygon([(70, 44), (70, 28), (110, 24), (118, 44)], width=2)
    s.line((70, 36), (114, 34), width=2)
    s.circle(92, 22, 4, filled=True, colour=RED)
    s.line((60, 46), (128, 46), width=3)
    s.center(138, 8, 'yum', FONT)


@picture('Sweet tooth', 2)
def sweet_tooth_2(s):
    # Candy every day.
    s.add('hare', 'happy', 'sitting', left=0)
    for i, x in enumerate((58, 84)):
        s.d.ellipse([x, 24, x + 18, 38], outline=INK, fill=PAPER, width=2)
        s.polygon([(x, 31), (x - 8, 24), (x - 8, 38)], filled=True)
        s.polygon([(x + 18, 31), (x + 26, 24), (x + 26, 38)], filled=True)
    props.calendar_page(s, 118, 8, 'daily')
    s.tick(130, 38, 3)


@picture('Sweet tooth', 3)
def sweet_tooth_3(s):
    # A scoop of ice cream for dessert.
    s.add('cow', 'happy', 'standing', left=0)
    s.polygon([(76, 28), (96, 28), (86, 50)], width=2)
    s.circle(80, 24, 7, filled=True)
    s.circle(92, 24, 7, filled=True, colour=RED)
    s.circle(86, 16, 7, filled=True)
    s.box(108, 8, 144, 40, width=2)
    s.center(126, 12, 'menu', FONT)
    s.line((114, 28), (138, 28))
    s.line((114, 34), (132, 34))


@picture('Spill the beans', 2)
def spill_the_beans_2(s):
    # The present is a secret: beans spill from the jar.
    s.add('tiger', 'surprised', 'sitting', left=0)
    s.gift(60, 28, 22)
    s.polygon([(100, 8), (122, 14), (118, 30), (98, 24)], width=2)
    for x, y in ((112, 34), (122, 40), (106, 44), (130, 46), (118, 48)):
        s.d.ellipse([x - 3, y - 2, x + 3, y + 2], fill=INK)
    s.text(126, 8, 'shh!', FONT)


@picture('Spill the beans', 3)
def spill_the_beans_3(s):
    # Come on, tell me: the secret is a bubble of beans.
    chimp = s.add('chimpanzee', 'happy', 'waving', left=0)
    koala = s.add('koala', 'wink', 'hugging', right=s.width)
    s.bubble(60, 2, 100, 20, (koala.left + 8, 26))
    for x in (70, 80, 90):
        s.d.ellipse([x - 3, 8, x + 3, 14], fill=INK)


@picture('Make my day', 1)
def make_my_day_1(s):
    # A kind message arrives and the sun comes out.
    s.add('beetroot', 'happy', 'peeking out', left=0)
    s.box(62, 20, 100, 44, width=2)
    s.line((62, 20), (81, 34), (100, 20), width=2)
    _heart(s, 118, 22, 9)
    _sun(s, 124, 6, 4, colour=RED)


@picture('Make my day', 2)
def make_my_day_2(s):
    # A free coffee.
    s.add('cow', 'wink', 'standing', left=0)
    s.d.rounded_rectangle([70, 22, 100, 46], radius=4, outline=INK, fill=PAPER, width=2)
    s.circle(104, 32, 6, width=2)
    for x in (78, 86, 94):
        s.line((x, 8), (x + 2, 13), (x, 18))
    s.box(112, 10, 146, 26, width=2, colour=RED)
    s.center(129, 12, 'FREE', FONT)


@picture('Make my day', 3)
def make_my_day_3(s):
    # An old friend waves on the platform of the station.
    s.add('deer', 'happy', 'upright', left=0)
    s.add('hare', 'happy', 'paw raised', mirrored=True, left=56)
    s.box(104, 20, 146, 42, width=2)
    for x in (110, 124, 138):
        s.box(x, 24, x + 6, 32, width=1)
    s.circle(114, 44, 3, filled=True)
    s.circle(136, 44, 3, filled=True)
    s.clock(126, 8, 6, (0, -3))


@picture('Pride and joy', 1)
def pride_and_joy_1(s):
    # An old motorbike, polished and loved.
    s.add('beetroot', 'happy', 'peeking out', left=0)
    s.circle(72, 40, 9, width=3)
    s.circle(116, 40, 9, width=3)
    s.line((72, 40), (88, 24), (106, 24), (116, 40), width=3)
    s.line((88, 24), (96, 40), (72, 40), width=2)
    s.line((106, 24), (110, 16), (120, 16), width=2)
    s.spark(60, 18, 3)
    s.spark(132, 26, 3)
    _heart(s, 92, 4, 6)


@picture('Pride and joy', 2)
def pride_and_joy_2(s):
    # The pride of the family wears a medal.
    s.add('daisy', 'happy', 'standing', left=20)
    s.line((84, 6), (96, 24), width=3)
    s.line((108, 6), (96, 24), width=3)
    s.circle(96, 32, 10, filled=True, colour=RED)
    props.star(s, 96, 32, fill=PAPER)
    _heart(s, 130, 12, 8)


@picture('Pride and joy', 3)
def pride_and_joy_3(s):
    # The garden that grandma looks after: the daisy is its pride.
    s.add('daisy', 'happy', 'standing', left=0)
    for x in (70, 90, 110):
        s.line((x, 51), (x, 36), width=2)
        s.circle(x, 32, 4, width=2)
    s.ground(58, 149)
    _heart(s, 90, 6, 6)
    s.polygon([(124, 28), (140, 28), (142, 46), (122, 46)], width=2)
    s.line((124, 34), (114, 26), width=3)
    s.d.arc([134, 28, 146, 42], 270, 90, fill=INK, width=2)
    s.drop(110, 38)


@picture('Under the weather', 2)
def under_the_weather_2(s):
    # Ill, so she walks out of work early.
    s.add('chimpanzee', 'sad', 'walking', left=0)
    s.line((48, 36), (62, 36), width=3, fill=RED)
    s.line((56, 30), (63, 36), width=3, fill=RED)
    s.line((56, 42), (63, 36), width=3, fill=RED)
    s.box(70, 18, 92, 51, width=2)
    s.polygon([(92, 18), (102, 22), (102, 48), (92, 51)], width=2)
    s.box(66, 2, 96, 12, width=1)
    s.center(81, 1, 'EXIT')
    s.clock(126, 18, 11, (4, 0))
    s.center(126, 34, 'early')


@picture('Under the weather', 3)
def under_the_weather_3(s):
    # A rainy cloud that hangs over the whole week.
    s.add('koala', 'sad', 'dozing on the tree', left=0)
    for i in range(3):
        x = 66 + i * 28
        s.d.ellipse([x, 6, x + 24, 18], outline=INK, fill=PAPER, width=2)
        s.drop(x + 8, 24)
        s.drop(x + 16, 28)
    s.text(78, 38, 'all week', FONT)


@picture('Time is of the essence', 1)
def time_is_of_the_essence_1(s):
    # The letter must go today.
    eagle = s.add('eagle', 'brave', 'wings spread', left=0)
    for y in (22, 30, 38):
        s.line((eagle.right + 4, y), (eagle.right + 16, y))
    s.box(80, 20, 116, 44, width=2)
    s.line((80, 20), (98, 34), (116, 20), width=2)
    s.center(132, 6, 'today!', FONT)


@picture('Time is of the essence', 2)
def time_is_of_the_essence_2(s):
    # An ambulance races against the clock.
    s.add('cat', 'sad', 'sitting', left=0)
    props.car(s, 60, 24)
    s.line((86, 30), (86, 40), width=3, fill=RED)
    s.line((81, 35), (91, 35), width=3, fill=RED)
    s.circle(86, 18, 3, filled=True, colour=RED)
    s.clock(132, 16, 9, (0, -5))
    s.center(132, 32, 'fast!', FONT)


@picture('Time is of the essence', 3)
def time_is_of_the_essence_3(s):
    # Fire: every second counts as the sand runs out.
    s.add('chimpanzee', 'brave', 'raised fist', left=0)
    s.flame(100, 51, 22, 30, colour=RED)
    s.polygon([(124, 8), (146, 8), (135, 24)], width=2)
    s.polygon([(124, 40), (146, 40), (135, 24)], width=2)
    s.polygon([(130, 36), (140, 36), (135, 30)], filled=True)
    s.line((124, 8), (146, 8), width=3)
    s.line((124, 40), (146, 40), width=3)


@picture('Time is money', 1)
def time_is_money_1(s):
    # A clock equals a coin: be quick.
    s.add('paperclip', 'angry', 'pointing', left=0)
    s.clock(68, 24, 12, (0, -8))
    s.line((84, 22), (94, 22), width=3)
    s.line((84, 28), (94, 28), width=3)
    s.circle(112, 24, 12, width=3, colour=RED)
    s.center(112, 16, '$', BIG_FONT)
    s.text(60, 38, 'quick!', FONT)


@picture('Time is money', 2)
def time_is_money_2(s):
    # The taxi meter counts the minutes.
    s.add('dachshund', 'happy', 'sitting', left=0)
    props.car(s, 44, 26)
    s.box(104, 6, 146, 26, width=2)
    s.center(125, 8, '$12.50', FONT)
    s.clock(126, 40, 6, (0, -3))
    s.line((96, 24), (104, 20), width=1)


@picture('Time is money', 3)
def time_is_money_3(s):
    # An hourglass that lets coins run instead of sand.
    s.add('giraffe', 'brave', 'upright', left=0)
    s.polygon([(70, 6), (102, 6), (86, 26)], width=2)
    s.polygon([(70, 46), (102, 46), (86, 26)], width=2)
    s.line((66, 6), (106, 6), width=3)
    s.line((66, 46), (106, 46), width=3)
    s.circle(86, 14, 3, filled=True, colour=RED)
    s.circle(86, 30, 2, filled=True, colour=RED)
    _coin_stack(s, 86, 45, 1)
    props.briefcase(s, 116, 26)


@picture('Bide your time', 1)
def bide_your_time_1(s):
    # Waiting calmly for a better job to appear on the board.
    s.add('beetroot', 'relaxed', 'peeking out', left=0)
    s.box(62, 6, 120, 38, width=2)
    for x, y in ((68, 12), (92, 12), (68, 24), (92, 24)):
        s.box(x, y, x + 20, y + 8, width=1)
    s.center(91, 40, 'jobs', FONT)
    s.clock(136, 14, 8, (3, 0))


@picture('Bide your time', 2)
def bide_your_time_2(s):
    # Waiting for the right moment to ask the boss.
    s.add('deer', 'relaxed', 'leaning right', left=0)
    s.box(88, 8, 120, 50, width=2)
    s.circle(114, 30, 1, filled=True)
    s.center(104, 12, 'boss', FONT)
    s.text(126, 18, 'not', FONT)
    s.text(126, 30, 'yet', FONT)


@picture('Bide your time', 3)
def bide_your_time_3(s):
    # Not yet: hiding until a better offer comes.
    beet = s.add('beetroot', 'relaxed', 'peeking out', left=0)
    s.speech(beet.right + 4, 4, beet.right + 40, 20, (beet.right - 6, 24), 'not yet')
    s.box(110, 14, 144, 38, width=2)
    s.line((110, 14), (127, 28), (144, 14), width=2)
    s.center(127, 31, '$$', FONT)


@picture('Save for a rainy day', 2)
def save_for_a_rainy_day_2(s):
    # A part of the pay goes into the jar.
    s.add('hare', 'happy', 'both paws up', left=0)
    s.box(58, 20, 84, 24, filled=True)
    s.box(60, 24, 82, 50, width=2)
    s.circle(71, 38, 5, width=2)
    s.circle(102, 12, 4, width=2)
    _umbrella(s, 124, 14, 16)


@picture('Save for a rainy day', 3)
def save_for_a_rainy_day_3(s):
    # Under the umbrella, with a jar of coins, while it rains.
    s.add('cherry', 'happy', 'hanging together', left=0)
    _umbrella(s, 80, 4, 17)
    for x in (66, 78, 90):
        s.drop(x, 40)
    _coin_stack(s, 128, 50, 4)
    s.d.ellipse([112, 2, 146, 14], outline=INK, fill=PAPER, width=2)
    s.drop(122, 18)
    s.drop(134, 20)
