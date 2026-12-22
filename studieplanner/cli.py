"""Het menu: alle input() en print() van de studieplanner, zonder SQL."""

from datetime import datetime

MENU = """
1. Alle vakken tonen
2. Openstaande taken tonen
3. Taak als klaar markeren
4. Deadline van een taak wijzigen
0. Stoppen"""


def toon_vakken(db):
    """Druk alle vakken af."""
    vakken = db.geef_vakken()
    if not vakken:
        print("Er zijn nog geen vakken.")
    for vak in vakken:
        print(f"- {vak.naam}")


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
    try:
        datum = datetime.strptime(input("Nieuwe deadline (JJJJ-MM-DD): "), "%Y-%m-%d")
    except ValueError:
        print("Dat is geen geldige datum.")
        return
    # strptime aanvaardt ook 2027-1-5; zonder voorloopnullen klopt sorteren op tekst niet.
    deadline = datum.strftime("%Y-%m-%d")
    db.wijzig_deadline(taak_id, deadline)
    print(f"De deadline is nu {deadline}.")


def start_menu(db):
    """Toon het menu en voer keuzes uit tot de gebruiker stopt."""
    acties = {
        "1": toon_vakken,
        "2": toon_open_taken,
        "3": markeer_klaar,
        "4": wijzig_deadline,
    }
    while True:
        print(MENU)
        keuze = input("Keuze: ")
        if keuze == "0":
            break
        if keuze in acties:
            acties[keuze](db)
        else:
            print("Kies een nummer uit het menu.")
