# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A Raspberry Pi app that rotates through English phrases, each with a short explanation and a usage example, on a Waveshare 2.13" B V4 e-paper display (250x122, black/white/red). Phrases come from a local file (no API calls); choosing the font files in the configuration and text scrolling are planned next.

## Commands

- Local setup: `uv sync` (Pillow and PyYAML are the only project dependencies). There is no build step (`package = false`).
- Run on the Pi: `uv run main.py` (loop runs forever; Ctrl-C releases the display). It fails on a dev machine because `waveshare_epd` is missing; to preview the layout there, combine the black and red layers from `renderer.Renderer(config.load_config()).render(phrases.load_phrases()[0])` into a PNG.
- Deploy to the Pi and run: `./run_remote.sh`. It calls `copy_to_remote.sh` (which can be run alone to deploy without starting), then runs `uv run main.py` over SSH. It uses `ssh -t`, so Ctrl-C in a terminal reaches the app; when run without a terminal, the app can outlive the script. A leftover instance makes the next start fail with `lgpio.error: 'GPIO busy'` (check with `pgrep -af main.py` on the Pi; stop it cleanly with `pkill -INT -f "[m]ain.py"`).
- Tests: CI runs `uv run python -m unittest discover`, but there are currently no tests in the repo.
- After changing phrases or pictures, follow `VERIFICATION.md` (automatic check, then one agent review per phrase).
- `README.md` describes autostart on boot through the `ep-screen` systemd service. While that service runs, `./run_remote.sh` fails with `GPIO busy`; deploy with `./copy_to_remote.sh`, then `sudo systemctl restart ep-screen` on the Pi.

## Pi environment

The target is Raspberry Pi OS Bookworm, reached as `pizero2w`; the host and the path `~/waveshare/pi_ep_screen` are hardcoded in the deploy scripts. Dependencies are split in two:

