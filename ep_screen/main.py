import logging
import random
import time

import screens
from config import load_config
from display import Display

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
    # The screens are drawn beforehand by phrases_computing.
    connection = screens.connect()
    phrase_ids = screens.phrase_ids(connection)
    if not phrase_ids:
        raise SystemExit(f'No screens in {screens.DB_FILE}: run phrases_computing and deploy')
    logger.info('Found screens for %d phrases', len(phrase_ids))
    display = Display()

    try:
        for number, phrase_id in random_order(phrase_ids):
            phrase, example, black, red = screens.random_screen(connection, phrase_id)
            logger.info('Showing phrase %d of %d: %s (%s)', number, len(phrase_ids), phrase, example)
            display.show(black, red)
            time.sleep(config.rotation_seconds)
    except KeyboardInterrupt:
        logger.info('Exit')
    finally:
        display.close()
        connection.close()


if __name__ == "__main__":
    main()
