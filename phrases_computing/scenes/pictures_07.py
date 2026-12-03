"""Pictures of the phrases ranked 121 to 140 in phrases.yml: one for each example, as @picture('phrase', number)."""
import math

from . import props
from .canvas import BIG_FONT, FONT, PAPER, RED, picture
from .shapes import (_back_arrow, _ball, _barn_wifi, _bunting, _cloud_1, _coin_stack, _curtain, _grapes, _hat, _heart_red, _heart_small, _hourglass, _house, _notes, _pot, _question, _rain, _ring, _sailing, _shirt, _sold, _suitcase, _sun, _ticket, _train_1, _vine, props_star)


@picture('Keep your chin up', 2)
def keep_your_chin_up_2(s):
    # Looking for a new job: help wanted on the board.
    hare = s.add('hare', 'brave', 'sitting', left=0)
    s.thought(hare.right + 6, 4, hare.right + 62, 30, (hare.right + 2, 38), 'new job!')
    props.briefcase(s, hare.right + 74, 16)
    s.spark(hare.right + 70, 12, 3)


@picture('Keep your chin up', 3)
def keep_your_chin_up_3(s):
    # Smiling in the rain while things go wrong.
    s.add('giraffe', 'brave', 'upright', left=0)
    _cloud_1(s, 66, 2, 40)
    _rain(s, 72, 18, 5, 8, 6)
    _rain(s, 76, 30, 4, 8, 6)
    s.line((60, 51), (106, 51), width=1)
    s.text(116, 6, 'oops', FONT)
    s.cross(128, 30, 5, 3)


@picture('No time like the present', 1)
def no_time_like_the_present_1(s):
    # Starting today: the calendar shows today.
    s.add('paperclip', 'happy', 'pointing', left=0)
    props.calendar_page(s, 72, 12)
    _ring(s, 85, 23, 19)
    s.arrow((120, 40), (136, 40), width=2)
    s.text(110, 8, 'today', FONT)


@picture('No time like the present', 2)
def no_time_like_the_present_2(s):
    # Why wait until Monday: Monday is crossed out.
    s.add('cat', 'wink', 'pointing', left=0)
    props.calendar_page(s, 74, 8)
    s.line((70, 4), (106, 34), width=3, fill=RED)
    s.line((70, 34), (106, 4), width=3, fill=RED)
    s.center(90, 38, 'Monday', FONT)
    s.arrow((112, 22), (130, 22), width=2)
    s.center(139, 30, 'now', FONT)


