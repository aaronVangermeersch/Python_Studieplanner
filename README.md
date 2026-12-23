# Studieplanner

Een command-line tool om je vakken en de taken per vak bij te houden: titel, deadline,
geschatte uren en of de taak open of klaar is. De gegevens staan in een SQLite-database
met twee tabellen, `vakken` en `taken`.

Project voor het vak Programming in Python (Hogeschool VIVES).

## Huidige stand

Via een menu in de terminal kan je:

1. alle vakken tonen
2. de openstaande taken tonen, gesorteerd op deadline
3. een taak als klaar markeren
4. de deadline van een taak wijzigen
5. een vak toevoegen
6. een taak toevoegen bij een vak
7. een rapport exporteren naar CSV: per vak het aantal openstaande taken en de geschatte uren,
   plus een lijst van alle openstaande taken met hun deadline

De eerste keer is de database leeg: voeg eerst een vak toe, daarna taken.

## Installatie

1. Kloon de repository en open een terminal (PowerShell) in de projectmap.
2. Maak een virtuele omgeving en activeer ze:
   ```
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```
3. Installeer de packages:
   ```
   pip install -r requirements.txt
   ```

## Instellingen: settings.py

De instellingen staan in `settings.py`. Dat bestand staat niet in git, omdat het per
computer kan verschillen. Maak het aan vanuit het voorbeeld:

```
copy settings_example.py settings.py
```

Pas daarna de waarden in `settings.py` aan:

| Variabele | Betekenis |
|-----------|-----------|
| `DB_PAD`  | Pad naar het databasebestand. Standaard `studieplanner.db` naast `main.py`. |
| `RAPPORT_PAD` | Pad naar het CSV-rapport. Standaard `rapport.csv` naast `main.py`. Een nieuwe export overschrijft het vorige rapport. |

De database hoef je niet zelf te maken: het programma maakt het bestand en de tabellen aan
bij de eerste start.

## Starten

```
python main.py
```

## Tests

De tests staan in `tests/` en gebruiken pytest. Ze werken met een tijdelijke database in het
geheugen, dus je echte database blijft onaangeroerd. Je hebt er geen `settings.py` voor nodig.

Met de virtuele omgeving geactiveerd, vanuit de projectmap:

```
python -m pytest
```

Gebruik `python -m pytest` en niet alleen `pytest`: zo staat de projectmap op het zoekpad
en vindt Python het package `studieplanner`.
