from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from pictures import PICTURE_HEIGHT, PICTURE_WIDTH, draw_picture

SCREEN_WIDTH = 250
SCREEN_HEIGHT = 122

FONTS_DIR = Path(__file__).with_name('resources') / 'fonts'
# The phrase font draws a straight apostrophe as a dash, but has a proper curly one.
PHRASE_APOSTROPHE = '\u2019'


class Renderer:
    """Draws screens, deriving the layout from the font sizes and spacings."""

    def __init__(self, config):
        """config is a config.Config, or anything with the same attributes."""
        self.margin = config.vertical_margin
        self.margin_top = config.horizontal_top_margin
        self.picture_spacing = config.vertical_example_to_picture
        # Anchored to the bottom right corner: no margin or spacing moves the picture.
        self.picture_left = SCREEN_WIDTH - PICTURE_WIDTH
        self.picture_top = SCREEN_HEIGHT - PICTURE_HEIGHT
        self.phrase_font = _load_font('PixelSplitter-Bold.ttf', config.phrase_font_size)
        self.explanation_font = _load_font('Ubuntu-Regular.ttf', config.explanation_font_size)
        self.example_font = _load_font('Ubuntu-Regular.ttf', config.example_font_size)

        # How far a phrase's second row, and everything under it, moves down.
        self.phrase_line_height = config.phrase_font_size + config.horizontal_phrase_to_description
        # Lowest pixel of an explanation, measured from its top.
        explanation_height = self.explanation_font.getbbox('gjpqy', mode='1')[3]
        self.explanation_top = (config.horizontal_top_margin + config.phrase_font_size
                                + config.horizontal_phrase_to_description)
        self.explanation_line_height = explanation_height + 1
        self.example_divider_y = (self.explanation_top + explanation_height
                                  + config.horizontal_description_to_divider)
        self.example_top = self.example_divider_y + config.horizontal_divider_to_example
        self.example_line_height = config.example_font_size + config.horizontal_between_example_rows
        self.example_bottom = SCREEN_HEIGHT - config.horizontal_bottom_margin

        if (self.example_top + self.example_line_height > self.example_bottom
                or self.picture_top <= self.example_divider_y):
            raise ValueError('The font sizes and spacings are too large for the screen')

    def render(self, entry):
        """Draw the screen of a (phrase, explanation, example, number) entry.

        Returns the black and red layers as 1-bit images. The phrase is red and
        bold, other text is black, and the picture may use both. A phrase wider
        than the screen takes two rows, moving the text under it down.
        """
        phrase, explanation, example, number = entry
        black = Image.new('1', (SCREEN_WIDTH, SCREEN_HEIGHT), 255)
        red = Image.new('1', (SCREEN_WIDTH, SCREEN_HEIGHT), 255)
        black_draw = ImageDraw.Draw(black)
        red_draw = ImageDraw.Draw(red)

        title = phrase.replace("'", PHRASE_APOSTROPHE)
        picture = draw_picture(phrase, number)
        rows = self._phrase_rows(red_draw, title, has_picture=picture is not None)
        for index, row in enumerate(rows):
            y = self.margin_top + index * self.phrase_line_height
            self._draw_full_line(red_draw, y, row, self.phrase_font)
        shift = (len(rows) - 1) * self.phrase_line_height
        description = self._description_rows(black_draw, explanation, shift,
                                             has_picture=picture is not None)
        for index, row in enumerate(description):
            self._draw_full_line(black_draw, self.explanation_top + shift + index * self.explanation_line_height,
                                 row, self.explanation_font)
        shift += (len(description) - 1) * self.explanation_line_height
        self._draw_divider(black_draw, self.example_divider_y + shift)
        self._draw_example(black_draw, self.example_top + shift, example,
                           beside_picture=picture is not None)
        if picture:
            for layer, part in zip((black, red), picture):
                layer.paste(part, (self.picture_left, self.picture_top))

        return black, red

    def _phrase_rows(self, draw, text, has_picture):
        """Return the phrase as one row, or as two if it is wider than the screen.

        It stays on one row, to be cut with "...", if a second one would leave no
        room for the example or would push the divider into the picture.
        """
        width = SCREEN_WIDTH - 2 * self.margin
        if draw.textlength(text, font=self.phrase_font) <= width:
            return [text]
        shift = self.phrase_line_height
        if (self.example_top + shift + self.example_line_height > self.example_bottom
                or has_picture and self.picture_top <= self.example_divider_y + shift):
            return [text]
        words = text.split()
        count = len(words) - 1
        while count > 1 and draw.textlength(' '.join(words[:count]), font=self.phrase_font) > width:
            count -= 1
        return [row for row in (' '.join(words[:count]), ' '.join(words[count:])) if row]

    def _description_rows(self, draw, text, shift, has_picture):
        """Return the explanation as one row, or as two if it is wider than the screen.

        A second row is used only if the divider still clears the picture and the
        example keeps at least two lines; otherwise the one row is cut with "...".
        """
        width = SCREEN_WIDTH - 2 * self.margin
        if draw.textlength(text, font=self.explanation_font) <= width:
            return [text]
        extra = shift + self.explanation_line_height
        if (self.example_top + extra + 2 * self.example_line_height > self.example_bottom
                or has_picture and self.picture_top <= self.example_divider_y + extra):
            return [text]
        words = text.split()
        count = len(words) - 1
        while count > 1 and draw.textlength(' '.join(words[:count]), font=self.explanation_font) > width:
            count -= 1
        return [' '.join(words[:count]), ' '.join(words[count:])]

    def _draw_example(self, draw, top, text, beside_picture):
        """Draw text from top, wrapped at word boundaries, flowing around the picture.

        Lines that reach down to the picture are narrowed to end left of it. If
        the text needs more lines than the screen has, the last one ends with "...".
        """
        max_lines = (self.example_bottom - top) // self.example_line_height

        def line_width(index):
            bottom = top + (index + 1) * self.example_line_height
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
            y = top + index * self.example_line_height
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
