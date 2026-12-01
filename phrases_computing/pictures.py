"""150x53 pictures that show what each phrase means (not its literal words).

The scenes are in the scenes package, one module per theme; they use the
characters of the characters package.

draw_picture(phrase, number) returns the picture of an example (1 to 3) as its (black, red) layers as 1-bit images,
or None if the phrase has no picture.
"""
from characters.kit import INK, RED
from scenes import canvas
from scenes import attention, choices, effort, feelings, learning, money, rest, talk, timing, trouble  # noqa: F401
# One module for each of the ten authors that drew the pictures of the examples.
from scenes import (pictures_01, pictures_02, pictures_03, pictures_04, pictures_05,  # noqa: F401
                    pictures_06, pictures_07, pictures_08, pictures_09, pictures_10)

PICTURE_WIDTH = canvas.WIDTH
PICTURE_HEIGHT = canvas.HEIGHT


def draw_picture(phrase, number=1):
    scene = canvas.draw_scene(phrase, number)
    if scene is None:
        return None
    return tuple(scene.image.point(lambda v, colour=colour: 0 if v == colour else 255, '1')
                 for colour in (INK, RED))
