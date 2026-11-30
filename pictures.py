"""150x53 pictures that show what each phrase means (not its literal words).

The scenes are in the scenes package, one module per theme; they use the
characters of the characters package.

draw_picture(phrase) returns the picture's (black, red) layers as 1-bit images,
or None if the phrase has no picture.
"""
from characters.kit import INK, RED
from scenes import canvas
from scenes import attention, choices, effort, feelings, learning, money, rest, talk, timing, trouble  # noqa: F401

PICTURE_WIDTH = canvas.WIDTH
PICTURE_HEIGHT = canvas.HEIGHT


def draw_picture(phrase):
    scene = canvas.draw_scene(phrase)
    if scene is None:
        return None
    return tuple(scene.image.point(lambda v, colour=colour: 0 if v == colour else 255, '1')
                 for colour in (INK, RED))
