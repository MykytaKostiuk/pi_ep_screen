import configparser
from dataclasses import dataclass
from pathlib import Path

from renderer import MAX_PHRASES_PER_SCREEN

CONFIG_FILE = Path(__file__).with_name('configuration.cfg')
MIN_FONT_SIZE = 6
MAX_FONT_SIZE = 30
# Limit and defaults for the [layout] settings, all in pixels.
MAX_LAYOUT_PIXELS = 20
# The phrase font has 3 blank rows above its capitals, so the top margin may be negative.
MIN_TOP_MARGIN = -3
LAYOUT_DEFAULTS = {
    'vertical_margin': 4,
    'horizontal_top_margin': 0,
    'horizontal_bottom_margin': 1,
    'horizontal_phrase_to_description': 2,
    'horizontal_description_to_divider': 3,
    'horizontal_divider_to_example': 4,
    'horizontal_between_example_rows': 3,
    'vertical_example_to_picture': 4,
}


@dataclass(frozen=True)
class Config:
    phrases_per_screen: int
    rotation_seconds: int
    phrase_font_size: int
    explanation_font_size: int
    example_font_size: int
    vertical_margin: int
    horizontal_top_margin: int
    horizontal_bottom_margin: int
    horizontal_phrase_to_description: int
    horizontal_description_to_divider: int
    horizontal_divider_to_example: int
    horizontal_between_example_rows: int
    vertical_example_to_picture: int


def load_config(path=CONFIG_FILE):
    parser = configparser.ConfigParser()
    with open(path) as file:
        parser.read_file(file)

    config = Config(
        phrases_per_screen=parser.getint('base', 'phrases_per_screen', fallback=3),
        rotation_seconds=parser.getint('base', 'rotation_seconds', fallback=30),
        phrase_font_size=parser.getint('fonts', 'phrase_size', fallback=14),
        explanation_font_size=parser.getint('fonts', 'explanation_size', fallback=13),
        example_font_size=parser.getint('fonts', 'example_size', fallback=13),
        **{name: parser.getint('layout', name, fallback=default)
           for name, default in LAYOUT_DEFAULTS.items()},
    )
    if not 1 <= config.phrases_per_screen <= MAX_PHRASES_PER_SCREEN:
        raise ValueError(f'phrases_per_screen must be from 1 to {MAX_PHRASES_PER_SCREEN}')
    if config.rotation_seconds < 1:
        raise ValueError('rotation_seconds must be at least 1')
    sizes = (config.phrase_font_size, config.explanation_font_size, config.example_font_size)
    if not all(MIN_FONT_SIZE <= size <= MAX_FONT_SIZE for size in sizes):
        raise ValueError(f'Font sizes must be from {MIN_FONT_SIZE} to {MAX_FONT_SIZE}')
    for name in LAYOUT_DEFAULTS:
        lowest = MIN_TOP_MARGIN if name == 'horizontal_top_margin' else 0
        if not lowest <= getattr(config, name) <= MAX_LAYOUT_PIXELS:
            raise ValueError(f'{name} must be from {lowest} to {MAX_LAYOUT_PIXELS}')
    return config