- **Global** (`setup_pi.sh`, run on the Pi once, as a non-root user): apt packages (Python and the driver's `gpiozero`, `lgpio`, `spidev`, Pillow), SPI enablement, `uv`, and the `waveshare_epd` driver (not on PyPI), cloned at a pinned commit into `/opt/waveshare-epd` and registered with the system Python through a `.pth` file. Keep project dependency installation out of this script.
- **Project** (`copy_to_remote.sh`): wipes the non-hidden files in the remote project dir (so `.venv` survives), copies the repo, and runs `uv sync`. The venv must be created with `--system-site-packages --python /usr/bin/python3`, otherwise the driver and GPIO libraries are invisible; the script recreates it if needed.

## Architecture

`main.py` loads the phrases at startup (`phrases.load_phrases()` reads `resources/phrases.yml`, a list of entries with `phrase`, `type`, `explanation` and `example`, and returns `(phrase, explanation, example)` tuples; the type, such as idiom or proverb, is required but not shown; an incomplete or repeated entry raises `ValueError`), shuffles them and shows them one per screen forever, reshuffling after each round: `Renderer.render()` draws a screen as separate black and red 1-bit layers, `Display.show()` pushes both, then it sleeps `rotation_seconds`.

- `renderer.py` is pure Pillow with no hardware access; screen size, font files and layout rules live there. `Renderer` takes the `Config` and derives the layout from the font sizes and spacings. Fonts are bundled in `resources/fonts/`: PixelSplitter-Bold (capitals only; its straight apostrophe looks like a dash, so the renderer draws the curly one) for phrases, and Ubuntu Regular for explanations and examples. The panel has no grays, so text is rendered without anti-aliasing.
- Phrases are red, and so are the cherry and beetroot characters and, in some pictures, one detail that carries the meaning (drawn with `RED` from `scenes/canvas.py`, solid or at least 2 px wide, never ticks or small text); everything else is black. The usage example is drawn below a divider, word-wrapped, flowing around a 150x53 picture of the phrase's meaning, which is anchored to the screen's bottom right corner (no margin or spacing moves it). `scenes/` draws these, one function per phrase, grouped into theme modules and registered with `@picture('exact phrase')`; a new phrase needs its own function or it gets no picture, and a new module must be imported in `pictures.py`. `scenes/canvas.py` has the `Scene` they draw on (`add()` places a character, plus text, bubbles, shapes and `problems()` checks), and `scenes/props.py` the objects that several themes share. `pictures.draw_picture()` returns the black and red layers. Pictures show what the phrase means (its description), not the literal words of the idiom. A character is used only where its action or feeling fits the description or the example; the other pictures (about half) are built from objects and signs taken from the example. Never draw people (figures, faces or icons): use a character, adding a pose if needed (compare all existing poses pixel for pixel afterwards). All 16 characters are in use, spread evenly (each in three or four pictures), and some pictures pair two different ones; keep that balance when adding or changing pictures, but never at the cost of the fit. A phrase or explanation wider than the screen is cut with `...`, as is an example that needs more than five lines (only the first two are full width when there is a picture). Explanations have little spare width at the default size, so preview any new or longer text.
- `characters/` holds the 16 approved characters available to the pictures: hare, cat, cow, tiger, chimpanzee, giraffe, koala, otter, hippo, daisy, eagle, dachshund, deer, paperclip, cherry and beetroot. See the next section.
- `cache.py` (`RenderCache`, which `main.py` renders through) keeps both layers of each screen in memory, keyed by the phrase without spaces, so phrases must differ in more than spaces. `main.py` fills it with every screen at startup, before touching the display, so a scene or layout that fails to draw stops the app at once. It is only in memory because configuration and phrases are read at startup. Do not draw on the images it returns.
- `display.py` is the only module that touches `waveshare_epd`, and imports it lazily. It uses `epd2in13b_V4` (the black/white `epd2in13_V3` driver is wrong for this panel). Each `show()` does init, full refresh, then panel sleep. It takes roughly 17 seconds, which adds to `rotation_seconds` for the time between screens.
- `config.py` reads `configuration.cfg` once at startup: `[base]` has `rotation_seconds`, `[layout]` has all margins and spacings in pixels (a key is named after the direction of the empty strip: `horizontal_` spaces separate things above and below and set a height, `vertical_` spaces separate left and right and set a width; each is explained by a comment in the file, and the defaults are in `LAYOUT_DEFAULTS`), `[fonts]` has `phrase_size`, `explanation_size` and `example_size`. Sizes and spacings that do not fit vertically make `Renderer` raise `ValueError` at startup. Deploying overwrites the file on the Pi with the local one.

## Characters

`characters/` is pure Pillow with no hardware access:

```python
characters.NAMES, characters.MOODS            # 16 names; the same nine moods for every character
characters.poses('cherry')                    # pose names, the normal one first
characters.draw('hare', 'sad')                # also pose=..., mirrored=True
black, red = characters.layers('cherry', 'relaxed')
```

- A picture is 53 rows high on the character's own canvas (48 to 65 px wide) with white at the sides, so crop to the ink before placing it (25 to 59 px wide). The default is a happy character in its normal pose; each pose has its own mood, which a given mood replaces.
- cherry and beetroot are black, white and red: `draw()` returns an `L` image holding only `INK`, `RED` and `PAPER` (from `kit.py`), and 1-bit black and white for the others. `layers()` works for all of them and returns two 1-bit images that never overlap.
- Each character is one module with `WIDTH`, `draw(mood, ...)` and `POSES` (`name: (mood, arguments)`), registered in `_MODULES` in `__init__.py`. A module with letters in its picture (the sleepers' "z") draws them in `add_letters(image, mood, flipped)`, which runs after mirroring so that they stay readable.
- `kit.py` has the drawing tools: `Art` and `ColorArt` draw shapes 8 times larger and reduce them, and `stamp()` places faces and other fine details pixel by pixel (`#` black, `o` white). `fruit.py` is shared by the two red characters.
- The user approved each character's look, so do not change it unless asked. There are no tests: when editing shared code, compare every mood and pose of every character before and after, pixel for pixel.
- paperclip imitates Microsoft's Office assistant; raise this before the project is published.
