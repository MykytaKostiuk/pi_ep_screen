from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from pictures import PICTURE_HEIGHT, PICTURE_WIDTH, draw_picture

SCREEN_WIDTH = 250
SCREEN_HEIGHT = 122
# More blocks than this do not fit even with the smallest sensible fonts.
MAX_PHRASES_PER_SCREEN = 4

FONTS_DIR = Path(__file__).with_name('fonts')


class Renderer:
    """Draws screens, deriving the layout from the font sizes and spacings."""

    def __init__(self, config):
        """config is a config.Config, or anything with the same attributes."""
        self.phrases_per_screen = config.phrases_per_screen
        self.margin = config.vertical_margin
        self.margin_top = config.horizontal_top_margin
        self.picture_spacing = config.vertical_example_to_picture
        # Anchored to the bottom right corner: no margin or spacing moves the picture.
        self.picture_left = SCREEN_WIDTH - PICTURE_WIDTH
        self.picture_top = SCREEN_HEIGHT - PICTURE_HEIGHT
        self.phrase_font = _load_font('PixelSplitter-Bold.ttf', config.phrase_font_size)
        self.explanation_font = _load_font('Ubuntu-Regular.ttf', config.explanation_font_size)
        self.example_font = _load_font('Ubuntu-Regular.ttf', config.example_font_size)

        self.block_height = (SCREEN_HEIGHT - config.horizontal_top_margin) // config.phrases_per_screen
        # Lowest pixel of an explanation, measured from its top.
        explanation_height = self.explanation_font.getbbox('gjpqy', mode='1')[3]
        # phrase_spacing pixels below the phrase, or less if the block is too low for that.
        self.explanation_offset = min(config.phrase_font_size + config.horizontal_phrase_to_description,
                                      self.block_height - explanation_height)
        # The usage example is shown only when there is one phrase per screen.
        self.example_divider_y = (config.horizontal_top_margin + self.explanation_offset + explanation_height
                                  + config.horizontal_description_to_divider)
        self.example_top = self.example_divider_y + config.horizontal_divider_to_example
        self.example_line_height = config.example_font_size + config.horizontal_between_example_rows
        self.example_bottom = SCREEN_HEIGHT - config.horizontal_bottom_margin

        too_tall = self.explanation_offset < config.phrase_font_size
        if config.phrases_per_screen == 1:
            too_tall = (too_tall or self.example_top + self.example_line_height > self.example_bottom
                        or self.picture_top <= self.example_divider_y)
        if too_tall:
            raise ValueError('The font sizes and spacings are too large for '
                             f'phrases_per_screen = {config.phrases_per_screen}')

    def render(self, phrases):
        """Draw (phrase, explanation, example) entries as equally high blocks.

        Returns the black and red layers as 1-bit images. Phrases are red and
        bold, other text is black, and a picture may use both. The example and
        the picture are drawn only if phrases_per_screen is 1.
        """
        black = Image.new('1', (SCREEN_WIDTH, SCREEN_HEIGHT), 255)
        red = Image.new('1', (SCREEN_WIDTH, SCREEN_HEIGHT), 255)
        black_draw = ImageDraw.Draw(black)
        red_draw = ImageDraw.Draw(red)

        for index, (phrase, explanation, example) in enumerate(phrases):
            top = self.margin_top + index * self.block_height
            if index > 0:
                self._draw_divider(black_draw, top)
            self._draw_full_line(red_draw, top, phrase, self.phrase_font)
            self._draw_full_line(black_draw, top + self.explanation_offset, explanation,
                                 self.explanation_font)
            if self.phrases_per_screen == 1:
                self._draw_divider(black_draw, self.example_divider_y)
                picture = draw_picture(phrase)
                self._draw_example(black_draw, example, beside_picture=picture is not None)
                if picture:
                    for layer, part in zip((black, red), picture):
                        layer.paste(part, (self.picture_left, self.picture_top))

        return black, red

    def _draw_example(self, draw, text, beside_picture):
        """Draw text wrapped at word boundaries, flowing around the picture.

        Lines that reach down to the picture are narrowed to end left of it. If
        the text needs more lines than the screen has, the last one ends with "...".
        """
        max_lines = (self.example_bottom - self.example_top) // self.example_line_height

        def line_width(index):
            bottom = self.example_top + (index + 1) * self.example_line_height
            if beside_picture and bottom > self.picture_top:
                return self.picture_left - self.picture_spacing - self.margin
            return SCREEN_WIDTH - 2 * self.margin

        lines = []
        for word in text.split():
            candidate = f'{lines[-1]} {word}' if lines else word
            if lines and draw.textlength(candidate, font=self.example_font) <= line_width(len(lines) - 1):
                lines[-1] = candidate
            else:
                lines.append(word)

        if len(lines) > max_lines:
            # Joined with the next line so that _draw_line shortens it and adds "...".
            lines[max_lines - 1:] = [' '.join(lines[max_lines - 1:])]
        for index, line in enumerate(lines):
            y = self.example_top + index * self.example_line_height
            _draw_line(draw, y, line, self.example_font, self.margin, line_width(index))

    def _draw_full_line(self, draw, y, text, font):
        """Draw a single line that may use the whole width between the margins."""
        _draw_line(draw, y, text, font, self.margin, SCREEN_WIDTH - 2 * self.margin)

    def _draw_divider(self, draw, y):
        draw.line([(self.margin, y), (SCREEN_WIDTH - self.margin, y)], fill=0)


def _load_font(name, size):
    return ImageFont.truetype(str(FONTS_DIR / name), size)


def _draw_line(draw, y, text, font, x, max_width):
    """Draw a single line of text, shortening it if it is wider than max_width."""
    if draw.textlength(text, font=font) > max_width:
        while text and draw.textlength(text + '...', font=font) > max_width:
            text = text[:-1]
        text += '...'
    draw.text((x, y), text, font=font, fill=0)
