"""The approved characters for 150 x 53 pictures.

Not used by the app yet: pictures.py still draws its own 120x50 pictures.

    image = characters.draw('hare', 'sad')
    image = characters.draw('giraffe', pose='leaning left')
    black, red = characters.layers('cherry', 'relaxed')

cherry and beetroot have red in them; the others are black and white.
"""
from PIL import Image

from . import (beetroot, cat, cherry, chimpanzee, cow, dachshund, daisy, deer, eagle, giraffe, hare, hippo,
               koala, otter, paperclip, tiger)
from .kit import INK, RED

MOODS = ('happy', 'sad', 'flat', 'surprised', 'wink', 'relaxed', 'asleep', 'angry', 'brave')
_MODULES = {
    'hare': hare,
    'cat': cat,
    'cow': cow,
    'tiger': tiger,
    'chimpanzee': chimpanzee,
    'giraffe': giraffe,
    'koala': koala,
    'otter': otter,
    'hippo': hippo,
    'daisy': daisy,
    'eagle': eagle,
    'dachshund': dachshund,
    'deer': deer,
    'paperclip': paperclip,
    'cherry': cherry,
    'beetroot': beetroot,
}
NAMES = tuple(_MODULES)


def poses(name):
    """The names of a character's poses; the first one is how it normally stands or sits."""
    return tuple(_MODULES[name].POSES)


def draw(name, mood=None, pose=None, mirrored=False):
    """Draw a character, as high as a picture.

    A black and white character is a 1-bit image. A red one is an 'L' image holding
    only kit.INK, kit.RED and kit.PAPER; layers() splits it for the screen.

    The width is the character's own canvas, so it has white space at the sides:
    crop to the ink before placing it. Each pose has a mood of its own, which a
    given mood replaces; the default is a happy character in its normal pose.
    mirrored turns the character to face the other way.
    """
    module = _MODULES[name]
    pose_mood, arguments = module.POSES[pose] if pose else ('happy', {})
    mood = mood or pose_mood
    if mood not in MOODS:
        raise ValueError(f'Unknown mood: {mood}')
    image = module.draw(mood, **arguments)
    if mirrored:
        image = image.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    if hasattr(module, 'add_letters'):  # letters must not be mirrored
        module.add_letters(image, mood, mirrored)
    return image


def layers(name, mood=None, pose=None, mirrored=False):
    """The same picture as the screen takes it: (black, red), two 1-bit images.

    In each, black pixels mark where that colour goes; the two never overlap. The red
    layer of a black and white character is blank. Arguments are as for draw().
    """
    image = draw(name, mood, pose, mirrored).convert('L')
    return tuple(image.point(lambda v, colour=colour: 0 if v == colour else 255, '1') for colour in (INK, RED))
