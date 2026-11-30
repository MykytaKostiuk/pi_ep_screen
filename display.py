class Display:
    """Waveshare 2.13" B V4 e-paper display (black, white and red)."""

    def __init__(self):
        # Imported here because the driver exists only on the Pi (see setup_pi.sh).
        from waveshare_epd import epd2in13b_V4

        self._driver = epd2in13b_V4
        self._epd = epd2in13b_V4.EPD()

    def show(self, black, red):
        """Fully refresh the screen, then put the panel to sleep until the next call.

        black and red are 1-bit images; dark pixels get that ink.
        """
        self._epd.init()
        self._epd.display(self._buffer(black), self._buffer(red))
        self._epd.sleep()

    def close(self):
        """Release SPI and GPIO. The last image stays on the screen."""
        self._driver.epdconfig.module_exit(cleanup=True)

    def _buffer(self, image):
        return self._epd.getbuffer(image.rotate(180))
