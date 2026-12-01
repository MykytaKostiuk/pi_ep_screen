"""The SQLite file that phrases_computing writes and ep_screen reads (its screens.py).

phrases_computing draws every screen on a development machine; the file is then copied to
the Pi. A screen holds the black and red layers as the panel's own buffers: 4000 bytes each.
"""
import sqlite3
from pathlib import Path

# Written straight into the Pi app's folder, so deploying it takes the file along.
DB_FILE = Path(__file__).parent.parent / 'ep_screen' / 'screens.db'
BUFFER_SIZE = 4000  # bytes of one layer: 122 pixels (16 bytes) wide, 250 rows

SCHEMA = f"""
CREATE TABLE phrases (
    id          TEXT PRIMARY KEY CHECK (length(id) = 36),  -- UUID v4
    text        TEXT NOT NULL UNIQUE,
    description TEXT NOT NULL
) WITHOUT ROWID;
CREATE TABLE examples (
    id        TEXT PRIMARY KEY CHECK (length(id) = 36),  -- UUID v4
    phrase_id TEXT NOT NULL REFERENCES phrases (id),
    text      TEXT NOT NULL,
    UNIQUE (phrase_id, text)
) WITHOUT ROWID;
CREATE TABLE screens (
    phrase_id  TEXT NOT NULL REFERENCES phrases (id),
    example_id TEXT NOT NULL REFERENCES examples (id),
    black      BLOB NOT NULL CHECK (length(black) = {BUFFER_SIZE}),
    red        BLOB NOT NULL CHECK (length(red) = {BUFFER_SIZE}),
    PRIMARY KEY (phrase_id, example_id)
) WITHOUT ROWID;
"""


def connect(path=DB_FILE):
    connection = sqlite3.connect(path)
    connection.execute('PRAGMA foreign_keys = ON')
    return connection
