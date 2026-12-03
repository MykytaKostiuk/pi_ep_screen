"""Pictures of the phrases ranked 141 to 160 in phrases.yml: one for each example, as @picture('phrase', number)."""
from . import props
from .canvas import BIG_FONT, FONT, INK, PAPER, RED, picture
from .shapes import (_bang, _bars, _bolt, _bone, _book, _coin_stack, _crack, _cup_1, _curtain, _easel, _ghost, _heart, _hourglass, _house, _loaf, _no, _rock, _scale, _spider, _stairs, _sun, _trident)


@picture("Steal someone's thunder", 1)
def thunder_1(s):
    # She tells her news first; the friend's news is lost.
    cat = s.add('cat', 'happy', 'both paws up', left=0)
    s.speech(cat.right + 4, 3, cat.right + 44, 21, (cat.right + 1, 24), 'News!')
    _bolt(s, cat.right + 62, 12, 26)
    s.add('koala', 'sad', 'hugging', right=s.width)


@picture("Steal someone's thunder", 2)
def thunder_2(s):
    # It is her big day, but another grabs the bolt from her.
    daisy = s.add('daisy', 'happy', 'standing', left=0)
    props.star(s, 8, 8)
    props.star(s, daisy.right + 8, 10)
    chimp = s.add('chimpanzee', 'brave', 'walking', mirrored=True, right=s.width)
    x = (daisy.right + chimp.left) // 2 + 2
    _bolt(s, x, 14, 26)
    s.arrow((chimp.left - 2, 28), (x + 8, 28), width=1)


@picture("Steal someone's thunder", 3)
def thunder_3(s):
    # The opening act is cheered; the star waits behind the curtain.
    _curtain(s, 0, 12)
    dog = s.add('dachshund', 'happy', 'wagging its tail', left=26)
    s.spark(dog.right + 6, 10, 4)
    s.spark(dog.left - 6, 12, 3)
    _bolt(s, dog.right + 26, 6, 24)
    s.add('eagle', 'sad', 'perched', right=s.width - 8)


@picture('Penny for your thoughts', 1)
def penny_1(s):
    # One friend offers a coin; the other sits silent.
    s.add('tiger', 'happy', 'sitting', left=0)
    s.circle(66, 26, 9, filled=True, colour=RED)
    s.center(66, 36, '?', BIG_FONT)
    s.add('hippo', 'flat', 'peeking out', right=s.width)


@picture('Penny for your thoughts', 2)
def penny_2(s):
    # A worried friend, and a coin offered for the worry.
    deer = s.add('paperclip', 'happy', 'standing', left=0)
    s.speech(deer.right + 2, 4, deer.right + 28, 24, (deer.right, 24))
    s.circle(deer.right + 15, 14, 6, filled=True, colour=RED)
    giraffe = s.add('giraffe', 'sad', 'upright', right=s.width - 8)
    s.drop(giraffe.left - 6, 12)
    s.drop(giraffe.left - 12, 22)


@picture('Penny for your thoughts', 3)
def penny_3(s):
    # Anna has been silent from morning to night.
    _sun(s, 12, 10, 4)
    s.arrow((24, 10), (42, 10), width=1)
    s.moon(54, 10, 6)
    s.circle(14, 40, 7, filled=True, colour=RED)
    s.text(26, 34, 'Anna?', FONT)
    otter = s.add('otter', 'flat', 'floating with a shell', right=s.width)
    s.thought(otter.left - 36, 2, otter.left - 4, 18, (otter.left + 4, 24), '...')


@picture('Foot in the door', 1)
def foot_1(s):
    # A summer job: a boot in the gap of the door.
    s.add('koala', 'happy', 'waving', left=0)
    x = 76
    s.box(x, 3, x + 40, 51, width=2)
    s.box(x + 3, 6, x + 18, 51, filled=True)
    s.polygon([(x + 38, 6), (x + 18, 9), (x + 18, 48), (x + 38, 51)], width=2)
    s.polygon([(x + 6, 38), (x + 14, 38), (x + 14, 44), (x + 24, 45), (x + 24, 51), (x + 6, 51)],
              filled=True, colour=RED)
    _sun(s, 138, 10, 4)


