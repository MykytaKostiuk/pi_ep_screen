import logging
import random
import time

from config import load_config
from display import Display
from phrases import PHRASES
from renderer import Renderer

logger = logging.getLogger(__name__)


def paginate(items, page_size):
    return [items[start:start + page_size] for start in range(0, len(items), page_size)]


def random_pages(items, page_size):
    """Yield (page number, page) in random order, forever.

    Each round shows every item once before any of them is shown again.
    """
    previous = []
    while True:
        order = random.sample(items, len(items))
        # A new round must not start with what is on the screen now.
        while len(items) >= 2 * page_size and set(order[:page_size]) & set(previous):
            random.shuffle(order)
        pages = paginate(order, page_size)
        yield from enumerate(pages, start=1)
        previous = pages[-1]


def main():
    logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)-8s %(message)s')
    config = load_config()
    logger.info('Loaded %s', config)
    renderer = Renderer(config.phrases_per_screen, config.phrase_font_size,
                        config.explanation_font_size, config.example_font_size)
    page_count = len(paginate(PHRASES, config.phrases_per_screen))
    display = Display()

    try:
        for number, page in random_pages(PHRASES, config.phrases_per_screen):
            logger.info('Showing page %d of %d: %s', number, page_count,
                        ', '.join(phrase for phrase, *_ in page))
            display.show(*renderer.render(page))
            time.sleep(config.rotation_seconds)
    except KeyboardInterrupt:
        logger.info('Exit')
    finally:
        display.close()


if __name__ == "__main__":
    main()
