"""Rapport over de openstaande taken, als CSV-bestand."""

import csv


def formatteer_uren(uren):
    """Geef uren terug met een decimale komma, bijvoorbeeld '1,50'."""
    # Een Nederlandstalige Excel leest 1.5 als de datum 1 mei.
    return f"{uren:.2f}".replace(".", ",")


def exporteer_rapport(db, pad):
    """Schrijf het overzicht per vak en de lijst van openstaande taken naar een CSV-bestand."""
    vakken = db.geef_vakken()
    open_taken = db.geef_open_taken()
    vaknamen = {vak.id: vak.naam for vak in vakken}
    uren_per_vak = {
        vak.id: [taak.geschatte_uren for taak in open_taken if taak.vak_id == vak.id]
        for vak in vakken
    }

    with open(pad, "w", newline="") as bestand:
        writer = csv.writer(bestand, delimiter=";")
        writer.writerow(["Vak", "Openstaande taken", "Geschatte uren"])
        for vak_id, uren in uren_per_vak.items():
            writer.writerow([vaknamen[vak_id], len(uren), formatteer_uren(sum(uren))])

        writer.writerow([])  # lege rij tussen de twee tabellen
        writer.writerow(["Deadline", "Vak", "Taak", "Geschatte uren"])
        for taak in open_taken:
            writer.writerow(
                [taak.deadline, vaknamen[taak.vak_id], taak.titel, formatteer_uren(taak.geschatte_uren)]
            )
