"""Shared by the picture tools: run them from the phrases_computing folder (uv run tools/x.py)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

def block_of(position):
    """The scenes/pictures_NN.py (1 to 10) module of the phrase at this position (1 to 200)."""
    return (position - 1) // 20 + 1