@picture('Foot in the door', 2)
def foot_2(s):
    # An internship: the first step into a building.
    clip = s.add('paperclip', 'happy', 'pointing', left=0)
    x = clip.right + 30
    s.polygon([(x, 51), (x, 44), (x + 11, 44), (x + 11, 51)], filled=True, colour=RED)
    s.polygon([(x + 11, 51), (x + 11, 37), (x + 22, 37), (x + 22, 51)], filled=True)
    s.box(x + 22, 4, x + 62, 51, width=2)
    s.box(x + 34, 24, x + 50, 51, filled=True)
    s.center(x + 42, 8, 'intern', FONT)


@picture('Foot in the door', 3)
def foot_3(s):
    # Any job will do: the briefcase goes through the gap.
    chimp = s.add('chimpanzee', 'brave', 'walking', left=0)
    x = 94
    s.box(x, 3, x + 50, 51, width=2)
    s.box(x + 20, 6, x + 48, 51, filled=True)
    s.polygon([(x + 2, 6), (x + 20, 9), (x + 20, 48), (x + 2, 51)], width=2)
    props.briefcase(s, x + 14, 28)
    s.arrow((chimp.right + 8, 38), (x + 12, 38), width=2)


@picture('Leave no stone unturned', 1)
def stone_1(s):
    # The dog lifts the last rock of a row and finds a bone.
    dog = s.add('dachshund', 'happy', 'sitting', left=0)
    x = dog.right + 16
    _rock(s, x, 51)
    _rock(s, x + 30, 51)
    _rock(s, x + 60, 51, lift=14)
    _bone(s, x + 60, 48)
    s.arrow((x + 60, 12), (x + 60, 3), width=2)


@picture('Leave no stone unturned', 2)
def stone_2(s):
    # A paw print on a rock, and a sign for the lost dog.
    giraffe = s.add('giraffe', 'sad', 'bending down', left=0)
    x = giraffe.right + 16
    _rock(s, x, 51, 28, 18)
    for dx, dy in ((-6, -9), (-2, -12), (3, -12), (7, -9)):
        s.circle(x + dx, 51 + dy, 1, filled=True, colour=RED)
    s.d.ellipse([x - 4, 51 - 8, x + 4, 51 - 2], fill=RED)
    s.box(x + 24, 4, x + 78, 26, width=2)
    s.center(x + 51, 8, 'lost dog', FONT)
    s.line((x + 51, 27), (x + 51, 51), width=2)


@picture('Leave no stone unturned', 3)
def stone_3(s):
    # Under a lifted rock lies the truth.
    otter = s.add('otter', 'brave', 'showing the shell', left=0)
    x = otter.right + 20
    _rock(s, x, 51)
    _rock(s, x + 34, 51, 26, 16, lift=18)
    s.line((x + 34, 38), (x + 34, 46), width=4, fill=RED)
    s.circle(x + 34, 50, 2, filled=True, colour=RED)
    s.center(x + 34, 3, 'truth', FONT)


@picture('You live and learn', 1)
def live_learn_1(s):
    # Sandals in the snow: wrong.
    cherry = s.add('cherry', 'sad', 'hanging together', left=0)
    x = cherry.right + 30
    for sx in (x, x + 34):
        s.d.rounded_rectangle([sx, 40, sx + 26, 47], radius=3, outline=INK, fill=INK)
        s.d.arc([sx + 6, 28, sx + 20, 44], 180, 360, fill=INK, width=3)
    s.line((x - 12, 46), (x + 70, 46), width=1)
    s.line((x - 22, 51), (x + 80, 51), width=3)
    s.line((x + 10, 12), (x + 50, 38), width=3, fill=RED)
    s.line((x + 50, 12), (x + 10, 38), width=3, fill=RED)
    for d in (-20, 90):
        s.spark(x + d, 12, 3)


