# Eisenhower-planner

## Worum geht es?

Die Eisenhower-Matrix teilt Aufgaben nach zwei Fragen ein: *Ist die Aufgabe wichtig?* und *Ist sie dringend?* Daraus ergeben sich vier Quadranten:

|  | **dringend** | **nicht dringend** |
|---|---|---|
| **wichtig** | **Q1** Sofort erledigen | **Q2** Planen |
| **nicht wichtig** | **Q3** Delegieren | **Q4** Eliminieren |

Die Terminal-App führt den Benutzer Schritt für Schritt durch die Erfassung einer Aufgabe, ordnet sie automatisch einem Quadranten zu und berechnet einen Score für die Priorisierung.

## Funktionen

- **Aufgaben erfassen:** geführter Dialog mit Hilfetexten (`h`), Zusammenfassung zum Bestätigen, Korrigieren oder Abbrechen
- **Aufgaben verwalten:** bearbeiten, löschen oder als erledigt markieren, wahlweise nach vorherigem Filtern
- **Filtern:** nach Quadrant, nach Deadline (überfällig oder bis zu einem Datum) und nach Stichwort
- **Speichern:** automatisch nach jeder Änderung in `aufgaben.json`
- **Kalender:** Export und Import von `.ics`-Dateien ohne Duplikate

## Team und Teilbereiche

| Teilbereich | Verantwortlich | User Stories |
|---|---|---|
| Frontend (Dialog mit dem Benutzer) | Alice | US-FE1 bis US-FE3 |
| Scoreberechnung | Matthias | US-SC1 bis US-SC3 |
| Filter | Nikola | US-FI1 bis US-FI3 |
| Kalender und Datenspeicherung | Huy | US-KA1 bis US-KA4 |

## Aufbau

| Datei | Inhalt |
|---|---|
| `main.py` | Programmstart, Hauptmenü und Anzeige |
| `frontend.py` | Dialoge zum Erfassen und Verwalten |
| `score/score.py` | Scoreberechnung und Sortierung nach Score |
| `score/test_score.py` | Unit Tests der Scoreberechnung |
| `filter.py` | Filter nach Quadrant, Deadline und Stichwort |
| `speicherung.py` | Speichern und Laden von `aufgaben.json` |
| `kalender.py` | Export und Import von `.ics`-Dateien |
| `Gemeinsames Datenmodell.docx` | Felder und Formate einer Aufgabe |

## Installation und Start

Voraussetzung ist Python 3. Zusätzliche Pakete werden nicht benötigt. Die Befehle werden im Hauptverzeichnis des Projekts ausgeführt:

```bash
python3 main.py
```

Unter Windows heisst der Befehl `python` statt `python3`.

## Bedienung

Beim Start werden die gespeicherten Aufgaben geladen, danach fragt die App, ob eine Kalenderdatei importiert werden soll. Anschliessend erscheint das Hauptmenü:

| Auswahl | Funktion |
|---|---|
| 1 | Neue Aufgabe erfassen. Nach dem Speichern: weitere erfassen, verwalten oder beenden |
| 2 | Aufgaben verwalten |
| 3 | Aufgaben anzeigen und filtern |
| 4 | Kalenderexport |
| 0 | Programm beenden, vorher wird der Export angeboten |

Bei einer Korrektur oder Bearbeitung übernimmt Enter den bisherigen Wert.

## Datenmodell

| Feld im Code | Format / Werte |
|---|---|
| `uid` | Eindeutige Kennung (Text), wird beim Speichern vergeben und nie verändert |
| `titel` | Text, Pflicht |
| `kurzbeschreibung` | Text, optional |
| `wichtigkeit` | Ganzzahl 1–5 |
| `dringlichkeit` | `j` / `n` |
| `deadline` | `TT.MM.JJJJ HH:MM` |
| `status` | `offen` / `erledigt` (Standard: `offen`) |
| `quadrant` | 1–4, wird berechnet |
| `score` | Ganzzahl 0–100, wird berechnet |
| `begruendung` | Text, wird berechnet |

---

## Scoreberechnung (`score/score.py`)

Die Scoreberechnung ist der «Rechenkern» der App. Sie bekommt eine Aufgabe und gibt zurück, **in welchen Quadranten** sie gehört, **wie hoch ihr Score** ist und **warum**. Sie fragt nichts ab, liest keine Dateien und gibt nichts auf der Konsole aus. Dadurch lässt sie sich unabhängig vom Rest der App testen.

### Verwendung

```python
from score.score import berechne

aufgabe = {"titel": "Projektarbeit", "wichtigkeit": 4, "dringlichkeit": "n", "deadline": "06.12.2099 23:55"}

try:
    aufgabe.update(berechne(aufgabe))
except ValueError as fehler:
    print(fehler)

# aufgabe enthält jetzt zusätzlich "quadrant", "score" und "begruendung",
# hier Quadrant 2 und Score 40
```

