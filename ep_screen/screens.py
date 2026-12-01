"""Reads the screens that phrases_computing stored in screens.db (see its database.py)."""
import sqlite3
from pathlib import Path

DB_FILE = Path(__file__).with_name('screens.db')


def connect(path=DB_FILE):
    if not Path(path).exists():
        raise FileNotFoundError(f'{path} is missing: run phrases_computing and deploy again')
    return sqlite3.connect(path)


def phrase_ids(connection):
    """Return the ids of the phrases that have at least one screen."""
    return [row[0] for row in connection.execute('SELECT DISTINCT phrase_id FROM screens ORDER BY 1')]


def random_screen(connection, phrase_id):
    """Return (phrase text, example text, black, red) of a random screen of the phrase."""
    row = connection.execute(
        'SELECT p.text, e.text, s.black, s.red FROM screens s '
        'JOIN phrases p ON p.id = s.phrase_id JOIN examples e ON e.id = s.example_id '
        'WHERE s.phrase_id = ? ORDER BY random() LIMIT 1', (phrase_id,)).fetchone()
    if row is None:
        raise LookupError(f'No screen for phrase {phrase_id}')
    return row