@picture('You live and learn', 2)
def live_learn_2(s):
    # Trust, then lost coins.
    s.add('beetroot', 'sad', 'hiding', right=s.width)
    s.arrow((60, 20), (36, 20), width=1)
    _coin_stack(s, 21, 51, 3)
    s.line((14, 8), (30, 24), width=3, fill=RED)
    s.line((30, 8), (14, 24), width=3, fill=RED)


@picture('You live and learn', 3)
def live_learn_3(s):
    # Next time the date gets checked.
    clip = s.add('paperclip', 'relaxed', 'pointing', left=0)
    props.calendar_page(s, clip.right + 24, 8, '12')
    s.line((clip.right + 22, 34), (clip.right + 52, 34), width=3, fill=RED)
    s.center(clip.right + 66, 8, 'next', FONT)
    s.center(clip.right + 66, 20, 'time', FONT)


@picture('White as a sheet', 1)
def white_1(s):
    # After a scare: pale, a red alarm, and a friend asking what happened.
    koala = s.add('koala', 'surprised', 'hugging', left=0)
    _bang(s, koala.right + 6, 18, 20)
    chimp = s.add('chimpanzee', 'surprised', 'waving', right=s.width)
    s.speech(chimp.left - 22, 2, chimp.left - 4, 20, (chimp.left - 1, 24), '?')


@picture('White as a sheet', 2)
def white_2(s):
    # The bill is far too high.
    hippo = s.add('hippo', 'surprised', 'peeking out', left=0)
    s.box(hippo.right + 12, 4, hippo.right + 46, 48, width=2)
    for y in (10, 17, 24):
        s.line((hippo.right + 17, y), (hippo.right + 40, y))
    s.line((hippo.right + 17, 36), (hippo.right + 40, 36), width=4, fill=RED)
    s.center(hippo.right + 70, 20, 'BILL', BIG_FONT)


@picture('White as a sheet', 3)
def white_3(s):
    # A spider drops: the scared one is as white as the sheet beside it.
    _ghost(s, 6, 16, 26, 34)
    _spider(s, 52, 18)
    eagle = s.add('eagle', 'surprised', 'wings spread', right=s.width)
    _bang(s, eagle.left - 10, 10, 20)


@picture('Only time will tell', 1)
def time_1(s):
    # Will the plan work? The sand runs.
    hare = s.add('hare', 'relaxed', 'sitting', left=0)
    _hourglass(s, hare.right + 40, 12, colour=RED)
    s.thought(hare.right + 66, 6, hare.right + 96, 24, (hare.right + 56, 30), '?')


@picture('Only time will tell', 2)
def time_2(s):
    # The ballots are in the box; the result comes later.
    cat = s.add('beetroot', 'relaxed', 'peeking out', left=0)
    s.box(cat.right + 14, 24, cat.right + 50, 48, width=2)
    s.line((cat.right + 22, 30), (cat.right + 42, 30), width=3)
    s.box(cat.right + 26, 6, cat.right + 38, 17, width=1)
    s.arrow((cat.right + 32, 19), (cat.right + 32, 27), width=1)
    s.center(cat.right + 32, 36, 'vote', FONT)
    s.clock(cat.right + 78, 26, 12, (5, 0))
    s.line((cat.right + 78, 26), (cat.right + 78, 16), width=2, fill=RED)


@picture('Only time will tell', 3)
def time_3(s):
    # The new coach starts; the season will show.
    deer = s.add('deer', 'relaxed', 'leaning right', left=0)
    props.calendar_page(s, deer.right + 8, 6, 'May')
    s.arrow((deer.right + 40, 17), (deer.right + 54, 17), width=1)
    props.calendar_page(s, deer.right + 58, 6, 'Oct')
    s.line((deer.right + 8, 36), (deer.right + 82, 36), width=3, fill=RED)


@picture('Making a go of it', 1)
def go_1(s):
    # A new farm: the first shoot comes up.
    cow = s.add('cow', 'happy', 'standing', left=0)
    _house(s, cow.right + 14, 12, 36)
    x = cow.right + 76
    s.line((x, 51), (x, 36), width=3, fill=RED)
    s.polygon([(x, 40), (x - 10, 33), (x - 8, 40)], filled=True, colour=RED)
    s.polygon([(x, 38), (x + 10, 30), (x + 9, 38)], filled=True, colour=RED)
    s.ground(cow.right + 60, s.width - 1)


