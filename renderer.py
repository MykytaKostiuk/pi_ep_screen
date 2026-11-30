from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from pictures import PICTURE_HEIGHT, PICTURE_WIDTH, draw_picture

SCREEN_WIDTH = 250
SCREEN_HEIGHT = 122
# More blocks than this do not fit even with the smallest sensible fonts.
MAX_PHRASES_PER_SCREEN = 4

MARGIN = 4
FONTS_DIR = Path(__file__).with_name('fonts')
PICTURE_LEFT = SCREEN_WIDTH - MARGIN - PICTURE_WIDTH
PICTURE_TOP = SCREEN_HEIGHT - PICTURE_HEIGHT - 1


class Renderer:
    """Draws screens with the given font sizes, deriving the layout from them."""

    def __init__(self, phrases_per_screen, phrase_size, explanation_size, example_size):
        self.phrases_per_screen = phrases_per_screen
        self.phrase_font = _load_font('PixelSplitter-Bold.ttf', phrase_size)
        self.explanation_font = _load_font('Ubuntu-Regular.ttf', explanation_size)
        self.example_font = _load_font('Ubuntu-Regular.ttf', example_size)

        self.block_height = SCREEN_HEIGHT // phrases_per_screen
        # Lowest pixel of an explanation, measured from its top.
        explanation_height = self.explanation_font.getbbox('gjpqy', mode='1')[3]
        # 2 pixels below the phrase, or less if the block is too low for that.
        self.explanation_offset = min(phrase_size + 2, self.block_height - explanation_height)
        # The usage example is shown only when there is one phrase per screen.
        self.example_divider_y = self.explanation_offset + explanation_height + 3
        self.example_top = self.example_divider_y + 4
        self.example_line_height = example_size + 3

        too_tall = self.explanation_offset < phrase_size
        if phrases_per_screen == 1:
            too_tall = too_tall or self.example_top + self.example_line_height > SCREEN_HEIGHT
        if too_tall:
            raise ValueError(f'The font sizes are too large for phrases_per_screen = {phrases_per_screen}')

    def render(self, phrases):
        """Draw (phrase, explanation, example) entries as equally high blocks.

        Returns the black and red layers as 1-bit images. Phrases are red and
        bold, everything else is black. The example and the picture are drawn
        only if phrases_per_screen is 1.
        """
        black = Image.new('1', (SCREEN_WIDTH, SCREEN_HEIGHT), 255)
        red = Image.new('1', (SCREEN_WIDTH, SCREEN_HEIGHT), 255)
        black_draw = ImageDraw.Draw(black)
        red_draw = ImageDraw.Draw(red)

        for index, (phrase, explanation, example) in enumerate(phrases):
            top = index * self.block_height
            if index > 0:
                _draw_divider(black_draw, top)
            _draw_line(red_draw, top, phrase, self.phrase_font)
            _draw_line(black_draw, top + self.explanation_offset, explanation, self.explanation_font)
            if self.phrases_per_screen == 1:
                _draw_divider(black_draw, self.example_divider_y)
                picture = draw_picture(phrase)
                self._draw_example(black_draw, example, beside_picture=picture is not None)
                if picture:
                    black.paste(picture, (PICTURE_LEFT, PICTURE_TOP))

        return black, red

    def _draw_example(self, draw, text, beside_picture):
        """Draw text wrapped at word boundaries, flowing around the picture.

        Lines that reach down to the picture are narrowed to end left of it. If
        the text needs more lines than the screen has, the last one ends with "...".
        """
        max_lines = (SCREEN_HEIGHT - self.example_top) // self.example_line_height

        def line_width(index):
            bottom = self.example_top + (index + 1) * self.example_line_height
            if beside_picture and bottom > PICTURE_TOP:
                return PICTURE_LEFT - 2 * MARGIN
            return SCREEN_WIDTH - 2 * MARGIN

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
            _draw_line(draw, y, line, self.example_font, line_width(index))


def _load_font(name, size):
    return ImageFont.truetype(str(FONTS_DIR / name), size)


def _draw_divider(draw, y):
    draw.line([(MARGIN, y), (SCREEN_WIDTH - MARGIN, y)], fill=0)


def _draw_line(draw, y, text, font, max_width=SCREEN_WIDTH - 2 * MARGIN):
    """Draw a single line of text, shortening it if it is wider than max_width."""
    if draw.textlength(text, font=font) > max_width:
        while text and draw.textlength(text + '...', font=font) > max_width:
            text = text[:-1]
        text += '...'
    draw.text((MARGIN, y), text, font=font, fill=0)
