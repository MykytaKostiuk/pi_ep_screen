"""Pictures of the idioms about choosing, deciding, persuading and believing."""
from scenes.canvas import BIG_FONT, INK, PAPER, picture


@picture('Sit on the fence')
def sit_on_the_fence(s):
    # Shrugging halfway between the two answers.
    _signpost(s, 0, 'YES')
    _signpost(s, 117, 'NO')
    cat = s.add('cat', 'flat', 'both paws up', center=75)
    s.center((32 + cat.left) // 2 + 1, 33, '?', BIG_FONT)
    s.center((cat.right + 117) // 2, 33, '?', BIG_FONT)
    s.ground()


@picture('Up in the air')
def up_in_the_air(s):
    s.add('eagle', 'flat', 'pointing', left=0)
    # Two plans still floating, neither of them picked.
    _floating_card(s, 58, 1, 'sea?')
    _floating_card(s, 107, 15, 'hills?')
    s.text(98, 36, 'or')


@picture('Call the shots')
def call_the_shots(s):
    tiger = s.add('tiger', 'brave', 'pointing', mirrored=True, left=0)
    hare = s.add('hare', 'happy', right=s.width)
    s.speech(55, 1, 107, 18, (tiger.right - 5, 14), 'Do this!')
    s.speech(55, 31, 108, 48, (113, 36), 'Yes, boss!')


@picture('The ball is in your court')
def the_ball_is_in_your_court(s):
    dog = s.add('dachshund', 'happy', left=0)
    hare = s.add('hare', 'surprised', right=s.width)
    s.speech(44, 0, 106, 18, (dog.right - 3, 18), 'Your turn!')
    # The ball flies over to the one who has to act next.
    s.d.arc([46, 25, 98, 69], 200, 292, fill=INK, width=2)
    s.arrow((79, 26), (90, 33))
    _ball(s, hare.left - 10, 43)
    s.ground()


@picture("Twist someone's arm")
def twist_someones_arm(s):
    koala = s.add('koala', 'happy', 'waving', mirrored=True, left=0)
    dog = s.add('dachshund', 'flat', right=s.width)
    s.speech(65, 1, 106, 18, (koala.right + 3, 15), 'Please!')
    # A refusal that turns into a yes.
    s.speech(51, 38, 102, 52, (dog.left - 3, 47))
    s.center(77, 38, 'No... OK!')


@picture('With a grain of salt')
def with_a_grain_of_salt(s):
    dog = s.add('dachshund', 'happy', 'wagging its tail', left=0)
    hare = s.add('hare', 'flat', right=s.width)
    s.speech(51, 1, 104, 18, (dog.right - 4, 14), 'I can fly!')
    s.thought(50, 23, 96, 51, (hare.left + 1, 32))
    s.center(74, 25, 'hmm,')
    s.center(74, 37, 'maybe')


@picture('Beat around the bush')
def beat_around_the_bush(s):
    deer = s.add('deer', 'sad', left=0)
    s.speech(46, 3, 84, 36, (deer.right + 1, 31))
    s.center(65, 6, 'um...')
    s.center(65, 20, 'well...')
    # The talk circles round the point without ever reaching it.
    s.box(105, 19, 138, 36, width=2)
    s.center(122, 20, 'point')
    loop = [94, 4, 149, 50]
    for start in range(300, 600, 30):
        s.d.arc(loop, start, start + 18, fill=INK, width=2)
    s.d.arc(loop, 240, 262, fill=INK, width=2)
    s.arrow((120, 5), (129, 5))


def _signpost(s, left, answer):
    s.line((left + 16, 20), (left + 16, s.height - 1), width=3)
    s.box(left, 5, left + 32, 24, width=2)
    s.center(left + 17, 7, answer, BIG_FONT)


def _floating_card(s, left, top, plan):
    """A sheet floating in the air above a small cloud."""
    s.polygon([(left, top + 3), (left + 39, top), (left + 41, top + 17), (left + 2, top + 20)])
    s.center(left + 21, top + 3, plan)
    _cloud(s, left + 7, top + 25)


def _cloud(s, left, top):
    puffs = ((0, 4, 10, 11), (5, 0, 18, 11), (14, 3, 26, 11))
    for x0, y0, x1, y1 in puffs:
        s.d.ellipse([left + x0, top + y0, left + x1, top + y1], outline=INK, width=1)
    # Hide the outlines inside the cloud.
    for x0, y0, x1, y1 in puffs:
        s.d.ellipse([left + x0 + 1, top + y0 + 1, left + x1 - 1, top + y1 - 1], fill=PAPER)


def _ball(s, x, y):
    s.circle(x, y, 7, width=2)
    s.d.arc([x - 12, y - 6, x - 2, y + 6], 300, 60, fill=INK)
    s.d.arc([x + 2, y - 6, x + 12, y + 6], 120, 240, fill=INK)
