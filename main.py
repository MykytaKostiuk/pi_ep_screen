import logging
import random
import time

from cache import RenderCache
from config import load_config
from display import Display
from phrases import load_phrases
from renderer import Renderer

logger = logging.getLogger(__name__)


def random_order(items):
    """Yield (number in the round, item) in random order, forever.

    Each round shows every item once before any of them is shown again.
    """
    previous = None
    while True:
        order = random.sample(items, len(items))
        # A new round must not start with what is on the screen now.
        while len(order) > 1 and order[0] == previous:
            random.shuffle(order)
        yield from enumerate(order, start=1)
        previous = order[-1]


def main():
    logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)-8s %(message)s')
    config = load_config()
    logger.info('Loaded %s', config)
    phrases = load_phrases()
    logger.info('Loaded %d phrases', len(phrases))
    screens = RenderCache(Renderer(config))
    logger.info('Drawing %d screens', len(phrases))
    started = time.monotonic()
    screens.fill(phrases)
    logger.info('Drew %d screens in %.1f seconds', len(phrases), time.monotonic() - started)
    display = Display()

    try:
        for number, entry in random_order(phrases):
            logger.info('Showing phrase %d of %d: %s', number, len(phrases), entry[0])
            display.show(*screens.render(entry))
            time.sleep(config.rotation_seconds)
    except KeyboardInterrupt:
        logger.info('Exit')
    finally:
        display.close()


if __name__ == "__main__":
    main()
