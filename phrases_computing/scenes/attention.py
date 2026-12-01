"""Pictures of the idioms about agreeing, noticing and getting things right."""
from . import props
from .canvas import BIG_FONT, INK, PAPER, RED, picture


@picture('On the same page')
def on_the_same_page(s):
    # A pair with the very same house in mind.
    s.add('cherry', 'happy', 'cheek to cheek', center=75)
    for bubble, side in ((0, -1), (109, 1)):
        s.d.rounded_rectangle([bubble, 0, bubble + 40, 27], radius=9, outline=INK, fill=PAPER)
        _house(s, bubble + 20, 3)
        # The dots that lead from the thought down to its thinker.
        inner = bubble + 40 if side < 0 else bubble
        s.circle(inner - side * 1, 32, 2)
        s.box(inner - side * 5, 36, inner - side * 5 + 1, 37, filled=True)
    s.center(19, 39, 'same')
    s.center(130, 39, 'idea')


@picture('In the same boat')
def in_the_same_boat(s):
    # Three glum faces, and the same empty pay for each of them.
    for name, middle in (('dachshund', 24), ('giraffe', 75), ('deer', 126)):
        s.add(name, 'sad', center=middle)
        s.sign(middle - 22, 37, middle + 22, 52)
        s.center(middle, 37, 'pay: $0')


@picture('See eye to eye')
def see_eye_to_eye(s):
    left = s.add('deer', 'happy', pose='leaning right', left=0)
    right = s.add('giraffe', 'happy', pose='leaning left', right=s.width)
    s.speech(46, 4, 72, 21, (left.right + 3, 26), 'Yes!')
    s.speech(77, 4, 103, 21, (right.left - 4, 26), 'Yes!')
    s.center(68, 35, 'agreed', BIG_FONT)
    s.tick(96, 44)


@picture('Keep an eye on')
def keep_an_eye_on(s):
    eagle = s.add('eagle', left=0)
    # An unbroken stare, from the eagle's eyes to the bag.
    for start in range(eagle.right - 7, 100, 8):
        part = [(x, 13 + (x - eagle.right + 8) * 15 // 60) for x in (start, start + 4)]
        s.line(*part, width=2)
    s.arrow((101, 28), (108, 30))
    _bag(s, 113, 22)
    s.line((108, 49), (149, 49))
    s.center(78, 37, 'watching')


@picture('Under your nose')
def under_your_nose(s):
    # Searching far and wide, while the keys lie right here.
    s.center(20, 0, 'keys?', BIG_FONT)
    props.magnifier(s, 18, 31, 11, (16, 19))
    s.center(18, 23, '?', BIG_FONT)
    _key(s, 48, 29)
    s.arrow((108, 29), (80, 29), width=3)
    s.center(129, 13, 'right', BIG_FONT)
    s.center(129, 29, 'here!', BIG_FONT)


@picture('Turn over a new leaf')
def turn_over_a_new_leaf(s):
    # Late before, on time from now on.
    for y, when, habit in ((5, 'before:', 'late'), (32, 'now:', 'on time')):
        s.text(8, y, when, BIG_FONT)
        s.text(68, y, habit, BIG_FONT)
    s.cross(136, 14, size=5, width=3)
    s.tick(131, 41, width=3)
    s.line((8, 26), (141, 26))


@picture('Get your act together')
def get_your_act_together(s):
    # The paperclip has the scattered notes put in order before the exams.
    s.add('paperclip', 'happy', left=0)
    for sheet in (((29, 6), (39, 2), (43, 14), (33, 18)),
                  ((47, 14), (58, 17), (55, 27), (44, 24)),
                  ((30, 24), (40, 22), (42, 33), (32, 35))):
        s.polygon(sheet, width=2)
    s.polygon(((47, 1), (58, 4), (56, 10), (45, 7)), width=2)
    for writing in (((33, 9), (37, 7)), ((34, 13), (38, 11)), ((48, 20), (53, 22)), ((33, 28), (37, 27)),
                    ((34, 31), (38, 30)), ((49, 5), (53, 6))):
        s.line(*writing)
    s.center(43, 39, 'messy')
    s.arrow((62, 20), (72, 20), width=3)
    for left in (78, 94):
        for top in (3, 20):
            _page(s, left, top)
    label = s.center(86, 39, 'tidy')
    s.tick(label.right + 2, 45)
    # A plan for the exams, with its steps ticked off.
    s.box(113, 1, 149, 51, width=2)
    s.center(131, 3, 'exams')
    for y in (23, 33, 43):
        s.line((118, y), (132, y), width=2)
        s.tick(136, y - 1)


@picture('Hit the nail on the head')
def hit_the_nail_on_the_head(s):
    # An arrow in the very middle of the target.
    for radius, colour in ((22, RED), (16, PAPER), (10, RED), (4, PAPER)):
        s.d.ellipse([38 - radius, 29 - radius, 38 + radius, 29 + radius], fill=colour, outline=INK)
    s.line((56, 3), (44, 20), width=5, fill=PAPER)
    s.arrow((57, 2), (39, 28), width=2)
    s.polygon(((52, 10), (51, 4), (56, 0), (57, 3), (63, 3), (58, 10)), filled=True)  # the feathers
    s.center(108, 10, 'exactly', BIG_FONT)
    s.center(108, 27, 'right!', BIG_FONT)


def _house(s, x, top):
    """A small house, its roof peaking at (x, top)."""
    s.box(x - 8, top + 9, x + 8, top + 22, width=2)
    s.polygon(((x - 12, top + 9), (x, top), (x + 12, top + 9)), filled=True)
    s.box(x - 2, top + 15, x + 2, top + 22, filled=True)


def _page(s, left, top):
    s.box(left, top, left + 12, top + 14, width=2)
    for y in (top + 5, top + 9):
        s.line((left + 4, y), (left + 8, y))


def _bag(s, left, top):
    s.d.arc([left + 8, top - 9, left + 22, top + 9], 180, 360, fill=INK, width=2)
    s.box(left, top, left + 30, top + 26, width=2)
    s.line((left, top + 8), (left + 30, top + 8), width=2)
    s.box(left + 12, top + 6, left + 18, top + 12, filled=True)


def _key(s, left, y):
    """A key lying flat, its ring on the left and its teeth underneath."""
    s.circle(left + 6, y, 6, width=3, colour=RED)
    s.line((left + 12, y), (left + 24, y), width=3, fill=RED)
    s.box(left + 18, y, left + 19, y + 6, filled=True, colour=RED)
    s.box(left + 23, y, left + 24, y + 6, filled=True, colour=RED)
