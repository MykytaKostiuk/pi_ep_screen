#!/bin/bash
# Installs the global dependencies on a Raspberry Pi (Raspberry Pi OS Bookworm).
# Project dependencies are installed separately by "uv sync".
# Run on the Pi as your normal user (it calls sudo where needed). Safe to re-run.
set -euo pipefail

DRIVER_DIR="/opt/waveshare-epd"
DRIVER_REPO="https://github.com/waveshareteam/e-Paper.git"
DRIVER_REV="d28b3c4cfc78eef1c6cd6e6e3013654e449d2864"
PYTHON="/usr/bin/python3"
export PATH="$HOME/.local/bin:$PATH"

log() {
    printf '\n==> %s\n' "$1"
}

if [ "$(id -u)" -eq 0 ]; then
    echo "Do not run this script with sudo: uv must be installed for your user." >&2
    exit 1
fi

if ! command -v raspi-config >/dev/null; then
    echo "raspi-config not found: this script must run on Raspberry Pi OS." >&2
    exit 1
fi

log "Installing Python and system packages"
# The python3-* packages are used by the Waveshare driver.
sudo apt-get update
sudo apt-get install -y \
    git curl ca-certificates \
    python3 \
    python3-gpiozero python3-lgpio python3-spidev python3-pil

log "Enabling SPI"
sudo raspi-config nonint do_spi 0

log "Installing uv"
if command -v uv >/dev/null; then
    echo "Already installed: $(uv --version)"
else
    curl -LsSf https://astral.sh/uv/install.sh | sh
fi

log "Installing the Waveshare e-Paper driver"
if [ ! -d "$DRIVER_DIR/.git" ]; then
    sudo git clone --depth 1 --filter=blob:none --no-checkout "$DRIVER_REPO" "$DRIVER_DIR"
fi
sudo git -C "$DRIVER_DIR" sparse-checkout set RaspberryPi_JetsonNano/python/lib
sudo git -C "$DRIVER_DIR" fetch --depth 1 origin "$DRIVER_REV"
sudo git -C "$DRIVER_DIR" checkout --quiet "$DRIVER_REV"

# Register the driver with the system Python through a .pth file.
SITE_PACKAGES="$("$PYTHON" -c 'import sysconfig; print(sysconfig.get_paths()["purelib"])')"
sudo mkdir -p "$SITE_PACKAGES"
echo "$DRIVER_DIR/RaspberryPi_JetsonNano/python/lib" | sudo tee "$SITE_PACKAGES/waveshare_epd.pth" >/dev/null

log "Checking the installation"
# waveshare_epd is only located, because importing it claims GPIO pins.
"$PYTHON" -c '
import importlib.util
import gpiozero, lgpio, PIL, spidev
assert importlib.util.find_spec("waveshare_epd"), "waveshare_epd not found"
print("OK")
'
uv --version

log "Done"
if [ ! -e /dev/spidev0.0 ]; then
    echo "Reboot to activate SPI: sudo reboot"
fi
