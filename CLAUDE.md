# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A Raspberry Pi app that rotates through English phrases, each with a short explanation and three usage examples (one is shown, picked at random), on a Waveshare 2.13" B V4 e-paper display (250x122, black/white/red). Phrases come from a local file (no API calls); choosing the font files in the configuration and text scrolling are planned next.

## Commands

- The repo holds two separate apps, each with its own `pyproject.toml`, `uv.lock`, config and `main.py`; run `uv` inside the app's folder. `phrases_computing/` (dev machine; Pillow and PyYAML) draws the screens; `ep_screen/` (Pi; no dependencies) shows them. The only link is the SQLite file `ep_screen/screens.db`. There is no build step (`package = false`).
- Draw the screens: `cd phrases_computing && uv sync && uv run main.py`, then deploy. To preview a layout, combine the black and red layers from `renderer.Renderer(config.load_config()).render(phrases.screens(phrases.load_phrases())[0])` into a PNG.
- Run on the Pi: `uv run main.py` in `ep_screen/` (loop runs forever; Ctrl-C releases the display). It fails on a dev machine because `waveshare_epd` is missing.
- Deploy to the Pi and run: `./run_remote.sh`. It calls `copy_to_remote.sh` (which can be run alone to deploy without starting), then runs `uv run main.py` over SSH. Only `ep_screen/` is copied to the Pi (into `~/waveshare/pi_ep_screen`). It uses `ssh -t`, so Ctrl-C in a terminal reaches the app; when run without a terminal, the app can outlive the script. A leftover instance makes the next start fail with `lgpio.error: 'GPIO busy'` (check with `pgrep -af main.py` on the Pi; stop it cleanly with `pkill -INT -f "[m]ain.py"`).
- Tests: CI runs `uv sync` and `uv run python -m unittest discover` in `phrases_computing/`, but there are currently no tests in the repo.
- After changing phrases or pictures, follow `phrases_computing/VERIFICATION.md` (automatic check, then one agent review per phrase).
- `README.md` describes autostart on boot through the `ep-screen` systemd service. While that service runs, `./run_remote.sh` fails with `GPIO busy`; deploy with `./copy_to_remote.sh`, then `sudo systemctl restart ep-screen` on the Pi.

## Pi environment

The target is Raspberry Pi OS Bookworm, reached as `pizero2w`; the host and the path `~/waveshare/pi_ep_screen` are hardcoded in the deploy scripts. Dependencies are split in two:

