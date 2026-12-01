"""Keeps rendered screens in memory, so that each phrase and example is drawn only once."""
import logging

logger = logging.getLogger(__name__)


def cache_key(phrase):
    """The phrase without its spaces."""
    return ''.join(phrase.split())


class RenderCache:
    """Draws screens through a Renderer, keeping the black and red layers of each.

    A screen is kept under the keys of its phrase and its example, so phrases (and the
    examples of a phrase) must differ in more than their spaces. The cache lasts as long
    as the app does: the phrases and the configuration are read only at startup, so a
    kept screen cannot get out of date.
    """

    def __init__(self, renderer):
        self._renderer = renderer
        self._screens = {}

    def fill(self, phrases):
        """Draw and keep the screen of every (phrase, explanation, example) entry."""
        for entry in phrases:
            self.render(entry)

    def render(self, entry):
        """Return the black and red layers of a screen, as Renderer.render() does.

        The images may be the kept ones, so the caller must not draw on them.
        """
        key = f'{cache_key(entry[0])}: {cache_key(entry[2])}'
        if key in self._screens:
            logger.info('Using the cached screen %s', key)
        else:
            self._screens[key] = self._renderer.render(entry)
        return self._screens[key]
