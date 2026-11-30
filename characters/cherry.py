"""A pair of red cherries on black stems with two leaves; the stems droop or lift with the mood."""
from .fruit import KEEN, LOW, face, leaf, letters, shine
from .kit import PAPER, RED, ColorArt

WIDTH = 58
# Where the stems meet, and how far the left and right leaves reach from there.
STEMS = {'calm': ((31, 8), ((-16, -2), (16, -3))), 'low': ((31, 15), ((-14, 3), (13, 10))),
         'keen': ((31, 7), ((-15, -4.5), (14, -4.5)))}
Z_SPOTS = ((44, 12), (50, 3))


def draw(mood, other=None, swing=0, close=0):
    """mood is the left cherry's, other the right one's (the same unless given);
    swing pushes both sideways, close brings them together."""
    other = other or mood
    stance = 'calm' if other != mood else 'low' if mood in LOW else 'keen' if mood in KEEN else 'calm'
    (jx, jy), ends = STEMS[stance]
    a = ColorArt(WIDTH)
    cherries = ((15.5 + swing + close, 38 + (1.5 if mood in LOW else 0), 12.5, mood),
                (43 + swing - close, 39.5 + (1.5 if other in LOW else 0), 11.5, other))
    for x, y, radius, _ in cherries:
        top = (x, y - radius + 2)
        bend = ((top[0] + jx) / 2 + (-3 if x < jx else 3), (top[1] + jy) / 2 - 2)
        a.stroke(top, bend, (jx, jy), width=2.4)
    for across, down in ends:
        leaf(a, (jx, jy), (jx + across, max(jy + down, 3)), 4.4)
    for x, y, radius, _ in cherries:
        # two overlapping ovals make the dimple where the stem goes in
        halves = [(x + side * radius * .2, y, radius * .86, radius) for side in (-1, 1)]
        for px, py, rx, ry in halves:  # a pale edge, where one cherry meets the other
            a.oval(px, py, rx + 1.3, ry + 1.3, fill=PAPER)
        for half in halves:
            a.oval(*half)
        for px, py, rx, ry in halves:
            a.oval(px, py, rx - 1.8, ry - 1.8, fill=RED)
        shine(a, x, y, radius - 3, radius - 3, 216, 256)
    image = a.result()
    for x, y, _, own in cherries:
        face(image, round(x), round(y), own, apart=5)
    return image


def add_letters(image, mood, flipped):
    if mood == 'asleep':
        letters(image, Z_SPOTS, flipped)


# name: (mood, arguments for draw)
POSES = {
    'hanging together': ('happy', {}),
    'swinging': ('happy', {'swing': 1.5}),
    'two feelings': ('happy', {'other': 'sad'}),
    'cheek to cheek': ('relaxed', {'close': 2}),
}
