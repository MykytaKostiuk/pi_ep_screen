"""Keeps rendered screens in memory, so that each phrase is drawn only once."""
import logging

logger = logging.getLogger(__name__)


def cache_key(phrase):
    """The phrase without its spaces."""
    return ''.join(phrase.split())


class RenderCache:
    """Draws screens through a Renderer, keeping the black and red layers of each.

    A screen is kept whole, under the key of its phrase, so phrases must differ in
    more than their spaces. The cache lasts as long as the app does: the phrases and
    the configuration are read only at startup, so a kept screen cannot get out of
    date. A screen with several phrases is not kept: they are combined anew in each
    round, and the cache would keep growing.
    """

    def __init__(self, renderer):
        self._renderer = renderer
        self._screens = {}

    def render(self, phrases):
        """Return the black and red layers of a page, as Renderer.render() does.

        The images may be the kept ones, so the caller must not draw on them.
        """
        if len(phrases) != 1:
            return self._renderer.render(phrases)

        key = cache_key(phrases[0][0])
        if key in self._screens:
            logger.info('Using the cached screen %s', key)
        else:
            self._screens[key] = self._renderer.render(phrases)
        return self._screens[key]