### So wird gerechnet

1. **Wichtig** ist eine Aufgabe ab Wichtigkeit **3** (Skala 1–5).
2. **Dringend** ist eine Aufgabe, wenn der Benutzer «j» eingegeben hat **oder** die Deadline in **höchstens 48 Stunden** erreicht oder schon vorbei ist.
3. Daraus folgt der **Quadrant** (siehe Tabelle oben).
4. Der **Score** wird zusammengezählt und auf eine ganze Zahl gerundet:

| Teil | Punkte |
|---|---|
| Wichtigkeit × 10 | 10–50 |
| + dringend | 20 |
| + Zeitpunkte für die Deadline, ohne Stufen | 0–30 |

Die Zeitpunkte berechnen sich mit `W = 168` (Stunden in einer Woche):

- Deadline liegt in `h` Stunden: `25 × W / (W + h)`
- Deadline ist seit `u` Stunden vorbei: `25 + 5 × u / (W + u)`

| Deadline | Zeitpunkte (vor dem Runden) |
|---|---|
| seit 1 Woche vorbei | 27.5 |
| jetzt | 25.0 |
| in 24 Stunden | 21.9 |
| in 3 Tagen | 17.5 |
| in 1 Woche | 12.5 |
| in 30 Tagen | 4.7 |
| in 1 Jahr | 0.5 |

Je früher die Deadline, desto höher der Score. Weil der Score eine ganze Zahl ist, haben Deadlines, die nur wenig auseinanderliegen, manchmal denselben Wert: bei einem Tag Abstand ab etwa einer Woche Entfernung, bei einer Woche Abstand ab etwa einem Monat. Ab rund 11 Monaten gibt es keine Zeitpunkte mehr.

Beispiel: Wichtigkeit 4, Dringlichkeit «n», Deadline in 24 Stunden ergibt Quadrant 1 und einen Score von 40 + 20 + 22 = **82**.

### Fehlerbehandlung

Bei ungültigen Eingaben (z. B. Wichtigkeit 7, Dringlichkeit «x», Deadline ohne Uhrzeit, mit zweistelligem Jahr oder am 31.02.) löst `berechne()` einen `ValueError` mit einer verständlichen Meldung aus. Das Frontend prüft die Eingaben bereits bei der Erfassung.

---

## Filter (`filter.py`)

| Funktion | Verhalten |
|---|---|
| `filter_nach_quadrant(aufgaben)` | Fragt einen Quadranten (1–4) ab, Ergebnis nach Score absteigend. |
| `filter_nach_deadline(aufgaben)` | 1 = überfällige offene Aufgaben, 2 = alle Aufgaben bis und mit einem Datum |
| `filter_nach_stichwort(aufgaben)` | Sucht in Titel und Kurzbeschreibung, Gross- und Kleinschreibung egal |

Ohne Treffer erscheint «Keine Aufgaben gefunden.» und die Funktionen geben eine leere Liste zurück.

---

## Speicherung (`speicherung.py`)

- `aufgaben.json` liegt im Programmverzeichnis. Gespeichert werden `uid`, `titel`, `kurzbeschreibung`, `wichtigkeit`, `dringlichkeit`, `deadline` und `status`.
- Quadrant, Score und Begründung werden beim Laden neu berechnet.
- Ist die Datei beschädigt, wird sie als `aufgaben_defekt.json` gesichert und die App startet mit leerer Liste.
- Fehlerhafte Einträge werden mit einer Warnung übersprungen. Das Original wird ebenfalls als `aufgaben_defekt.json` aufbewahrt.
- Kommt eine uid doppelt vor, erhält der spätere Eintrag eine neue. Auch hier bleibt das Original erhalten.
- Ältere Sicherungen werden nicht überschrieben, sondern nummeriert (`aufgaben_defekt_2.json` usw.).

## Kalender (`kalender.py`)

**Export:** Wahlweise alle Aufgaben oder nur ein Quadrant. Vorgeschlagen wird `eisenhower_export.ics` bzw. `eisenhower_q1.ics`. Jeder Termin beginnt zur Deadline und dauert 30 Minuten. Der Titel erhält das Präfix `[Q1]` bis `[Q4]`.

**Import:** Übernommen werden Titel, Beschreibung, Beginn und UID jedes Termins. Ganztägige Termine erhalten die Uhrzeit 23:59. Fehlen Wichtigkeit und Dringlichkeit, werden sie einmal pro Import erfragt. Ein Termin mit bekannter UID aktualisiert die bestehende Aufgabe. Bei gleichem Titel und gleicher Deadline fragt die App nach.

---

## Tests

Tests der Scoreberechnung (bei Erfolg erscheint `Alle Tests bestanden.`):

```bash
python3 score/test_score.py
```
