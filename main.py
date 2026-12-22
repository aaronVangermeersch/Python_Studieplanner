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
    # Tijdelijk: het menu kan nog niets toevoegen, dus een lege database krijgt testgegevens.
    if not db.geef_vakken():
        vak_id = db.voeg_vak_toe("Programming in Python")
        db.voeg_taak_toe(vak_id, "Projectstructuur opzetten", "2026-12-20", 2)
    start_menu(db)
    db.sluit()


if __name__ == "__main__":
    main()
