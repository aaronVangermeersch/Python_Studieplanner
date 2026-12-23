"""Startpunt van de studieplanner: opent de database en start het menu."""

import sys

from studieplanner.cli import start_menu
from studieplanner.database import Database

try:
    import settings
except ModuleNotFoundError:
    sys.exit("settings.py ontbreekt: kopieer settings_example.py naar settings.py en pas de waarden aan.")


def main():
    """Open de database, start het menu en sluit de database daarna."""
    db = Database(settings.DB_PAD)
    try:
        start_menu(db, settings.RAPPORT_PAD)
    finally:
        db.sluit()


if __name__ == "__main__":
    main()
