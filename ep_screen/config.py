import configparser
from dataclasses import dataclass
from pathlib import Path

CONFIG_FILE = Path(__file__).with_name('configuration.cfg')


@dataclass(frozen=True)
class Config:
    rotation_seconds: int


def load_config(path=CONFIG_FILE):
    parser = configparser.ConfigParser()
    with open(path) as file:
        parser.read_file(file)

    config = Config(rotation_seconds=parser.getint('base', 'rotation_seconds', fallback=30))
    if config.rotation_seconds < 1:
        raise ValueError('rotation_seconds must be at least 1')
    return config
