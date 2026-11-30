# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A Raspberry Pi app that rotates through English phrases, each with a short explanation and a usage example, on a Waveshare 2.13" B V4 e-paper display (250x122, black/white/red). Phrases are hardcoded for now (no API calls); choosing the font files in the configuration and text scrolling are planned next.

## Commands

- Local setup: `uv sync` (Pillow is the only project dependency). There is no build step (`package = false`).
- Run on the Pi: `uv run main.py` (loop runs forever; Ctrl-C releases the display). It fails on a dev machine because `waveshare_epd` is missing; to preview the layout there, combine the black and red layers from `renderer.Renderer(...).render()` into a PNG.
- Deploy to the Pi and run: `./run_remote.sh`. It calls `copy_to_remote.sh` (which can be run alone to deploy without starting), then runs `uv run main.py` over SSH. It uses `ssh -t`, so Ctrl-C in a terminal reaches the app; when run without a terminal, the app can outlive the script. A leftover instance makes the next start fail with `lgpio.error: 'GPIO busy'` (check with `pgrep -af main.py` on the Pi; stop it cleanly with `pkill -INT -f "[m]ain.py"`).
- Tests: CI runs `uv run python -m unittest discover`, but there are currently no tests in the repo.
- After changing phrases or pictures, follow `VERIFICATION.md` (automatic check, then one agent review per phrase).
- `README.md` describes autostart on boot through the `ep-screen` systemd service. While that service runs, `./run_remote.sh` fails with `GPIO busy`; deploy with `./copy_to_remote.sh`, then `sudo systemctl restart ep-screen` on the Pi.

## Pi environment

The target is Raspberry Pi OS Bookworm, reached as `pizero2w`; the host and the path `~/waveshare/pi_ep_screen` are hardcoded in the deploy scripts. Dependencies are split in two:

- **Global** (`setup_pi.sh`, run on the Pi once, as a non-root user): apt packages (Python and the driver's `gpiozero`, `lgpio`, `spidev`, Pillow), SPI enablement, `uv`, and the `waveshare_epd` driver (not on PyPI), cloned at a pinned commit into `/opt/waveshare-epd` and registered with the system Python through a `.pth` file. Keep project dependency installation out of this script.
- **Project** (`copy_to_remote.sh`): wipes the non-hidden files in the remote project dir (so `.venv` survives), copies the repo, and runs `uv sync`. The venv must be created with `--system-site-packages --python /usr/bin/python3`, otherwise the driver and GPIO libraries are invisible; the script recreates it if needed.

## Architecture

`main.py` shuffles `PHRASES` (`phrases.py`, entries of `(phrase, explanation, example)`), splits them into pages of `phrases_per_screen` and shows them forever, reshuffling after each round: `Renderer.render()` draws a page as separate black and red 1-bit layers, `Display.show()` pushes both, then it sleeps `rotation_seconds`.

- `renderer.py` is pure Pillow with no hardware access; screen size, font files and layout rules live there. `Renderer` derives the vertical layout from the font sizes. Fonts are bundled in `fonts/`: PixelSplitter-Bold (capitals only) for phrases, and Ubuntu Regular for explanations and examples. The panel has no grays, so text is rendered without anti-aliasing.
- Phrases are red; everything else is black. Only when `phrases_per_screen` is 1 (the current setting), the usage example is drawn below a divider, word-wrapped, flowing around a 120x50 picture of the phrase's meaning in the bottom right corner. `pictures.py` draws these with Pillow shapes, one function per phrase, keyed by the exact phrase text; a new phrase needs its own function or it gets no picture. Pictures show what the phrase means (its description), not the literal words of the idiom. A phrase or explanation wider than the screen is cut with `...`, as is an example that needs more than five lines (only the first two are full width when there is a picture). Explanations have little spare width at the default size, so preview any new or longer text.
- `display.py` is the only module that touches `waveshare_epd`, and imports it lazily. It uses `epd2in13b_V4` (the black/white `epd2in13_V3` driver is wrong for this panel). Each `show()` does init, full refresh, then panel sleep. It takes roughly 17 seconds, which adds to `rotation_seconds` for the time between pages.
- `config.py` reads `configuration.cfg` once at startup: `[base]` has `phrases_per_screen` and `rotation_seconds`, `[fonts]` has `phrase_size`, `explanation_size` and `example_size`. Sizes that do not fit vertically make `Renderer` raise `ValueError` at startup. Deploying overwrites the file on the Pi with the local one.
