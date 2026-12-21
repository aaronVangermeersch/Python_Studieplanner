"""Startpunt van de studieplanner. Voorlopig: test of beide tabellen werken."""

import sqlite3
import sys

from studieplanner.database import Database

try:
    import settings
except ModuleNotFoundError:
    sys.exit("settings.py ontbreekt: kopieer settings_example.py naar settings.py en pas de waarden aan.")


def main():
    """Open de database, voeg één vak en één taak toe en toon de inhoud van beide tabellen."""
    db = Database(settings.DB_PAD)
    try:
        vak_id = db.voeg_vak_toe("Programming in Python")
        db.voeg_taak_toe(vak_id, "Projectstructuur opzetten", "2026-12-20", 2)
    except sqlite3.IntegrityError:
        print("Het testvak bestaat al, er is niets toegevoegd.")

    print("Vakken:")
    for vak in db.geef_vakken():
        print(vak)
    print("Taken:")
    for taak in db.geef_taken():
        print(taak)
    db.sluit()


if __name__ == "__main__":
    main()