- **Global** (`setup_pi.sh`, run on the Pi once, as a non-root user): apt packages (Python and the driver's `gpiozero`, `lgpio`, `spidev`, Pillow), SPI enablement, `uv`, and the `waveshare_epd` driver (not on PyPI), cloned at a pinned commit into `/opt/waveshare-epd` and registered with the system Python through a `.pth` file. Keep project dependency installation out of this script.
- **Project** (`copy_to_remote.sh`): wipes the non-hidden files in the remote project dir (so `.venv` survives), copies the repo, and runs `uv sync`. The venv must be created with `--system-site-packages --python /usr/bin/python3`, otherwise the driver and GPIO libraries are invisible; the script recreates it if needed.

## Architecture

Two apps in separate folders share one SQLite file, `ep_screen/screens.db`; `phrases_computing/database.py` holds the schema and writes it, `ep_screen/screens.py` reads it. Neither imports the other.

- `phrases_computing/` runs on the dev machine: `uv run main.py` in its folder (optionally with another database path). It loads the phrases (`phrases.load_phrases()` reads `resources/phrases.yml`, a list of 200 entries (the most useful phrases, in rank order) with `phrase`, `type`, `explanation` and `examples` (exactly three, all different), and returns `(phrase, explanation, examples)` tuples; the type, such as idiom or proverb, is required but not shown; an incomplete or repeated entry raises `ValueError`; the other phrases are in `resources/phrases_archive.yml`, which nothing reads), draws every example of every phrase (600 screens, about 2 seconds), and rebuilds the database from scratch (a temporary file that replaces the old one only when all screens are drawn). Tables (all `WITHOUT ROWID`; ids are UUID v4 strings, new on every rebuild): `phrases` (id, text, description), `examples` (id, phrase_id, text), `screens` (phrase_id, example_id, `black` and `red` BLOBs of exactly 4000 bytes: the panel buffers, i.e. the layer rotated 180 degrees, then 90, then `tobytes()`). The three screens of a phrase share its picture; only the example differs.
- `ep_screen/main.py` runs on the Pi and does not draw: it shuffles the phrases that have screens, shows one per screen forever, reshuffling after each round, with one of its screens picked at random each time, then sleeps `rotation_seconds`. The Pi does not draw, so after changing phrases, pictures, fonts or layout: run phrases_computing, deploy (`screens.db` goes with `ep_screen/`) and restart the app.

Everything below is in `phrases_computing/` unless it says `ep_screen/`.

- `renderer.py` is pure Pillow with no hardware access; screen size, font files and layout rules live there. `Renderer` takes the `Config` and derives the layout from the font sizes and spacings. Fonts are bundled in `resources/fonts/`: PixelSplitter-Bold (capitals only; its straight apostrophe looks like a dash, so the renderer draws the curly one) for phrases, and Ubuntu Regular for explanations and examples. The panel has no grays, so text is rendered without anti-aliasing.
- Phrases are red, and so are the cherry and beetroot characters and, in some pictures, one detail that carries the meaning (drawn with `RED` from `scenes/canvas.py`, solid or at least 2 px wide, never ticks or small text); everything else is black. The usage example is drawn below a divider, word-wrapped, flowing around a 150x53 picture of the phrase's meaning, which is anchored to the screen's bottom right corner (no margin or spacing moves it). `scenes/` draws these, one function per phrase, grouped into theme modules and registered with `@picture('exact phrase')`; every phrase needs a picture, so a new phrase needs its own function (only 62 of the 200 phrases have one so far; the others are to be drawn in a later step, and until then show no picture and let the example use the full width; a picture whose phrase left `phrases.yml` is kept with `@archived('exact phrase')` instead, which draws nothing), and a new module must be imported in `pictures.py`. `scenes/canvas.py` has the `Scene` they draw on (`add()` places a character, plus text, bubbles, shapes and `problems()` checks), and `scenes/props.py` the objects that several themes share. `pictures.draw_picture()` returns the black and red layers. Pictures show what the phrase means (its description), not the literal words of the idiom. A character is used only where its action or feeling fits the description or the example; the other pictures (about half) are built from objects and signs taken from the example. Never draw people (figures, faces or icons): use a character, adding a pose if needed (compare all existing poses pixel for pixel afterwards). All 16 characters are in use, about evenly (two to four pictures each for now; the pictures still to be drawn should even this out, favouring cow, hippo and cherry), and some pictures pair two different ones; keep that balance when adding or changing pictures, but never at the cost of the fit. A phrase wider than the screen takes two rows, moving the rest down. An explanation wider than the screen is cut with `...`, as is a phrase that needs more than two rows, or an example that needs more lines than are left: five, or four under a two-row phrase (only the first two are full width when there is a picture). Explanations have little spare width at the default size, so preview any new or longer text.
- `characters/` holds the 16 approved characters available to the pictures: hare, cat, cow, tiger, chimpanzee, giraffe, koala, otter, hippo, daisy, eagle, dachshund, deer, paperclip, cherry and beetroot. See the next section.
- `cache.py` (`RenderCache`, no longer used by any app; `cache_key()` is used by `phrases.py`) keeps both layers of each screen (each example of each phrase) in memory, keyed by the phrase and the example without spaces, so phrases, and the examples of a phrase, must differ in more than spaces. `main.py` fills it with every screen at startup, before touching the display, so a scene or layout that fails to draw stops the app at once. It is only in memory because configuration and phrases are read at startup. Do not draw on the images it returns.
- `ep_screen/display.py` is the only module that touches `waveshare_epd`, and imports it lazily. It uses `epd2in13b_V4` (the black/white `epd2in13_V3` driver is wrong for this panel). Each `show(black, red)` takes the stored buffers and does init, full refresh, then panel sleep. It takes roughly 17 seconds, which adds to `rotation_seconds` for the time between screens.
- `config.py` reads `configuration.cfg` once at startup. In `phrases_computing/`: `[layout]` has all margins and spacings in pixels (a key is named after the direction of the empty strip: `horizontal_` spaces separate things above and below and set a height, `vertical_` spaces separate left and right and set a width; each is explained by a comment in the file, and the defaults are in `LAYOUT_DEFAULTS`), `[fonts]` has `phrase_size`, `explanation_size` and `example_size`. Sizes and spacings that do not fit vertically make `Renderer` raise `ValueError` at startup. In `ep_screen/`: `[base]` has `rotation_seconds`. Deploying overwrites the file on the Pi with the local one.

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