@picture('Making a go of it', 2)
def go_2(s):
    # The bakery oven is on, the loaves come out.
    dog = s.add('cherry', 'happy', 'swinging', left=0)
    x = dog.right + 14
    s.box(x, 14, x + 36, 51, width=2)
    s.box(x + 6, 24, x + 30, 44, width=2)
    s.flame(x + 18, 43, 14, 16, colour=RED)
    s.d.rounded_rectangle([x + 50, 36, x + 80, 48], radius=5, outline=INK, fill=PAPER, width=2)
    for dx in (58, 66, 74):
        s.line((x + dx, 38), (x + dx - 3, 44))


@picture('Making a go of it', 3)
def go_3(s):
    # A small shop with a red awning and its door open.
    otter = s.add('otter', 'happy', 'waving', left=0)
    x = otter.right + 12
    s.box(x, 18, x + 60, 51, width=2)
    s.polygon([(x - 4, 6), (x + 64, 6), (x + 60, 18), (x, 18)], filled=True, colour=RED)
    s.box(x + 36, 28, x + 54, 51, width=2)
    s.box(x + 4, 26, x + 32, 40, width=2)
    s.center(x + 18, 28, 'open', FONT)


@picture('A tough nut to crack', 2)
def nut_2(s):
    # The new boss is a nut with a crack and a tag.
    koala = s.add('koala', 'sad', 'hugging', left=0)
    x = koala.right + 44
    s.circle(x, 31, 15, width=2)
    _crack(s, x, 31, 15)
    s.line((x, 16), (x + 4, 12), width=2)
    s.box(x - 16, 1, x + 16, 11)
    s.center(x, -1, 'boss', FONT)