@picture('No time like the present', 3)
def no_time_like_the_present_3(s):
    # Learning to swim right away.
    s.add('otter', 'happy', 'waving', left=0)
    for y in (36, 44):
        s.line(*[(x, y + (2 if (x // 6) % 2 else -2)) for x in range(60, 150, 6)])
    s.circle(112, 24, 12, filled=True, colour=RED)
    s.circle(112, 24, 5)
    s.center(112, 0, 'learn', FONT)


@picture('Against the clock', 1)
def against_the_clock_1(s):
    # Finishing before noon: the clock almost at twelve.
    s.add('chimpanzee', 'angry', 'walking', left=0)
    s.circle(100, 26, 20, width=2)
    s.d.pieslice([80, 6, 120, 46], 270, 330, fill=RED)
    s.line((100, 26), (100, 11), width=2)
    s.line((100, 26), (110, 18), width=2)
    s.text(126, 22, '12', FONT)


@picture('Against the clock', 2)
def against_the_clock_2(s):
    # Rescuers rushing: an ambulance hurries, the hourglass runs out.
    props.car(s, 6, 24)
    s.line((32, 29), (32, 41), width=3, fill=RED)
    s.line((26, 35), (38, 35), width=3, fill=RED)
    s.box(28, 18, 36, 22, filled=True)
    for y in (30, 38, 46):
        s.line((62 + (y % 3) * 2, y), (74 + (y % 3) * 2, y))
    _hourglass(s, 116, 12)
    s.ground(0, 70, 51)


@picture('Against the clock', 3)
def against_the_clock_3(s):
    # A race with the clock to the finish line of the project.
    s.add('deer', 'brave', 'leaning right', left=12)
    for y in (16, 26, 36):
        s.line((0, y), (8, y))
    s.circle(86, 26, 14, width=2)
    s.line((86, 26), (86, 15), width=2)
    s.d.pieslice([74, 14, 98, 38], -90, -40, fill=RED)
    s.line((86, 26), (94, 31), width=2)
    s.line((128, 6), (128, 51), width=2)
    for i in range(3):
        for j in range(2):
            s.box(129 + i * 6, 6 + j * 6, 134 + i * 6, 11 + j * 6, filled=(i + j) % 2 == 0)


@picture('At the drop of a hat', 1)
def at_the_drop_of_a_hat_1(s):
    # Off to Italy in a second.
    s.add('cat', 'happy', 'carrying', left=0)
    _hat(s, 82, 14, RED)
    s.line((82, 32), (82, 38), width=2)
    s.arrow((82, 30), (82, 40), width=2)
    s.text(104, 12, 'Italy', FONT)
    s.arrow((100, 34), (140, 34), width=2)


@picture('At the drop of a hat', 2)
def at_the_drop_of_a_hat_2(s):
    # Two quarrel at once.
    s.add('chimpanzee', 'angry', 'raised fist', left=0)
    s.add('cow', 'angry', 'standing', mirrored=True, right=s.width)
    _hat(s, 75, 20, RED)
    s.arrow((75, 36), (75, 46), width=2)


@picture('At the drop of a hat', 3)
def at_the_drop_of_a_hat_3(s):
    # The dog dashes after the ball.
    s.add('dachshund', 'happy', 'wagging its tail', left=0)
    _hat(s, 74, 8, RED)
    _ball(s, 124, 30)
    s.line((100, 22), (112, 25))
    s.line((98, 30), (110, 30))
    s.line((100, 38), (112, 35))
    s.ground(60, 149)


@picture('Cost an arm and a leg', 2)
def cost_an_arm_and_a_leg_2(s):
    # Concert tickets with a huge price.
    s.add('hippo', 'surprised', 'peeking out', left=0)
    _ticket(s, 66, 22, '$400')
    _ticket(s, 82, 6, '$400')
    s.line((130, 6), (130, 40), width=3, fill=RED)
    s.circle(130, 47, 2, filled=True, colour=RED)


@picture('Cost an arm and a leg', 3)
def cost_an_arm_and_a_leg_3(s):
    # A new roof for the house, with a red roof and a big bill.
    s.polygon([(5, 22), (32, 2), (59, 22)], width=3, colour=RED)
    s.box(10, 22, 54, 51, width=2)
    s.box(28, 36, 38, 51, filled=True)
    s.line((64, 51), (64, 51))
    s.box(88, 8, 140, 44, width=2)
    s.center(114, 12, 'BILL', FONT)
    s.line((96, 28), (132, 28))
    s.center(114, 31, '$9,000', FONT)


@picture('A blessing in disguise', 2)
def a_blessing_in_disguise_2(s):
    # The train that was missed crashed: a lucky escape.
    hare = s.add('hare', 'relaxed', 'sitting', left=0)
    s.speech(hare.right + 4, 2, hare.right + 40, 18, (hare.right + 1, 22), 'phew!')
    _train_1(s, 84, 24)
    s.polygon([(124, 2), (112, 22), (136, 22)], filled=True, colour=RED)
    s.line((124, 8), (124, 15), width=2, fill=PAPER)
    s.line((124, 18), (124, 18), width=2, fill=PAPER)
    s.line((76, 47), (149, 47))


@picture('A blessing in disguise', 3)
def a_blessing_in_disguise_3(s):
    # Rain looks bad but makes the farm's plants grow.
    s.add('cow', 'happy', 'standing', left=0)
    _cloud_1(s, 62, 2, 40)
    _rain(s, 70, 18, 5, 7, 6)
    s.line((60, 51), (149, 51))
    for x in (74, 94, 114, 134):
        s.line((x, 51), (x, 40), width=2)
        s.circle(x - 3, 41, 3, filled=True)
        s.circle(x + 3, 41, 3, filled=True)
        s.circle(x, 35, 3, filled=True, colour=RED)


@picture('Here today, gone tomorrow', 1)
def here_today_gone_tomorrow_1(s):
    # Money: a stack of coins today, one coin left tomorrow.
    _coin_stack(s, 28, 38, 5)
    s.center(28, 40, 'today', FONT)
    s.arrow((54, 28), (86, 28), width=3)
    _coin_stack(s, 118, 38, 1)
    s.center(118, 40, 'tomorrow', FONT)
    s.cross(118, 22, 5, 3)


@picture('Here today, gone tomorrow', 2)
def here_today_gone_tomorrow_2(s):
    # Fashion: a trendy shirt goes out of style.
    _shirt(s, 12, 8)
    props_star(s, 27, 20)
    s.center(27, 40, 'in', FONT)
    s.arrow((58, 22), (88, 22), width=3)
    _shirt(s, 100, 8)
    s.line((94, 4), (136, 38), width=3, fill=RED)
    s.center(115, 40, 'out', FONT)


@picture('Here today, gone tomorrow', 3)
def here_today_gone_tomorrow_3(s):
    # Summer jobs: sunny today, cold winter tomorrow.
    _sun(s, 30, 22, 9, RED)
    s.center(30, 41, 'summer', FONT)
    s.arrow((60, 22), (90, 22), width=3)
    for dx, dy in ((0, 1), (1, 0), (1, 1), (1, -1)):
        s.line((118 - dx * 12, 22 - dy * 12), (118 + dx * 12, 22 + dy * 12), width=2)
    s.center(118, 41, 'winter', FONT)


@picture('Best of both worlds', 1)
def best_of_both_worlds_1(s):
    # Two days at home, three at the office: a cat in the middle.
    s.polygon([(2, 20), (16, 8), (30, 20)], width=2)
    s.box(5, 20, 27, 40, width=2)
    s.box(12, 29, 20, 40, filled=True)
    cat = s.add('cat', 'relaxed', 'sitting', left=58)
    s.box(124, 4, 148, 45, width=2)
    for y in (10, 20, 30):
        s.box(130, y, 134, y + 4, filled=True)
        s.box(138, y, 142, y + 4, filled=True)
    s.tick(36, 12)
    s.tick(104, 12)


@picture('Best of both worlds', 2)
def best_of_both_worlds_2(s):
    # The beach and the city together: an otter between waves and skyline.
    s.add('otter', 'happy', 'waving', left=48)
    for y in (40, 46):
        s.line(*[(x, y + (2 if (x // 6) % 2 else -2)) for x in range(0, 44, 6)])
    _sun(s, 22, 14, 6, RED)
    for left, top, right in ((110, 14, 124), (126, 4, 138), (140, 22, 149)):
        s.box(left, top, right, 51, width=2)
    for y in (8, 18, 28):
        s.box(130, y, 134, y + 3, filled=True)


@picture('Best of both worlds', 3)
def best_of_both_worlds_3(s):
    # A small farm with a fast internet connection.
    s.add('cow', 'happy', 'standing', left=0)
    _house(s, 66, 14, 34)
    _barn_wifi(s, 128, 28)
    s.ground(60, 149, 51)


@picture('Bite off more than you can chew', 1)
def bite_off_more_1(s):
    # Three clubs at once: a pile of club badges that is too much.
    s.add('koala', 'sad', 'hugging', left=0)
    for i, y in enumerate((38, 22, 6)):
        left = 70 + (i % 2) * 6
        s.box(left, y, left + 30, y + 14, width=2)
        s.center(left + 15, y + 1, 'club', FONT)
    s.drop(112, 8)
    s.center(128, 22, 'x3', BIG_FONT)


@picture('Bite off more than you can chew', 2)
def bite_off_more_2(s):
    # Three jobs: three briefcases stacked up on one worker.
    s.add('paperclip', 'sad', 'standing', left=0)
    props.briefcase(s, 66, 28)
    props.briefcase(s, 100, 28)
    props.briefcase(s, 83, 4)
    s.drop(56, 10)
    s.drop(140, 10)


@picture('Bite off more than you can chew', 3)
def bite_off_more_3(s):
    # Cooking for fifty: one pot against a crowd of plates.
    s.add('hare', 'surprised', 'both paws up', left=0)
    _pot(s, 62, 30, 28, 18)
    for i in range(10):
        x = 102 + (i % 5) * 9
        y = 8 + (i // 5) * 12
        s.circle(x, y, 4, width=1)
    s.text(100, 34, '50 guests', FONT)


@picture('Judge a book by its cover', 1)
def judge_a_book_1(s):
    # A plain cafe on the outside, a warm cup with a heart inside.
    s.box(6, 14, 56, 50, width=2)
    s.box(2, 8, 60, 14, filled=True)
    s.box(12, 22, 30, 36, width=1)
    s.box(36, 24, 50, 50, filled=True)
    s.arrow((70, 32), (92, 32), width=2)
    s.box(100, 26, 124, 46, width=2)
    s.line((124, 30), (130, 30), (130, 38), (124, 40), width=2)
    for x in (106, 114):
        s.line((x, 22), (x + 2, 16), (x, 10))
    _heart_small(s, 112, 30)


@picture('Judge a book by its cover', 2)
def judge_a_book_2(s):
    # A rough-looking tiger with a kind heart.
    tiger = s.add('tiger', 'angry', 'sitting', left=0)
    s.thought(tiger.right + 8, 2, tiger.right + 52, 34, (tiger.right + 2, 40))
    _heart_red(s, tiger.right + 30, 11, 8)


@picture('Judge a book by its cover', 3)
def judge_a_book_3(s):
    # A closed plain book, then the same book open with a star inside.
    s.box(10, 8, 44, 46, width=2)
    s.line((16, 8), (16, 46), width=2)
    s.center(30, 18, 'book', FONT)
    s.arrow((54, 28), (74, 28), width=2)
    s.line((84, 14), (84, 44), width=2)
    s.polygon([(84, 14), (112, 10), (112, 40), (84, 44)], width=2)
    s.polygon([(84, 14), (110, 10), (138, 14), (138, 44), (110, 40), (84, 44)], width=2)
    s.line((110, 10), (110, 40), width=2)
    props.star(s, 124, 26, RED)


@picture('The ship has sailed', 1)
def the_ship_has_sailed_1(s):
    # The house was sold to someone else.
    s.add('koala', 'sad', 'waving', left=0)
    _house(s, 68, 12, 40)
    _sold(s, 130, 6)


@picture('The ship has sailed', 2)
def the_ship_has_sailed_2(s):
    # Too late to say sorry: the ship is far away.
    daisy = s.add('daisy', 'sad', left=0)
    s.speech(daisy.right + 4, 2, daisy.right + 48, 18, (daisy.right + 1, 22), 'sorry...')
    s.line((70, 46), (149, 46))
    s.line(*[(x, 49 + (1 if (x // 6) % 2 else 0)) for x in range(70, 149, 6)])
    _sailing(s, 124, 36)


@picture('The ship has sailed', 3)
def the_ship_has_sailed_3(s):
    # Applications closed on Friday.
    s.add('otter', 'sad', 'floating with a shell', left=0)
    props.calendar_page(s, 66, 6, 'Fri')
    s.box(106, 6, 140, 46, width=2)
    for y in (14, 22, 30):
        s.line((112, y), (134, y))
    s.line((100, 2), (146, 50), width=3, fill=RED)
    s.line((100, 50), (146, 2), width=3, fill=RED)


@picture('Play it by ear', 1)
def play_it_by_ear_1(s):
    # No plan: an empty calendar and some music.
    s.add('giraffe', 'relaxed', 'leaning left', left=0)
    props.calendar_page(s, 66, 14)
    s.center(79, 24, '?', BIG_FONT)
    _notes(s, 112, 14)
    _notes(s, 128, 28)
    s.spark(110, 6, 2)


@picture('Play it by ear', 2)
def play_it_by_ear_2(s):
    # Waiting to see how I feel.
    hippo = s.add('hippo', 'relaxed', 'peeking out', left=0)
    s.thought(hippo.right + 6, 2, hippo.right + 62, 28, (hippo.right + 2, 34), 'maybe...')
    _notes(s, 112, 30)


@picture('Play it by ear', 3)
def play_it_by_ear_3(s):
    # Nothing is booked yet: a blank calendar, and a shrug.
    s.add('otter', 'flat', 'waving', left=0)
    _notes(s, 62, 14)
    _notes(s, 80, 28)
    s.box(100, 6, 140, 48, width=2)
    s.box(100, 6, 140, 14, filled=True)
    _question(s, 120, 17, 6)


@picture('Elvis has left the building', 1)
def elvis_1(s):
    # The last song has ended: only the microphone stays.
    s.circle(40, 14, 7, filled=True)
    s.line((40, 21), (40, 46), width=3)
    s.line((28, 50), (52, 50), width=3)
    _notes(s, 76, 10)
    _notes(s, 98, 22)
    s.text(76, 38, 'the end', FONT)
    s.line((70, 51), (149, 51))


@picture('Elvis has left the building', 2)
def elvis_2(s):
    # The show is finished: the curtains close on the star waving goodbye.
    s.add('chimpanzee', 'happy', 'waving', center=75)
    _curtain(s, 0, 24)
    _curtain(s, 128, 150)
    s.box(0, 0, 149, 3, filled=True, colour=RED)
    s.line((24, 51), (128, 51))


@picture('Elvis has left the building', 3)
def elvis_3(s):
    # The star slipped out through the back door.
    s.add('eagle', 'wink', 'waving a wing', left=0)
    s.box(104, 6, 140, 50, width=2)
    s.polygon([(104, 6), (92, 12), (92, 46), (104, 50)], filled=True)
    s.line((70, 28), (90, 28), width=4, fill=RED)
    s.polygon([(90, 21), (100, 28), (90, 35)], filled=True, colour=RED)
    s.center(122, 20, 'back', FONT)
    s.center(122, 31, 'door', FONT)


@picture('Hear it on the grapevine', 1)
def hear_it_on_the_grapevine_1(s):
    # A whisper along the vine: you are leaving.
    s.add('eagle', 'surprised', 'perched', left=0)
    _vine(s, 50, 150, 8)
    _grapes(s, 70, 12)
    _grapes(s, 96, 12)
    _suitcase(s, 112, 32)


@picture('Hear it on the grapevine', 2)
def hear_it_on_the_grapevine_2(s):
    # The cafe is closing: a cup with a red cross.
    s.add('hippo', 'surprised', 'peeking out', left=0)
    _vine(s, 50, 150, 8)
    _grapes(s, 72, 12)
    s.box(100, 30, 122, 48, width=2)
    s.line((122, 33), (128, 33), (128, 42), (122, 44), width=2)
    s.line((96, 26), (130, 50), width=3, fill=RED)
    s.line((96, 50), (130, 26), width=3, fill=RED)


@picture('Hear it on the grapevine', 3)
def hear_it_on_the_grapevine_3(s):
    # How did you know? A little bird of grapes told me.
    otter = s.add('otter', 'wink', 'showing the shell', left=0)
    _vine(s, 60, 150, 8)
    _grapes(s, 82, 12)
    _grapes(s, 126, 12)
    s.speech(otter.right + 6, 28, otter.right + 40, 46, (otter.right + 2, 42), 'how?')
    s.text(104, 36, 'psst!', FONT)


@picture('Turn back the hands of time', 1)
def turn_back_the_hands_of_time_1(s):
    # Wishing for the past.
    dog = s.add('otter', 'sad', 'floating with a shell', left=0)
    s.thought(dog.right + 6, 2, dog.right + 66, 44, (dog.right + 2, 36))
    s.clock(dog.right + 36, 25, 11, (-6, 5))
    _back_arrow(s, dog.right + 36, 25, 15)


@picture('Turn back the hands of time', 2)
def turn_back_the_hands_of_time_2(s):
    # If only: a big clock and an arrow going back.
    s.clock(60, 30, 18, (-9, 8))
    _back_arrow(s, 60, 30, 22)
    s.add('koala', 'sad', 'hugging', right=s.width - 1)


@picture('Turn back the hands of time', 3)
def turn_back_the_hands_of_time_3(s):
    # Back to study harder: a pile of books and a clock going back.
    s.add('deer', 'sad', 'bending down', left=0)
    for i, w in enumerate((30, 26, 22)):
        s.box(64, 44 - i * 8, 64 + w, 51 - i * 8, width=2)
    s.clock(122, 30, 14, (-7, 6))
    _back_arrow(s, 122, 30, 18)


@picture('Rain on someone\'s parade', 1)
def rain_on_parade_1(s):
    # The parade is cancelled: the bunting stands in the rain.
    _bunting(s, 2, 84, 10)
    s.line((2, 4), (2, 50), width=2)
    s.line((84, 4), (84, 50), width=2)
    _cloud_1(s, 98, 4, 44)
    _rain(s, 106, 22, 5, 8, 7)
    s.center(120, 34, 'cancelled', FONT)


@picture("Rain on someone's parade", 2)
def rain_on_parade_2(s):
    # She did not want to spoil his happy day: a rain cloud over his present.
    s.add('beetroot', 'happy', 'popping up', left=0)
    _cloud_1(s, 76, 4, 44)
    _rain(s, 88, 20, 4, 8, 7)
    s.gift(94, 34, 16)


@picture('Rain on someone\'s parade', 3)
def rain_on_parade_3(s):
    # An unwelcome cloud over a happy day.
    s.add('cherry', 'angry', 'hanging together', left=0)
    _sun(s, 66, 14, 6)
    _cloud_1(s, 90, 4, 44)
    _rain(s, 98, 22, 5, 8, 7)
    s.text(96, 36, "my day!", FONT)


@picture('Shed light on something', 1)
def shed_light_1(s):
    # The broken bridge: light shows why it fell.
    s.line((0, 30), (50, 30), width=3)
    s.line((100, 30), (149, 30), width=3)
    s.line((14, 30), (14, 50), width=2)
    s.line((36, 30), (36, 50), width=2)
    s.line((114, 30), (114, 50), width=2)
    s.line((136, 30), (136, 50), width=2)
    s.line((50, 30), (66, 44), width=3)
    s.bulb(75, 12)
    for dx, dy in ((-12, 0), (12, 0), (-9, -8), (9, -8)):
        s.line((75 + dx // 2, 12 + dy // 2), (75 + dx, 12 + dy), width=2, fill=RED)
    s.line(*[(x, 48 + (1 if (x // 6) % 2 else 0)) for x in range(52, 100, 6)])


@picture('Shed light on something', 2)
def shed_light_2(s):
    # A mystery: the magnifier over a question mark, an idea lights up.
    s.add('paperclip', 'happy', 'pointing', left=0)
    props.magnifier(s, 84, 22, 13, (17, 17))
    s.center(84, 14, '?', BIG_FONT)
    s.bulb(128, 18)
    for dx, dy in ((-12, 0), (12, 0), (0, -12), (-9, -9), (9, -9)):
        s.line((128 + dx // 2, 18 + dy // 2), (128 + dx, 18 + dy), width=2, fill=RED)


@picture('Shed light on something', 3)
def shed_light_3(s):
    # New photos throw light on an old crime.
    s.add('paperclip', 'happy', 'pointing', left=0)
    s.box(66, 8, 104, 36, width=2)
    s.polygon([(68, 34), (80, 18), (90, 28), (96, 22), (102, 34)], filled=True)
    s.circle(92, 15, 3, filled=True)
    s.bulb(126, 14)
    for dx, dy in ((-12, 0), (12, 0), (0, -12)):
        s.line((126 + dx // 2, 14 + dy // 2), (126 + dx, 14 + dy), width=2, fill=RED)
    s.arrow((118, 26), (108, 34), width=2)
    s.text(106, 40, 'old case', FONT)


@picture('Swallow your pride', 1)
def swallow_your_pride_1(s):
    # Ask for help: the red lump of pride goes down.
    eagle = s.add('eagle', 'sad', 'perched', left=0)
    s.speech(eagle.right + 4, 2, eagle.right + 44, 18, (eagle.right + 1, 22), 'help?')
    s.circle(112, 14, 7, filled=True, colour=RED)
    s.arrow((112, 26), (112, 46), width=3)


@picture('Swallow your pride', 2)
def swallow_your_pride_2(s):
    # Saying sorry: the hippo gulps the red lump of pride.
    hippo = s.add('hippo', 'sad', 'yawning', left=0)
    s.speech(hippo.right + 12, 8, hippo.right + 56, 26, (hippo.right + 2, 30), 'sorry')
    s.circle(hippo.right + 24, 40, 6, filled=True, colour=RED)
    s.arrow((hippo.right + 24, 40), (hippo.right + 12, 44), width=2)


@picture('Swallow your pride', 3)
def swallow_your_pride_3(s):
    # Asking for directions at a signpost.
    giraffe = s.add('giraffe', 'brave', 'leaning right', left=0)
    s.speech(giraffe.right + 6, 2, giraffe.right + 46, 18, (giraffe.right + 2, 12), 'where?')
    s.line((128, 6), (128, 51), width=3)
    s.polygon([(116, 10), (140, 10), (147, 16), (140, 22), (116, 22)], width=2)
    s.polygon([(140, 28), (114, 28), (107, 34), (114, 40), (140, 40)], width=2)
    s.line((120, 16), (138, 16), width=2, fill=RED)


@picture('Through thick and thin', 1)
def through_thick_and_thin_1(s):
    # A friend by your side in sun and in rain.
    s.add('daisy', 'happy', left=0)
    s.add('paperclip', 'happy', 'standing', left=40)
    _sun(s, 100, 12, 5)
    _cloud_1(s, 112, 2, 36)
    _rain(s, 120, 18, 4, 7, 6)


@picture('Through thick and thin', 2)
def through_thick_and_thin_2(s):
    # Together over the ups and downs of the road.
    s.add('cherry', 'happy', 'cheek to cheek', left=0)
    s.polygon([(70, 51), (88, 22), (100, 38), (116, 12), (146, 51)], width=2)
    s.line((116, 12), (116, 4), width=2)
    s.polygon([(116, 3), (130, 7), (116, 11)], filled=True, colour=RED)


@picture('Through thick and thin', 3)
def through_thick_and_thin_3(s):
    # A fan cheers for the team, shine or rain.
    s.add('beetroot', 'happy', 'popping up', left=0)
    s.line((70, 8), (70, 50), width=2)
    s.polygon([(70, 8), (92, 15), (70, 22)], filled=True, colour=RED)
    _ball(s, 100, 42)
    _sun(s, 120, 12, 5)


@picture('Taste of your own medicine', 1)
def taste_of_medicine_1(s):
    # The prankster is soaked by his own bucket of water.
    s.add('beetroot', 'surprised', 'popping up', left=0)
    s.polygon([(64, 6), (92, 6), (88, 22), (68, 22)], width=2)
    s.line((64, 6), (56, 2))
    for x in (68, 76, 84, 90):
        s.drop(x, 28 + (x % 5) * 3)
    s.center(120, 28, 'splash!', FONT)


@picture('Taste of your own medicine', 2)
def taste_of_medicine_2(s):
    # Now he knows how it felt: the bucket he threw comes back on him.
    s.add('cherry', 'sad', 'two feelings', left=0)
    s.polygon([(10, 0), (30, 0), (27, 10), (13, 10)], filled=True, colour=RED)
    s.add('otter', 'happy', 'waving', mirrored=True, right=s.width)
    pts = [(round(110 - i * 7.6), round(16 - 8 * i / 10 - 8 * math.sin(math.pi * i / 10))) for i in range(11)]
    s.line(*pts[:-1], width=2)
    s.arrow(pts[-2], (33, 6), width=2)


@picture('Taste of your own medicine', 3)
def taste_of_medicine_3(s):
    # The bully's own shove comes back.
    bully = s.add('chimpanzee', 'sad', 'raised fist', left=0)
    s.speech(bully.right + 4, 2, bully.right + 38, 18, (bully.right, 12), 'ouch!')
    s.add('hippo', 'angry', 'yawning', mirrored=True, right=s.width)
    s.arrow((58, 30), (98, 30), width=2)
    s.line((98, 44), (66, 44), width=4, fill=RED)
    s.polygon([(58, 44), (68, 38), (68, 50)], filled=True, colour=RED)
