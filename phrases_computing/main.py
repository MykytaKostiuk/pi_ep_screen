"""Run in this folder: uv run main.py [database file]

Draws all the screens of resources/phrases.yml and writes them to ../ep_screen/screens.db,
which is then deployed to the Pi, where main.py shows them. The file is built beside the
final one and replaces it only when every screen has been drawn.
"""
import logging
import sys
import time
import uuid
from pathlib import Path

import database
from config import load_config
from phrases import load_phrases
from renderer import Renderer

logger = logging.getLogger(__name__)


def panel_buffer(layer):
    """Return the 1-bit layer as the panel's buffer, the same as Display._buffer() makes."""
    return layer.rotate(180).rotate(90, expand=True).convert('1').tobytes()


def build(path, renderer, phrases):
    """Create the database at path with a screen for every example of every phrase."""
    connection = database.connect(path)
    try:
        connection.executescript(database.SCHEMA)
        count = 0
        for phrase, explanation, examples in phrases:
            phrase_id = str(uuid.uuid4())
            connection.execute('INSERT INTO phrases (id, text, description) VALUES (?, ?, ?)',
                               (phrase_id, phrase, explanation))
            for number, example in enumerate(examples, start=1):
                example_id = str(uuid.uuid4())
                connection.execute('INSERT INTO examples (id, phrase_id, text) VALUES (?, ?, ?)',
                                   (example_id, phrase_id, example))
                black, red = renderer.render((phrase, explanation, example, number))
                connection.execute(
                    'INSERT INTO screens (phrase_id, example_id, black, red) VALUES (?, ?, ?, ?)',
                    (phrase_id, example_id, panel_buffer(black), panel_buffer(red)))
                count += 1
        connection.commit()
        return count
    finally:
        connection.close()


def main():
    logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)-8s %(message)s')
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else database.DB_FILE
    phrases = load_phrases()
    logger.info('Loaded %d phrases', len(phrases))
    renderer = Renderer(load_config())
    temporary = target.with_name(target.name + '.tmp')
    temporary.unlink(missing_ok=True)
    started = time.monotonic()
    try:
        count = build(temporary, renderer, phrases)
        temporary.replace(target)
    finally:
        temporary.unlink(missing_ok=True)
    logger.info('Wrote %d screens to %s in %.1f seconds', count, target, time.monotonic() - started)


if __name__ == '__main__':
    main()
