"""Test voor het CSV-rapport, met een database in het geheugen en een tijdelijke map."""

import csv

from studieplanner.database import Database
from studieplanner.reports import exporteer_rapport


def test_rapport_telt_alleen_openstaande_taken(tmp_path):
    """Het rapport telt per vak de open taken en uren; een klare taak telt niet mee."""
    db = Database(":memory:")
    wiskunde = db.voeg_vak_toe("Wiskunde")
    db.voeg_vak_toe("Engels")
    db.voeg_taak_toe(wiskunde, "Samenvatting", "2027-01-12", 3)
    db.voeg_taak_toe(wiskunde, "Oefeningen", "2027-01-10", 1.5)
    db.markeer_klaar(db.voeg_taak_toe(wiskunde, "Al gedaan", "2027-01-05", 8))
    pad = tmp_path / "rapport.csv"

    exporteer_rapport(db, pad)
    db.sluit()

    with open(pad, newline="") as bestand:
        rijen = list(csv.reader(bestand, delimiter=";"))
    assert rijen == [
        ["Vak", "Openstaande taken", "Geschatte uren"],
        ["Engels", "0", "0,00"],
        ["Wiskunde", "2", "4,50"],
        [],
        ["Deadline", "Vak", "Taak", "Geschatte uren"],
        ["2027-01-10", "Wiskunde", "Oefeningen", "1,50"],
        ["2027-01-12", "Wiskunde", "Samenvatting", "3,00"],
    ]
