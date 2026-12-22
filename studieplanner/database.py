"""Datalaag: alle SQL van de studieplanner zit in deze module."""

import sqlite3

from studieplanner.models import Taak, Vak


class Database:
    """Beheert de connectie met de SQLite-database en voert alle queries uit."""

    def __init__(self, pad):
        """Open (of maak) de database op het gegeven pad en zorg dat de tabellen bestaan."""
        self.connectie = sqlite3.connect(pad)
        # SQLite controleert foreign keys pas als je dit per connectie aanzet.
        self.connectie.execute("PRAGMA foreign_keys = ON")
        self.maak_tabellen()

    def maak_tabellen(self):
        """Maak de tabellen vakken en taken aan als ze nog niet bestaan."""
        cursor = self.connectie.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS vakken (
                id INTEGER PRIMARY KEY,
                naam TEXT NOT NULL UNIQUE
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS taken (
                id INTEGER PRIMARY KEY,
                vak_id INTEGER NOT NULL REFERENCES vakken(id),
                titel TEXT NOT NULL,
                deadline TEXT NOT NULL,
                geschatte_uren REAL NOT NULL,
                status TEXT NOT NULL DEFAULT 'open' CHECK (status IN ('open', 'klaar'))
            )
        """)
        self.connectie.commit()

    def voeg_vak_toe(self, naam):
        """Voeg een vak toe en geef het id van de nieuwe rij terug."""
        cursor = self.connectie.cursor()
        cursor.execute("INSERT INTO vakken (naam) VALUES (?)", (naam,))
        self.connectie.commit()
        return cursor.lastrowid

    def voeg_taak_toe(self, vak_id, titel, deadline, geschatte_uren):
        """Voeg een open taak toe bij een vak en geef het id van de nieuwe rij terug."""
        cursor = self.connectie.cursor()
        cursor.execute(
            "INSERT INTO taken (vak_id, titel, deadline, geschatte_uren) VALUES (?, ?, ?, ?)",
            (vak_id, titel, deadline, geschatte_uren),
        )
        self.connectie.commit()
        return cursor.lastrowid

    def geef_vakken(self):
        """Geef alle vakken terug als lijst van Vak-objecten, gesorteerd op naam."""
        cursor = self.connectie.cursor()
        cursor.execute("SELECT id, naam FROM vakken ORDER BY naam")
        return [Vak(*rij) for rij in cursor.fetchall()]

    def geef_taken(self):
        """Geef alle taken terug als lijst van Taak-objecten, gesorteerd op deadline."""
        cursor = self.connectie.cursor()
        cursor.execute(
            "SELECT id, vak_id, titel, deadline, geschatte_uren, status FROM taken ORDER BY deadline"
        )
        # De kolommen in de SELECT staan in dezelfde volgorde als de velden van Taak.
        return [Taak(*rij) for rij in cursor.fetchall()]

    def geef_open_taken(self):
        """Geef de openstaande taken terug als lijst van Taak-objecten, gesorteerd op deadline."""
        return [taak for taak in self.geef_taken() if taak.status == "open"]

    def markeer_klaar(self, taak_id):
        """Zet de status van een taak op 'klaar'."""
        cursor = self.connectie.cursor()
        cursor.execute("UPDATE taken SET status = ? WHERE id = ?", ("klaar", taak_id))
        self.connectie.commit()

    def wijzig_deadline(self, taak_id, deadline):
        """Geef een taak een nieuwe deadline (JJJJ-MM-DD)."""
        cursor = self.connectie.cursor()
        cursor.execute("UPDATE taken SET deadline = ? WHERE id = ?", (deadline, taak_id))
        self.connectie.commit()

    def sluit(self):
        """Sluit de connectie met de database."""
        self.connectie.close()
