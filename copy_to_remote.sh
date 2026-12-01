#!/bin/bash
set -e
ssh pizero2w 'mkdir -p ~/waveshare/pi_ep_screen && rm -rf ~/waveshare/pi_ep_screen/*'
scp -r ./ep_screen/* pizero2w:~/waveshare/pi_ep_screen/
# The virtualenv must see the globally installed GPIO libraries and Waveshare driver (setup_pi.sh).
ssh pizero2w 'cd ~/waveshare/pi_ep_screen && export PATH="$HOME/.local/bin:$PATH" &&
    { grep -qs "^include-system-site-packages = true" .venv/pyvenv.cfg ||
      uv venv --clear --system-site-packages --python /usr/bin/python3; } &&
    uv sync'
