# Studieplanner

Een command-line tool om je vakken en de taken per vak bij te houden: titel, deadline,
geschatte uren en of de taak open of klaar is. De gegevens staan in een SQLite-database
met twee tabellen, `vakken` en `taken`.

Project voor het vak Programming in Python (Hogeschool VIVES).

## Huidige stand

`main.py` maakt de database aan als die nog niet bestaat, voegt één testvak en één testtaak
toe en toont de inhoud van beide tabellen. Het menu volgt later.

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
