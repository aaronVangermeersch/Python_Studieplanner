"""Tests voor de datalaag. Elke test krijgt een lege database in het geheugen."""

import sqlite3

import pytest

from studieplanner.database import Database
from studieplanner.models import Taak, Vak


@pytest.fixture
def db():
    """Geef een nieuwe, lege database in het geheugen; de echte database blijft onaangeroerd."""
    database = Database(":memory:")
    yield database
    database.sluit()


def test_vak_toevoegen_en_terugvinden(db):
    """Een toegevoegd vak staat daarna in de tabel vakken, met het id dat teruggegeven werd."""
    vak_id = db.voeg_vak_toe("Programming in Python")
    assert db.geef_vakken() == [Vak(vak_id, "Programming in Python")]


def test_vak_twee_keer_toevoegen_geeft_fout(db):
    """Een vaknaam is uniek: hetzelfde vak een tweede keer toevoegen wordt geweigerd."""
    db.voeg_vak_toe("Programming in Python")
    with pytest.raises(sqlite3.IntegrityError):
        db.voeg_vak_toe("Programming in Python")


def test_nieuwe_taak_is_standaard_open(db):
    """Een nieuwe taak krijgt status 'open' zonder dat we die zelf meegeven."""
    vak_id = db.voeg_vak_toe("Wiskunde")
    taak_id = db.voeg_taak_toe(vak_id, "Oefeningen hoofdstuk 3", "2027-01-10", 1.5)
    assert db.geef_taken() == [
        Taak(taak_id, vak_id, "Oefeningen hoofdstuk 3", "2027-01-10", 1.5, "open")
    ]


def test_taak_bij_onbestaand_vak_geeft_fout(db):
    """De foreign key moet een taak weigeren bij een vak dat niet bestaat."""
    with pytest.raises(sqlite3.IntegrityError):
        db.voeg_taak_toe(999, "Spooktaak", "2027-01-10", 1)


def test_markeer_klaar_wijzigt_alleen_die_taak(db):
    """Een klare taak verdwijnt uit de open taken; de andere taak blijft open."""
    vak_id = db.voeg_vak_toe("Wiskunde")
    klaar_id = db.voeg_taak_toe(vak_id, "Oefeningen", "2027-01-10", 1.5)
    open_id = db.voeg_taak_toe(vak_id, "Samenvatting", "2027-01-12", 3)
    db.markeer_klaar(klaar_id)
    assert [taak.id for taak in db.geef_open_taken()] == [open_id]
