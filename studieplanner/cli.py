"""Het menu: alle input() en print() van de studieplanner, zonder SQL."""

import os
from datetime import datetime

from studieplanner.reports import exporteer_rapport

MENU = """
1. Alle vakken tonen
2. Openstaande taken tonen
3. Taak als klaar markeren
4. Deadline van een taak wijzigen
5. Vak toevoegen
6. Taak toevoegen
7. Rapport exporteren naar CSV
0. Stoppen"""


def toon_vakken(db):
    """Druk alle vakken af."""
    vakken = db.geef_vakken()
    if not vakken:
        print("Er zijn nog geen vakken.")
    for vak in vakken:
        print(f"[{vak.id}] {vak.naam}")


def toon_open_taken(db):
    """Druk de openstaande taken af, met de naam van het vak erbij."""
    taken = db.geef_open_taken()
    if not taken:
        print("Er zijn geen openstaande taken.")
    vaknamen = {vak.id: vak.naam for vak in db.geef_vakken()}
    for taak in taken:
        print(f"[{taak.id}] {taak.deadline}  {vaknamen[taak.vak_id]}: {taak.titel} ({taak.geschatte_uren} uur)")


def kies_open_taak(db):
    """Laat de gebruiker een openstaande taak kiezen; geef het id terug, of None bij foute invoer."""
    toon_open_taken(db)
    open_ids = {taak.id for taak in db.geef_open_taken()}
    if not open_ids:
        return None
    try:
        taak_id = int(input("Nummer van de taak: "))
    except ValueError:
        print("Dat is geen geldig nummer.")
        return None
    if taak_id not in open_ids:
        print("Er is geen openstaande taak met dat nummer.")
        return None
    return taak_id


def lees_deadline():
    """Vraag een deadline; geef ze terug als JJJJ-MM-DD, of None bij een ongeldige datum."""
    try:
        datum = datetime.strptime(input("Deadline (JJJJ-MM-DD): "), "%Y-%m-%d")
    except ValueError:
        print("Dat is geen geldige datum.")
        return None
    # strptime aanvaardt ook 2027-1-5; zonder voorloopnullen klopt sorteren op tekst niet.
    return datum.strftime("%Y-%m-%d")


def markeer_klaar(db):
    """Vraag een taak en markeer ze als klaar."""
    taak_id = kies_open_taak(db)
    if taak_id is not None:
        db.markeer_klaar(taak_id)
        print("De taak is klaar.")


def wijzig_deadline(db):
    """Vraag een taak en een nieuwe deadline, en sla die op."""
    taak_id = kies_open_taak(db)
    if taak_id is None:
        return
    deadline = lees_deadline()
    if deadline is None:
        return
    db.wijzig_deadline(taak_id, deadline)
    print(f"De deadline is nu {deadline}.")


def voeg_vak_toe(db):
    """Vraag een naam en voeg het vak toe als het nog niet bestaat."""
    naam = input("Naam van het vak: ").strip()
    if not naam:
        print("De naam mag niet leeg zijn.")
    elif naam in {vak.naam for vak in db.geef_vakken()}:
        print("Dat vak bestaat al.")
    else:
        db.voeg_vak_toe(naam)
        print(f"{naam} is toegevoegd.")


def voeg_taak_toe(db):
    """Vraag de gegevens van een taak en voeg ze toe bij een bestaand vak."""
    toon_vakken(db)
    vakken = {vak.id: vak for vak in db.geef_vakken()}
    if not vakken:
        return
    try:
        vak = vakken[int(input("Nummer van het vak: "))]
    except ValueError:
        print("Dat is geen geldig nummer.")
        return
    except KeyError:
        print("Er is geen vak met dat nummer.")
        return

    titel = input("Titel: ").strip()
    if not titel:
        print("De titel mag niet leeg zijn.")
        return
    deadline = lees_deadline()
    if deadline is None:
        return
    try:
        uren = float(input("Geschatte uren: ").replace(",", "."))
    except ValueError:
        print("Dat is geen geldig aantal uren.")
        return
    # De bovengrens weert ook "inf" en "nan", die float() gewoon aanvaardt.
    if not 0 < uren <= 1000:
        print("Geef een aantal uren tussen 0 en 1000.")
        return
    db.voeg_taak_toe(vak.id, titel, deadline, uren)
    print(f"{titel} is toegevoegd bij {vak.naam}.")


def exporteer(db, rapport_pad):
    """Exporteer het rapport en toon waar het bestand staat."""
    try:
        exporteer_rapport(db, rapport_pad)
    except OSError as fout:
        # Meestal staat het vorige rapport nog open in Excel.
        print(f"Het rapport kon niet opgeslagen worden: {fout}")
    else:
        print(f"Het rapport is opgeslagen in {os.path.abspath(rapport_pad)}")


def start_menu(db, rapport_pad):
    """Toon het menu en voer keuzes uit tot de gebruiker stopt."""
    acties = {
        "1": toon_vakken,
        "2": toon_open_taken,
        "3": markeer_klaar,
        "4": wijzig_deadline,
        "5": voeg_vak_toe,
        "6": voeg_taak_toe,
    }
    while True:
        print(MENU)
        keuze = input("Keuze: ")
        if keuze == "0":
            break
        if keuze == "7":
            exporteer(db, rapport_pad)
        elif keuze in acties:
            acties[keuze](db)
        else:
            print("Kies een nummer uit het menu.")
