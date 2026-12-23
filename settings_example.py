"""Voorbeeld van de instellingen. Kopieer dit bestand naar settings.py en pas de waarden aan."""

import os

# Pad naar het databasebestand. Standaard naast main.py; een eigen pad kan ook,
# bijvoorbeeld: DB_PAD = r"C:\Users\naam\Documenten\studieplanner.db"
DB_PAD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "studieplanner.db")

# Pad waar het CSV-rapport komt.
RAPPORT_PAD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rapport.csv")
