#!/bin/bash
set -e
./copy_to_remote.sh
ssh -t pizero2w 'cd ~/waveshare/pi_ep_screen && PATH="$HOME/.local/bin:$PATH" uv run main.py'
