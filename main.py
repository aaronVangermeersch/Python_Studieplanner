"""Startpunt van de studieplanner. Voorlopig: test of beide tabellen werken."""

import os

from studieplanner.database import Database

# Tijdelijk: het pad komt later uit settings.py.
DB_PAD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "studieplanner.db")


def main():
    """Open de database, voeg één vak en één taak toe en toon de inhoud van beide tabellen."""
    db = Database(DB_PAD)
    vak_id = db.voeg_vak_toe("Programming in Python")
    db.voeg_taak_toe(vak_id, "Projectstructuur opzetten", "2026-12-20", 2)

    print("Vakken:")
    for vak in db.geef_vakken():
        print(vak)
    print("Taken:")
    for taak in db.geef_taken():
        print(taak)
    db.sluit()


if __name__ == "__main__":
    main()