@picture('A tough nut to crack', 3)
def nut_3(s):
    # Maths is a hard nut: the equation hangs over it.
    cow = s.add('cow', 'sad', 'head down', left=0)
    nx = s.width - 22
    s.center((cow.right + nx) // 2 + 4, 2, 'x + y = ?', BIG_FONT)
    s.circle(nx, 34, 15, width=2)
    _crack(s, nx, 34, 15)
    s.d.ellipse([nx - 11, 25, nx - 5, 30], fill=INK)


@picture('Match made in heaven', 1)
def match_1(s):
    # Cheese and apple fit together.
    s.polygon([(20, 40), (62, 40), (62, 22), (20, 36)], width=2)
    s.line((20, 36), (20, 40), width=2)
    s.circle(48, 34, 2)
    s.circle(36, 38, 1)
    s.circle(100, 34, 12, filled=True, colour=RED)
    s.line((100, 22), (100, 16), width=2)
    s.polygon([(100, 18), (108, 14), (106, 20)], filled=True)
    _heart(s, 81, 8, 5)


@picture('Match made in heaven', 2)
def match_2(s):
    # Two actors on a red carpet of stars.
    eagle = s.add('eagle', 'happy', 'waving a wing', left=4)
    dog = s.add('daisy', 'happy', 'standing', right=s.width - 4)
    _heart(s, (eagle.right + dog.left) // 2, 14, 7)
    props.star(s, 70, 40)
    props.star(s, 84, 44)


@picture('Match made in heaven', 3)
def match_3(s):
    # A calm moment with coffee and a book.
    cat = s.add('cat', 'relaxed', 'sitting', left=0)
    _cup_1(s, cat.right + 14, 30)
    _book(s, cat.right + 50, 36)
    _heart(s, cat.right + 62, 8, 6)


@picture('Make the grade', 1)
def grade_1(s):
    # Trained hard, but the bar stays out of reach.
    chimp = s.add('chimpanzee', 'sad', 'walking', left=0)
    _bars(s, chimp.right + 16, [14], 24)
    s.drop(chimp.right + 8, 12)
    s.center(chimp.right + 66, 30, 'so close', FONT)


@picture('Make the grade', 2)
def grade_2(s):
    # Five players, three of them reach the level.
    _bars(s, 30, [34, 20, 38, 16, 40], 26)
    s.center(126, 6, '3 of 5', BIG_FONT)


@picture('Make the grade', 3)
def grade_3(s):
    # Nights spent studying, then the mark is reached.
    clip = s.add('paperclip', 'happy', 'on a lined note', left=0)
    s.moon(clip.right + 14, 12, 7)
    s.spark(clip.right + 30, 8, 3)
    _bars(s, clip.right + 40, [14, 28, 40], 30)


@picture('Cash cow', 1)
def cash_1(s):
    # An old product keeps the coins coming.
    s.box(6, 28, 30, 50, width=2)
    s.line((6, 34), (30, 34))
    s.center(18, 37, 'old', FONT)
    s.arrow((36, 40), (50, 40), width=1)
    cow = s.add('cow', 'happy', 'standing', left=56)
    _coin_stack(s, cow.right + 20, 50, 4)
    s.circle(cow.right + 20, 17, 6, filled=True, colour=RED)


@picture('Cash cow', 2)
def cash_2(s):
    # The hotel's coffee shop earns the most.
    _house(s, 6, 8, 46)
    s.center(29, 24, 'hotel', FONT)
    _cup_1(s, 70, 28)
    s.arrow((100, 38), (114, 38), width=1)
    _coin_stack(s, 130, 50, 3)
    s.circle(130, 24, 7, filled=True, colour=RED)


@picture('Cash cow', 3)
def cash_3(s):
    # An old record still sells.
    hare = s.add('hare', 'happy', 'sitting', left=0)
    x = hare.right + 24
    s.circle(x, 30, 16, filled=True)
    s.circle(x, 30, 5, colour=RED, filled=True)
    s.circle(x, 30, 1)
    s.line((x + 26, 8), (x + 26, 22), width=2)
    s.circle(x + 23, 23, 3, filled=True)
    _coin_stack(s, x + 56, 50, 4)
    s.circle(x + 56, 17, 6, filled=True, colour=RED)


@picture('Go the extra mile', 2)
def mile_2(s):
    # The client waits at the finish line; she walks on past it.
    deer = s.add('deer', 'happy', 'leaning right', left=0)
    s.line((deer.right + 10, 51), (s.width - 1, 51), width=2)
    props.briefcase(s, deer.right + 18, 30)
    s.line((deer.right + 56, 20), (deer.right + 56, 51), width=2)
    s.line((deer.right + 74, 51), (deer.right + 74, 8), width=3, fill=RED)
    s.polygon([(deer.right + 74, 8), (deer.right + 90, 13), (deer.right + 74, 18)], filled=True, colour=RED)


@picture('Go the extra mile', 3)
def mile_3(s):
    # Past the milestone, on to the red flag.
    s.line((0, 51), (s.width - 1, 51), width=2)
    s.d.rounded_rectangle([14, 20, 36, 51], radius=8, outline=INK, fill=PAPER, width=2)
    s.center(25, 30, '1', BIG_FONT)
    beet = s.add('beetroot', 'brave', 'popping up', left=56)
    pole = s.width - 24
    s.line((pole, 6), (pole, 51), width=3)
    s.polygon([(pole, 6), (pole + 18, 12), (pole, 20)], filled=True, colour=RED)
    s.arrow((40, 14), (beet.left - 2, 14), width=1)


@picture("It's not rocket science", 1)
def easy_1(s):
    # Just follow the steps.
    koala = s.add('koala', 'relaxed', 'waving', left=0)
    _stairs(s, koala.right + 30, 3, 16, 9, 51)
    s.arrow((koala.right + 6, 22), (koala.right + 24, 22), width=1)


@picture("It's not rocket science", 2)
def easy_2(s):
    # A router: plug in and it works.
    daisy = s.add('daisy', 'happy', 'standing', left=0)
    x = daisy.right + 24
    s.box(x, 38, x + 40, 48, width=2)
    s.line((x + 8, 38), (x + 4, 24), width=2)
    s.line((x + 32, 38), (x + 36, 24), width=2)
    s.circle(x + 12, 43, 1, filled=True)
    for r in (8, 15):
        s.d.arc([x + 20 - r, 22 - r, x + 20 + r, 22 + r], 230, 310, fill=RED, width=3)


@picture("It's not rocket science", 3)
def easy_3(s):
    # A simple form with a few lines.
    cherry = s.add('cherry', 'relaxed', 'hanging together', left=0)
    x = cherry.right + 16
    s.box(x, 4, x + 40, 48, width=2)
    for y in (12, 22, 32):
        s.box(x + 6, y, x + 10, y + 4)
        s.line((x + 15, y + 2), (x + 34, y + 2))
    s.line((x + 54, 40), (x + 70, 24), width=4, fill=RED)


@picture('Rule of thumb', 2)
def thumb_2(s):
    # Ten coins: one is saved.
    hippo = s.add('hippo', 'happy', 'peeking out', left=0)
    for i in range(10):
        x = hippo.right + 12 + (i % 5) * 14
        y = 12 + (i // 5) * 14
        s.circle(x, y, 5, filled=(i == 0), colour=RED if i == 0 else INK)
    s.box(hippo.right + 12, 40, hippo.right + 24, 50, width=2)
    s.arrow((hippo.right + 18, 30), (hippo.right + 18, 38), width=1)


@picture('Rule of thumb', 3)
def thumb_3(s):
    # Half an hour in the oven.
    tiger = s.add('tiger', 'relaxed', 'sitting', left=0)
    x = tiger.right + 26
    s.circle(x, 31, 16, width=2)
    s.line((x, 31), (x, 41), width=2)
    s.line((x, 31), (x, 19), width=3, fill=RED)
    s.center(x, 0, '30 min', FONT)
    _loaf(s, x + 28, 38)


@picture('Back to the drawing board', 1)
def board_1(s):
    # The design is rejected and crossed out.
    deer = s.add('deer', 'sad', 'upright', left=0)
    _easel(s, deer.right + 14, 8)
    s.line((deer.right + 18, 12), (deer.right + 44, 30), width=4, fill=RED)
    s.line((deer.right + 44, 12), (deer.right + 18, 30), width=4, fill=RED)


@picture('Back to the drawing board', 2)
def board_2(s):
    # The first test failed: the flask is cracked, so the work starts over.
    s.polygon([(26, 8), (40, 8), (40, 22), (52, 46), (14, 46), (26, 22)], width=2)
    s.line((20, 38), (46, 38))
    s.line((30, 14), (36, 26), (31, 34), width=3, fill=RED)
    s.arrow((66, 28), (86, 28), width=2)
    _easel(s, 96, 12, sheet=False)


@picture('Back to the drawing board', 3)
def board_3(s):
    # Rethinking the plan: a new idea over a blank board.
    giraffe = s.add('giraffe', 'relaxed', 'leaning right', left=0)
    _easel(s, giraffe.right + 36, 22, sheet=False)
    s.bulb(giraffe.right + 53, 10)
    s.line((giraffe.right + 53, 0), (giraffe.right + 53, 4), width=1)
    s.spark(giraffe.right + 64, 8, 3)


@picture('Cold shoulder', 1)
def shoulder_1(s):
    # One turns away from the other; cold air between.
    chimp = s.add('chimpanzee', 'flat', 'walking', mirrored=True, left=0)
    beet = s.add('beetroot', 'sad', 'peeking out', right=s.width)
    x = (chimp.right + beet.left) // 2
    for dx, dy in ((1, 0), (0, 1), (1, 1), (1, -1)):
        s.line((x - dx * 9, 26 - dy * 9), (x + dx * 9, 26 + dy * 9), width=3, fill=RED)


@picture('Cold shoulder', 2)
def shoulder_2(s):
    # Two at a party, back to back, with a balloon between.
    cow = s.add('cow', 'flat', 'standing', mirrored=True, left=4)
    s.circle(cow.right + 22, 16, 8, filled=True)
    s.line((cow.right + 22, 24), (cow.right + 20, 40))
    s.add('otter', 'flat', 'floating with a shell', right=s.width - 4)


@picture('Cold shoulder', 3)
def shoulder_3(s):
    # The team chats together; she is left out behind a wall.
    cat = s.add('cat', 'happy', 'sitting', left=0)
    dog = s.add('dachshund', 'happy', 'sitting', left=cat.right + 4)
    s.box(dog.right + 8, 8, dog.right + 14, 51, filled=True)
    s.add('daisy', 'sad', 'standing', right=s.width)


@picture('Bite the bullet', 2)
def bullet_2(s):
    # Telling the boss the truth: a deep breath and a step to his door.
    s.box(88, 4, 122, 51, width=2)
    s.box(94, 10, 116, 20, width=1)
    s.center(105, 8, 'boss', FONT)
    s.circle(113, 36, 2, filled=True)
    cat = s.add('cat', 'brave', 'pointing', left=0)
    s.speech(cat.right + 4, 4, cat.right + 38, 22, (cat.right + 1, 24), 'truth')
    _bang(s, 76, 30)


@picture('Bite the bullet', 3)
def bullet_3(s):
    # A tooth pulled: the hippo opens wide.
    hippo = s.add('hippo', 'brave', 'yawning', left=0)
    x = hippo.right + 24
    s.polygon([(x, 14), (x + 6, 10), (x + 10, 13), (x + 14, 10), (x + 20, 14), (x + 18, 28), (x + 15, 42),
               (x + 11, 30), (x + 9, 30), (x + 5, 42), (x + 2, 28)], width=2)
    s.arrow((x + 40, 26), (x + 28, 26), width=1)
    s.center(x + 56, 20, 'out!', FONT)
    s.drop(x + 8, 46)
    s.circle(x + 8, 46, 2, filled=True, colour=RED)


@picture('Stick to your guns', 1)
def guns_1(s):
    # Criticism flies in, and he stands firm behind a shield.
    deer = s.add('deer', 'brave', 'upright', left=0)
    x = deer.right + 8
    s.polygon([(x, 12), (x + 14, 12), (x + 14, 30), (x + 7, 40), (x, 30)], filled=True, colour=RED)
    for y, start in ((8, 130), (26, 140), (42, 128)):
        s.arrow((start, y), (x + 40, y), width=1)


@picture('Stick to your guns', 2)
def guns_2(s):
    # A friend cheers: you're right.
    tiger = s.add('daisy', 'brave', 'standing', left=0)
    s.speech(tiger.right + 4, 4, tiger.right + 32, 24, (tiger.right + 1, 24))
    s.tick(tiger.right + 12, 15, width=2)
    dog = s.add('dachshund', 'happy', 'begging', right=s.width)
    _heart(s, dog.left - 14, 12, 5)


@picture('Stick to your guns', 3)
def guns_3(s):
    # The mayor keeps the new rule.
    eagle = s.add('eagle', 'brave', 'pointing', left=0)
    x = eagle.right + 26
    s.line((x, 14), (x, 51), width=3)
    s.circle(x, 14, 12, filled=False, width=2)
    _no(s, x, 14, 9)
    s.center(x + 36, 10, 'new', FONT)
    s.center(x + 36, 22, 'rule', FONT)


@picture("Devil's advocate", 1)
def devil_1(s):
    # What if it fails? The red fork asks the awkward question.
    cat = s.add('koala', 'wink', 'waving', left=0)
    s.speech(cat.right + 4, 2, cat.right + 58, 22, (cat.right + 1, 24), 'what if?')
    _trident(s, cat.right + 72, 12, 38)


@picture("Devil's advocate", 2)
def devil_2(s):
    # Both sides are weighed.
    _scale(s, 76, 8, tilt=3)
    _trident(s, 40, 14, 34)
    s.bulb(116, 20)
    s.add('daisy', 'happy', 'standing', right=s.width)


@picture("Devil's advocate", 3)
def devil_3(s):
    # In every meeting the same objection.
    chimp = s.add('chimpanzee', 'wink', 'waving', left=0)
    s.speech(chimp.right + 4, 4, chimp.right + 40, 22, (chimp.right + 1, 24), 'but...')
    props.calendar_page(s, chimp.right + 44, 6, 'Mon')
    _trident(s, chimp.right + 80, 14, 36)
