"""Pictures of the idioms about agreeing, noticing and getting things right."""
from .canvas import BIG_FONT, INK, PAPER, picture


@picture('On the same page')
def on_the_same_page(s):
    # Each cherry of the pair has the very same house in mind.
    cherry = s.add('cherry', 'relaxed', pose='cheek to cheek', center=75)
    for left, edge, side in ((1, cherry.left - 1, 1), (109, cherry.right, -1)):
        near = left + 40 if side > 0 else left
        s.thought(left, 1, left + 40, 34, (edge - side, 38))
        _house(s, near - side * 20, 7)
    s.center(22, 39, 'same')
    s.center(129, 39, 'idea')


@picture('In the same boat')
def in_the_same_boat(s):
    beetroot = s.add('beetroot', 'sad', left=0)
    dog = s.add('dachshund', 'sad', right=s.width)
    s.speech(63, 3, 108, 20, (beetroot.right - 3, 24), 'Unpaid!')
    s.speech(60, 29, 104, 46, (dog.left - 3, 37), 'Me too!')


@picture('See eye to eye')
def see_eye_to_eye(s):
    left = s.add('deer', 'happy', pose='leaning right', left=0)
    right = s.add('deer', 'happy', pose='leaning left', right=s.width)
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
    cherry = s.add('cherry', 'sad', left=0)
    s.speech(62, 1, 103, 18, (cherry.right - 5, 21), 'Keys?')
    # The keys lie right beside the one looking for them.
    _key(s, cherry.right + 3, 40)
    s.arrow((111, 40), (87, 40))
    s.center(131, 22, 'right', BIG_FONT)
    s.center(131, 37, 'here!', BIG_FONT)


@picture('Turn over a new leaf')
def turn_over_a_new_leaf(s):
    # The same daisy, grumpy before and kind afterwards.
    s.add('daisy', 'angry', left=0)
    s.add('daisy', 'relaxed', right=s.width)
    s.center(75, 6, 'behave', BIG_FONT)
    s.arrow((57, 26), (93, 26), width=3)
    s.center(75, 33, 'better', BIG_FONT)


@picture('Get your act together')
def get_your_act_together(s):
    for sheet in (((1, 6), (13, 2), (18, 15), (6, 19)),
                  ((21, 14), (35, 17), (32, 27), (18, 24)),
                  ((2, 24), (15, 22), (17, 33), (4, 35))):
        s.polygon(sheet, width=2)
    s.polygon(((23, 1), (36, 4), (34, 10), (21, 7)), width=2)
    for writing in (((7, 9), (12, 7)), ((8, 13), (13, 11)), ((23, 20), (30, 22)), ((6, 28), (12, 27)),
                    ((7, 31), (13, 30)), ((26, 5), (31, 6))):
        s.line(*writing)
    s.center(19, 39, 'messy')
    s.arrow((42, 20), (56, 20), width=3)
    for left in (62, 78):
        for top in (3, 20):
            _page(s, left, top)
    label = s.center(72, 39, 'tidy')
    s.tick(label.right + 4, 45)
    s.add('paperclip', 'happy', pose='pointing', mirrored=True, right=s.width - 8)


@picture('Hit the nail on the head')
def hit_the_nail_on_the_head(s):
    s.add('cow', 'wink', left=0)
    # An arrow in the very middle of the target.
    for radius in (19, 12, 5):
        s.circle(80, 31, radius, width=2)
    s.circle(80, 31, 2, filled=True)
    s.line((96, 6), (86, 22), width=5, fill=PAPER)
    s.arrow((97, 5), (81, 30), width=2)
    s.polygon(((92, 13), (91, 6), (96, 1), (97, 5), (102, 5), (98, 12)), filled=True)  # the feathers
    s.center(126, 12, 'exactly', BIG_FONT)
    s.center(126, 28, 'right!', BIG_FONT)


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
    s.circle(left + 6, y, 6, width=3)
    s.line((left + 12, y), (left + 24, y), width=3)
    s.box(left + 18, y, left + 19, y + 6, filled=True)
    s.box(left + 23, y, left + 24, y + 6, filled=True)
