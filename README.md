# Eisenhower-planner

Ein Aufgabenplaner für das Terminal, der Aufgaben nach der Eisenhower-Matrix einordnet, mit einem Score priorisiert, dauerhaft speichert und mit Kalenderprogrammen austauscht. Entstanden als Teamprojekt in Python.

## Inhaltsverzeichnis

- [Worum geht es?](#worum-geht-es)
- [Funktionen im Überblick](#funktionen-im-überblick)
- [Team und Teilbereiche](#team-und-teilbereiche)
- [Installation und Start](#installation-und-start)
- [Bedienung](#bedienung)
- [Beispielsitzung](#beispielsitzung)
- [Scoreberechnung](#scoreberechnung)
- [Filter](#filter)
- [Speicherung](#speicherung)
- [Kalender](#kalender)
- [Meldungen der Anwendung](#meldungen-der-anwendung)
- [Datenmodell](#datenmodell)
- [Aufbau des Projekts](#aufbau-des-projekts)
- [Tests](#tests)
- [Abweichungen und Einschränkungen](#abweichungen-und-einschränkungen)
- [User Stories](#user-stories)

---

## Worum geht es?

Wer viele Aufgaben hat, erledigt oft zuerst das, was gerade drängt, und nicht das, was wichtig ist. Die Eisenhower-Matrix hilft dagegen mit zwei Fragen: *Ist die Aufgabe wichtig?* und *Ist sie dringend?* Daraus ergeben sich vier Quadranten:

|  | **dringend** | **nicht dringend** |
|---|---|---|
| **wichtig** | **Q1** Sofort erledigen | **Q2** Planen |
| **nicht wichtig** | **Q3** Delegieren | **Q4** Eliminieren |

| Quadrant | Bedeutung | Beispiel |
|---|---|---|
| Q1 Sofort erledigen | wichtig und dringend: jetzt selbst anpacken | Projektarbeit, die morgen abgegeben werden muss |
| Q2 Planen | wichtig, aber noch nicht dringend: Zeit dafür einplanen | Lernen für eine Prüfung in drei Wochen |
| Q3 Delegieren | dringend, aber wenig wichtig: abgeben oder kurz halten | Eine Rückfrage, die auch jemand anderes beantworten kann |
| Q4 Eliminieren | weder wichtig noch dringend: streichen oder verschieben | Alte Newsletter sortieren |

Die Anwendung führt Schritt für Schritt durch die Erfassung, ordnet jede Aufgabe automatisch einem Quadranten zu, berechnet einen Score und begründet die Einteilung. Eine manuelle Priorität gibt es bewusst nicht.

## Funktionen im Überblick

| Funktion | Beschreibung |
|---|---|
| Aufgaben erfassen | Geführter Dialog mit Hilfetexten (`h`) und Prüfung jeder Eingabe |
| Prüfen vor dem Speichern | Zusammenfassung zum Bestätigen, Korrigieren oder Abbrechen |
| Einordnen und priorisieren | Quadrant, Score von 0 bis 100 und Begründung |
| Aufgaben verwalten | Bearbeiten, löschen oder als erledigt markieren, auf Wunsch nach vorherigem Filtern |
| Filtern | Nach Quadrant, Deadline (überfällig oder bis zu einem Datum) und Stichwort |
| Speichern | Automatisch nach jeder Änderung in `aufgaben.json`, mit Sicherung beschädigter Dateien |
| Kalenderexport | Alle Aufgaben oder ein Quadrant als `.ics`-Datei |
| Kalenderimport | Termine als Aufgaben übernehmen, ohne Duplikate zu erzeugen |

## Team und Teilbereiche

| Nr. | Teilbereich | Verantwortlich | User Stories |
|---|---|---|---|
| 1 | Frontend | Alice | US-FE1, US-FE2, US-FE3 |
| 2 | Scoreberechnung | Matthias | US-SC1, US-SC2, US-SC3 |
| 3 | Filter | Nikola | US-FI1, US-FI2, US-FI3 |
| 4 | Kalender und Datenspeicherung | Huy | US-KA1, US-KA2, US-KA3, US-KA4 |

Alle Teilbereiche arbeiten mit demselben [Datenmodell](#datenmodell). Die Anforderungen stehen ausführlich unter [User Stories](#user-stories).

## Installation und Start

### Voraussetzungen

- Python 3 (entwickelt und geprüft mit Python 3.14 unter macOS)
- Ein Terminal, das Umlaute darstellen kann
- Keine zusätzlichen Pakete, es wird nur die Standardbibliothek verwendet

### Projekt holen und starten

Das Repository klonen oder als ZIP herunterladen, im Terminal in den Projektordner wechseln und das Programm starten:

```bash
python3 main.py
```

Unter Windows heisst der Befehl `python` statt `python3`.

Beim ersten Start gibt es noch keine Aufgaben. Die Datei `aufgaben.json` wird beim ersten Speichern im Programmordner angelegt.

### Programm beenden

Im Hauptmenü `0` wählen. Vor dem Beenden bietet die Anwendung den Kalenderexport an. Mit `Ctrl+C` lässt sich das Programm jederzeit abbrechen. Bestätigte Aufgaben und Änderungen sind dann bereits gespeichert.

## Bedienung

### Programmstart

1. Die gespeicherten Aufgaben werden geladen, Quadrant und Score neu berechnet.
2. Die Anwendung fragt «Kalenderdatei (.ics) importieren? (j/n)».
3. Das Hauptmenü erscheint.

```mermaid
flowchart TD
    A[Start] --> B[Aufgaben laden]
    B --> C{Kalenderdatei importieren?}
    C -- j --> D[Import]
    C -- n --> E[Hauptmenü]
    D --> E
    E -- 1 --> F[Aufgabe erfassen]
    E -- 2 --> G[Aufgaben verwalten]
    E -- 3 --> H[Anzeigen und filtern]
    E -- 4 --> I[Kalenderexport]
    E -- 0 --> J[Export anbieten und beenden]
    F --> E
    G --> E
    H --> E
    I --> E
```

### Hauptmenü

| Auswahl | Funktion |
|---|---|
| 1 | Neue Aufgabe erfassen |
| 2 | Aufgaben verwalten |
| 3 | Aufgaben anzeigen und filtern |
| 4 | Kalenderexport |
| 0 | Programm beenden, vorher wird der Export angeboten |

### 1 – Neue Aufgabe erfassen

Die Angaben werden nacheinander abgefragt:

| Frage | Gültige Eingaben | Hinweise |
|---|---|---|
| Titel der Aufgabe | beliebiger Text | Pflicht |
| Kurzbeschreibung | beliebiger Text | mit Enter überspringbar |
| Wichtigkeit | ganze Zahl von 1 bis 5 | `h` zeigt eine Erklärung mit Beispiel |
| Ist die Aufgabe dringend? | `j` oder `n` | `h` zeigt eine Erklärung mit Beispiel |
| Datum der Deadline | `TT.MM.JJJJ` | Pflicht, nur existierende Daten (der 31.02. wird abgelehnt) |
| Uhrzeit der Deadline | `HH:MM` | Pflicht, 00:00 bis 23:59 |

Ungültige Eingaben werden mit einer Meldung abgelehnt und die Frage wird wiederholt.

Danach erscheint die **Zusammenfassung** mit allen Angaben, Quadrant, Score und Begründung:

| Auswahl | Wirkung |
|---|---|
| 1 | Bestätigen: Die Aufgabe erhält den Status «offen» und wird gespeichert |
| 2 | Korrigieren: Alle Felder werden erneut abgefragt, Enter behält den bisherigen Wert |
| 3 | Abbrechen: Die Aufgabe wird nicht gespeichert |

Nach dem Speichern:

| Auswahl | Wirkung |
|---|---|
| 1 | Weitere Aufgabe erfassen |
| 2 | Bestehende Aufgabe verwalten |
| 3 | Erfassung beenden und zurück ins Hauptmenü |

### 2 – Aufgaben verwalten

1. Liste auf Wunsch eingrenzen: `0` alle, `1` Quadrant, `2` Deadline, `3` Stichwort.
2. Die Aufgaben erscheinen nummeriert mit Titel, Deadline, Quadrant, Score und Status, der höchste Score zuoberst.
3. Eine Aufgabe über ihre Nummer wählen.
4. Aktion wählen:

| Auswahl | Wirkung |
|---|---|
| 1 | Bearbeiten: Alle Felder werden mit dem bisherigen Wert abgefragt, uid und Status bleiben |
| 2 | Löschen: nach der Rückfrage «Aufgabe «Titel» wirklich löschen? (j/n)» |
| 3 | Als erledigt markieren: Die Aufgabe bleibt gespeichert, gilt aber nicht mehr als überfällig |
| 4 | Zurück ohne Änderung |

Jede Änderung wird sofort gespeichert.

### 3 – Aufgaben anzeigen und filtern

| Auswahl | Wirkung |
|---|---|
| 1 | Alle Aufgaben, nach Score absteigend |
| 2 | Nach Quadrant filtern |
| 3 | Nach Deadline filtern |
| 4 | Nach Stichwort filtern |
| 0 | Zurück zum Hauptmenü |

Angezeigt werden je Aufgabe Titel, Kurzbeschreibung, Deadline, Status, Quadrant und Score. Filter verändern die gespeicherten Aufgaben nicht.

### 4 – Kalenderexport

1. «Nur einen Quadranten exportieren? (j/n)», bei `j` den Quadranten wählen.
2. Die Anwendung nennt die Auswahl und die Anzahl Aufgaben.
3. Dateinamen eingeben oder mit Enter den Vorschlag übernehmen.
4. Falls die Datei schon existiert: «Datei überschreiben? (j/n)».

## Beispielsitzung

Eine Aufgabe erfassen (die Eingaben stehen jeweils hinter der Frage, Score und Stunden hängen vom Zeitpunkt der Erfassung ab):

```text
Titel der Aufgabe: Projektarbeit abgeben
Kurzbeschreibung (optional): Bericht und Präsentation
Wichtigkeit (1 = unwichtig bis 5 = sehr wichtig, h für Hilfe): 5
Ist die Aufgabe dringend? (j/n, h für Hilfe): n
Datum der Deadline (TT.MM.JJJJ): 18.12.2026
Uhrzeit der Deadline (HH:MM): 17:00

--- Zusammenfassung ---
Titel: Projektarbeit abgeben
Kurzbeschreibung: Bericht und Präsentation
Wichtigkeit: 5
Dringlichkeit: n
Deadline: 18.12.2026 17:00
Quadrant: 2
Score: 58
Begründung: Wichtig (5/5), nicht dringend (Deadline in 338 Stunden)
1 = bestätigen, 2 = korrigieren, 3 = abbrechen: 1
Aufgabe erfolgreich gespeichert.
```

Die Aufgabe später als erledigt markieren:

```text
Liste eingrenzen: 0 = alle, 1 = Quadrant, 2 = Deadline, 3 = Stichwort
Bitte wähle eine Option: 3
Nach welchem Stichwort soll gefiltert werden? projekt

1. Projektarbeit abgeben | Deadline: 18.12.2026 17:00 | Quadrant: 2 | Score: 58 | Status: offen
Nummer der Aufgabe: 1
1 = Bearbeiten, 2 = Löschen, 3 = Als erledigt markieren, 4 = Zurück: 3
Aufgabe als erledigt markiert.
Aufgabe erfolgreich gespeichert.
```

## Scoreberechnung

Die Scoreberechnung (`score/score.py`) ist der «Rechenkern» der Anwendung. Sie bekommt eine Aufgabe und gibt zurück, **in welchen Quadranten** sie gehört, **wie hoch ihr Score** ist und **warum**. Sie fragt nichts ab, liest keine Dateien und gibt nichts auf der Konsole aus. Dadurch lässt sie sich unabhängig vom Rest der Anwendung testen.

### Verwendung im Code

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
3. Daraus folgt der **Quadrant**.
4. Der **Score** wird zusammengezählt und auf eine ganze Zahl gerundet:

| Teil | Punkte |
|---|---|
| Wichtigkeit × 10 | 10–50 |
| + dringend | 20 |
| + Zeitpunkte für die Deadline, ohne Stufen | 0–30 |

### Zeitpunkte für die Deadline

Mit `W = 168` (Stunden in einer Woche):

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

### Rechenbeispiele

| Wichtigkeit | Dringlichkeit | Deadline in | Rechnung | Score | Quadrant |
|---|---|---|---|---|---|
| 4 | j | 10 Tagen | 40 + 20 + 10.3 | 70 | Q1 |
| 4 | n | 24 Stunden | 40 + 20 + 21.9 | 82 | Q1 |
| 4 | n | 10 Tagen | 40 + 10.3 | 50 | Q2 |
| 2 | j | 10 Tagen | 20 + 20 + 10.3 | 50 | Q3 |
| 1 | n | 10 Tagen | 10 + 10.3 | 20 | Q4 |

Im zweiten Beispiel macht die nahe Deadline die Aufgabe dringend, obwohl «n» eingegeben wurde.

### Begründung

Zu jeder Einteilung gibt es einen kurzen Text, zum Beispiel «Wichtig (5/5), nicht dringend (Deadline in 338 Stunden)». Ist die Deadline vorbei, steht in der Klammer «Deadline überschritten».

### Fehlerbehandlung

Bei ungültigen Angaben (z. B. Wichtigkeit 7, Dringlichkeit «x», Deadline ohne Uhrzeit, mit zweistelligem Jahr oder am 31.02.) löst `berechne()` einen `ValueError` mit einer verständlichen Meldung aus. Das Frontend prüft die Eingaben bereits bei der Erfassung.

Quadrant und Score hängen von der aktuellen Zeit ab. Sie werden deshalb nicht gespeichert, sondern beim Laden und vor dem Anzeigen neu berechnet.

## Filter

| Funktion in `filter.py` | Eingabe | Ergebnis |
|---|---|---|
| `filter_nach_quadrant(aufgaben)` | Quadrant 1–4 | Aufgaben des Quadranten, nach Score absteigend |
| `filter_nach_deadline(aufgaben)` | `1` überfällig | Offene Aufgaben, deren Deadline vorbei ist |
| `filter_nach_deadline(aufgaben)` | `2` und ein Datum | Alle Aufgaben bis und mit diesem Datum (23:59 Uhr), auch erledigte |
| `filter_nach_stichwort(aufgaben)` | Stichwort | Treffer in Titel oder Kurzbeschreibung, auch Wortteile, Gross- und Kleinschreibung egal |

Ungültige Eingaben werden erneut abgefragt. Ohne Treffer erscheint «Keine Aufgaben gefunden.» und die Funktion gibt eine leere Liste zurück. Eine leere Stichworteingabe zeigt alle Aufgaben.

## Speicherung

Die Aufgaben liegen in `aufgaben.json` im Programmordner, unabhängig davon, aus welchem Ordner das Programm gestartet wird.

```json
[
  {
    "uid": "e910da23-dafb-48ea-a17c-9613a1ed07cc",
    "titel": "Projektarbeit abgeben",
    "kurzbeschreibung": "Bericht und Präsentation",
    "wichtigkeit": 5,
    "dringlichkeit": "n",
    "deadline": "18.12.2026 17:00",
    "status": "erledigt"
  }
]
```

### Wann wird gespeichert?

Automatisch nach dem Bestätigen einer neuen Aufgabe, nach dem Bearbeiten, Löschen oder Markieren als erledigt und nach einem Import. Geschrieben wird zuerst in eine Hilfsdatei, damit bei einem Fehler der alte Stand erhalten bleibt.

### Was passiert bei Problemen?

| Situation | Verhalten |
|---|---|
| Datei fehlt | Start mit leerer Liste |
| Datei ist kein gültiges JSON oder keine Liste | Meldung, Sicherung als `aufgaben_defekt.json`, Start mit leerer Liste |
| Eintrag ist fehlerhaft (fehlendes oder unbekanntes Feld, leerer Titel, ungültiger Wert) | Nur dieser Eintrag wird mit einer Warnung übersprungen, das Original wird gesichert |
| uid kommt doppelt vor | Der spätere Eintrag erhält eine neue uid, das Original wird gesichert |
| Es gibt bereits eine andere Sicherung | Die neue wird nummeriert (`aufgaben_defekt_2.json` usw.) |
| Datei ist schreibgeschützt | «Aufgabe konnte nicht gespeichert werden.», die Aufgabe bleibt bis zum Beenden erhalten |

Dateien im Format UTF-8 werden mit und ohne BOM gelesen. `aufgaben.json`, die Sicherungen und `.ics`-Dateien stehen in der `.gitignore` und gelangen nicht ins Repository.

## Kalender

### Export

Jede Aufgabe wird zu einem Termin, der zur Deadline beginnt und 30 Minuten dauert. Die Termine sind nach Score absteigend geordnet.

| Auswahl | Vorgeschlagener Dateiname |
|---|---|
| alle Quadranten | `eisenhower_export.ics` |
| ein Quadrant | `eisenhower_q1.ics` bis `eisenhower_q4.ics` |

Die Endung `.ics` wird bei Bedarf ergänzt, `~` steht für den Benutzerordner. Ohne Pfadangabe landet die Datei in dem Ordner, aus dem das Programm gestartet wurde.

Beispiel einer exportierten Datei:

```text
BEGIN:VCALENDAR
VERSION:2.0
PRODID:-//FHNW//Eisenhower-Aufgabenplaner//DE
CALSCALE:GREGORIAN
BEGIN:VEVENT
UID:e910da23-dafb-48ea-a17c-9613a1ed07cc
DTSTAMP:20261204T132722Z
DTSTART:20261218T170000
DTEND:20261218T173000
SUMMARY:[Q2] Projektarbeit abgeben
DESCRIPTION:Bericht und Präsentation\nWichtigkeit: 5\nDringlichkeit: n
END:VEVENT
END:VCALENDAR
```

### Import

Beim Programmstart kann eine `.ics`-Datei importiert werden. Der Pfad darf in Anführungszeichen stehen oder unter macOS ins Terminal gezogen werden.

| Aus dem Termin | Wird in der Aufgabe zu |
|---|---|
| `SUMMARY` | Titel, ein Präfix `[Q1]` bis `[Q4]` wird entfernt |
| `DESCRIPTION` | Kurzbeschreibung, die Zeilen Wichtigkeit und Dringlichkeit werden abgetrennt |
| `DTSTART` | Deadline. Weltzeit wird in die lokale Zeit umgerechnet, ganztägige Termine erhalten 23:59 |
| `UID` | uid |

- Fehlen Wichtigkeit und Dringlichkeit, werden sie **einmal pro Import** erfragt und gelten für alle neuen Termine ohne Angaben.
- Neue Aufgaben erhalten den Status «offen».
- **Bekannte UID:** Titel, Kurzbeschreibung und Deadline der bestehenden Aufgabe werden aktualisiert, Wichtigkeit, Dringlichkeit und Status bleiben.
- **Unbekannte UID, aber gleicher Titel und gleiche Deadline:** Die Anwendung fragt, ob trotzdem angelegt werden soll.
- Fehlerhafte Termine werden einzeln mit einer Warnung übersprungen.
- Erinnerungen innerhalb eines Termins werden ignoriert.
- Am Ende erscheint eine Bilanz, zum Beispiel «3 neu, 0 aktualisiert, 1 übersprungen.»

## Meldungen der Anwendung

| Meldung | Bedeutung |
|---|---|
| Aufgabe erfolgreich gespeichert. | Die Änderung steht in `aufgaben.json` |
| Aufgabe konnte nicht gespeichert werden. | Die Datei lässt sich nicht schreiben, Rechte prüfen |
| Die gespeicherten Aufgaben konnten nicht gelesen werden. | `aufgaben.json` ist beschädigt und wurde gesichert |
| Warnung: Eintrag … wird übersprungen. | Ein einzelner Eintrag in der Datei ist fehlerhaft |
| Keine Aufgaben gefunden. | Es gibt keine Aufgaben oder keinen Treffer |
| Datei nicht gefunden: … | Der Pfad zur Kalenderdatei stimmt nicht |
| Die Datei konnte nicht gelesen werden. Import abgebrochen. | Zum Beispiel ein Ordner statt einer Datei oder eine falsche Zeichenkodierung |
| Keine gültige ICS-Datei – Import abgebrochen. | Die Datei ist keine Kalenderdatei |
| Keine Aufgaben vorhanden – Export abgebrochen. | Es gibt nichts zu exportieren |
| Die Kalenderdatei konnte nicht geschrieben werden. | Ordner fehlt oder keine Schreibrechte |
| Export abgebrochen. | Die vorhandene Datei sollte nicht überschrieben werden |

## Datenmodell

| Feld | Format / Werte | Erfasst durch | Verwendet in |
|---|---|---|---|
| uid | Eindeutige Kennung, unveränderlich | Datenspeicherung (automatisch) | KA1–KA3 |
| Titel | Text, Pflicht | Frontend | FE3, FI3, KA1–KA3 |
| Kurzbeschreibung | Text, optional | Frontend | FE3, FI3, KA1–KA3 |
| Wichtigkeit | Ganzzahl 1–5 | Frontend | SC1–SC3, KA1–KA3 |
| Dringlichkeit | j / n | Frontend | SC1–SC3, KA1–KA3 |
| Deadline | TT.MM.JJJJ und HH:MM, Pflicht | Frontend | SC1–SC3, FI2, KA1–KA3 |
| Status | offen / erledigt (Standard: offen) | Frontend (FE2, FE3) | FE3, FI2, KA1 |
| Quadrant | 1 Sofort erledigen, 2 Planen, 3 Delegieren, 4 Eliminieren | Scoreberechnung | FE3, FI1, KA2, KA4 |
| Score | Ganzzahl 0–100 | Scoreberechnung | FE3, FI1, KA2, KA4 |
| Begründung | Kurzer Text | Scoreberechnung | FE3 |

### Feldnamen im Code

| Feld im Code | Typ und Werte |
|---|---|
| `uid` | Text, wird beim Speichern oder Importieren vergeben und nie verändert |
| `titel` | Text, Pflicht |
| `kurzbeschreibung` | Text, darf leer sein |
| `wichtigkeit` | Ganzzahl 1–5 |
| `dringlichkeit` | `"j"` oder `"n"` |
| `deadline` | Text im Format `TT.MM.JJJJ HH:MM` |
| `status` | `"offen"` (Standard) oder `"erledigt"` |
| `quadrant` | Ganzzahl 1–4, berechnet |
| `score` | Ganzzahl 0–100, berechnet |
| `begruendung` | Text, berechnet |

### Abbildung auf die Dateien

| Feld | aufgaben.json (US-KA1) | .ics-Datei (US-KA2, US-KA3) |
|---|---|---|
| uid | uid | UID |
| Titel | Titel | SUMMARY im Format [Q&lt;n>] &lt;Titel> |
| Kurzbeschreibung | Kurzbeschreibung | DESCRIPTION (Textteil) |
| Wichtigkeit | Wichtigkeit | DESCRIPTION, Zeile «Wichtigkeit: &lt;1-5>» |
| Dringlichkeit | Dringlichkeit | DESCRIPTION, Zeile «Dringlichkeit: &lt;j/n>» |
| Deadline | Deadline als TT.MM.JJJJ HH:MM | DTSTART (lokale Zeit), DTEND = DTSTART + 30 Minuten |
| Status | Status | nicht exportiert |
| Quadrant | nicht gespeichert, beim Laden neu berechnet | Präfix [Q&lt;n>] in SUMMARY |
| Score | nicht gespeichert, beim Laden neu berechnet | nicht exportiert, bestimmt die Reihenfolge |
| Begründung | nicht gespeichert, beim Laden neu berechnet | nicht exportiert |

## Aufbau des Projekts

| Datei | Inhalt |
|---|---|
| `main.py` | Programmstart, Hauptmenü, Filtermenü und Anzeige |
| `frontend.py` | Dialoge zum Erfassen und Verwalten |
| `score/score.py` | Scoreberechnung und Sortierung nach Score |
| `score/test_score.py` | Unit Tests der Scoreberechnung |
| `filter.py` | Filter nach Quadrant, Deadline und Stichwort |
| `speicherung.py` | Speichern und Laden von `aufgaben.json` |
| `kalender.py` | Export und Import von `.ics`-Dateien |
| `Gemeinsames Datenmodell.docx` | Felder und Formate einer Aufgabe |

### Zusammenspiel

- `main.py` lädt die Aufgaben und steuert die Menüs.
- `frontend.py` fragt die Angaben ab und nutzt dafür die Scoreberechnung, die Filter und die Speicherung.
- `kalender.py` verwendet für den Export eines Quadranten den Filter aus `filter.py` und für den Import die Eingabeprüfungen aus `frontend.py`.
- `score/score.py` ist von allen anderen Dateien unabhängig.

Eine Aufgabe ist im Programm ein Dictionary, die Aufgabenliste eine Liste solcher Dictionaries. Alle Teilbereiche arbeiten mit denselben Schlüsseln.

## Tests

Die Tests der Scoreberechnung werden im Hauptverzeichnis ausgeführt:

```bash
python3 score/test_score.py
```

Bei Erfolg erscheint `Alle Tests bestanden.`

## Abweichungen und Einschränkungen

| Thema | Stand |
|---|---|
| Ablauf nach dem Import (US-KA3) | Es erscheint das Hauptmenü, die Erfassung startet nicht automatisch |
| Zeitpunkt der Exportfrage (US-KA2) | Beim Beenden des Programms, zusätzlich über das Hauptmenü |
| Eingabe von Datum und Uhrzeit (US-SC2) | Einstellige Werte werden angenommen |
| Gleiche Scores (US-SC3) | Bei weit entfernten, nahe beieinanderliegenden Deadlines möglich |
| Kalenderprogramme (US-KA2) | Der Import in Apple Kalender, Google Calendar und Outlook ist noch zu prüfen |
| Windows | Noch nicht geprüft |
| Kurzbeschreibung bearbeiten | Sie lässt sich ändern, aber nicht leeren |
| Termine mit Zeitzonenangabe (`TZID`) | Die Uhrzeit wird unverändert als lokale Zeit übernommen |
| Lange Zeilen in der `.ics`-Datei | Werden beim Export nicht umbrochen |

---

## User Stories

Die folgenden User Stories und Akzeptanzkriterien sind die Grundlage des Projekts. Unter jeder Story steht, wo sie im Code umgesetzt ist.

| Teilbereich | User Stories |
|---|---|
| Frontend | US-FE1 Rückmeldungen, US-FE2 Erfassung, US-FE3 Überprüfen und verwalten |
| Scoreberechnung | US-SC1 Kategorisierung, US-SC2 Ungültige Eingaben, US-SC3 Score |
| Filter | US-FI1 Quadrant, US-FI2 Deadline, US-FI3 Stichwort |
| Kalender und Datenspeicherung | US-KA1 Speichern, US-KA2 Export, US-KA3 Import, US-KA4 Quadrant exportieren |

### Frontend

*Verantwortlich: Alice*

#### US-FE1: Verständliche Rückmeldungen der Anwendung

> Als Benutzer möchte ich nach einer Aktion eine verständliche Rückmeldung erhalten, damit ich erkenne, ob meine Aktion erfolgreich ausgeführt wurde oder ob weitere Schritte erforderlich sind.

**Akzeptanzkriterien**

- Wenn eine Aufgabe erfolgreich gespeichert wurde, erscheint die Meldung «Aufgabe erfolgreich gespeichert».
- Wenn eine Aufgabe nicht gespeichert werden konnte, erscheint die Meldung «Aufgabe konnte nicht gespeichert werden». Das Programm bleibt weiterhin bedienbar.
- Nach dem Speichern kann der Benutzer auswählen, ob eine weitere Aufgabe erfasst, eine bestehende Aufgabe verwaltet (US-FE3) oder die Aufgabenerfassung beendet werden soll.
- Wenn eine Eingabe ungültig ist, wird eine entsprechende Fehlermeldung angezeigt und die Frage erneut gestellt, ohne dass das Programm abbricht.
- Fehler, welche die Score-Berechnung meldet (US-SC2), werden vom Frontend abgefangen und als verständliche Meldung angezeigt, z. B. «Die Deadline muss im Format TT.MM.JJJJ und HH:MM angegeben werden.»
- Die Rückmeldungen enthalten keine technischen Python Fehlermeldungen.

**Umsetzung:** `frontend.py` (`speichere_und_melde`, `frage_ja_nein`, alle `frage_...`-Funktionen), `main.py` (`erfassung`, `filtermenu`)

#### US-FE2: Geführte und verständliche Aufgabenerfassung

> Als Benutzer möchte ich bei der Erfassung einer neuen Aufgabe durch einen schrittweisen Dialog geführt werden und bei Bedarf Erklärungen erhalten, damit ich meine Aufgaben auch ohne Vorkenntnisse des Eisenhower Modells beurteilen kann.

**Akzeptanzkriterien**

- Die Anwendung fragt nacheinander nach Titel, Kurzbeschreibung (optional, mit Enter überspringbar), Wichtigkeit, Dringlichkeit, Datum der Deadline (TT.MM.JJJJ) und Uhrzeit der Deadline (HH:MM).
- Die Wichtigkeit wird auf einer Skala von 1 (unwichtig) bis 5 (sehr wichtig) eingegeben. Die Frage zur Dringlichkeit wird mit j (Ja) oder n (Nein) beantwortet.
- Datum und Uhrzeit der Deadline sind Pflichtangaben. Eine leere oder ungültige Eingabe (z. B. 31.02.2026 oder 25:00) wird abgelehnt und die Frage erneut gestellt.
- Eine manuelle Priorität wird nicht abgefragt. Die Priorisierung erfolgt ausschliesslich über den Score (US-SC3).
- Neue Aufgaben erhalten automatisch den Status «offen».
- Bei der Eingabe h wird zur jeweiligen Frage nach Wichtigkeit oder Dringlichkeit ein Hilfetext mit einer Erklärung und einem Beispiel angezeigt.
- Nach dem Aufrufen der Hilfe wird dieselbe Frage erneut angezeigt, ohne dass die Eingabe h als Antwort gespeichert wird.
- Wenn alle Angaben erfasst wurden, wird die Zusammenfassung gemäss US-FE3 angezeigt.

**Umsetzung:** `frontend.py` (`frage_alle_felder`, `frage_titel`, `frage_kurzbeschreibung`, `frage_wichtigkeit`, `frage_dringlichkeit`, `frage_deadline`)

#### US-FE3: Aufgaben überprüfen, bestätigen und verwalten

> Als Benutzer möchte ich vor dem Speichern einer Aufgabe eine Zusammenfassung meiner Angaben überprüfen und diese bestätigen oder korrigieren können und bestehende Aufgaben später bearbeiten, löschen oder als erledigt markieren können, damit ich fehlerhafte Eingaben rechtzeitig erkenne und meine Aufgabenliste aktuell halte.

**Akzeptanzkriterien**

- Vor dem Speichern werden Titel, Kurzbeschreibung, Wichtigkeit, Dringlichkeit, Deadline (Datum und Uhrzeit), Eisenhower-Quadrant, Score und die Begründung der Einteilung (US-SC3) angezeigt.
- Mit der Auswahl 1 kann der Benutzer die Angaben bestätigen und die Speicherung auslösen.
- Bei Auswahl 2 werden alle Eingabefelder erneut abgefragt. Die bisherigen Werte werden angezeigt und können durch neue Eingaben ersetzt oder mit Enter unverändert übernommen werden.
- Nach einer Korrektur wird die aktualisierte Zusammenfassung mit dem neu berechneten Eisenhower-Quadranten und Score angezeigt.
- Mit der Auswahl 3 kann die Erfassung abgebrochen werden, ohne die Aufgabe zu speichern.
- Bei einer ungültigen Auswahl wird die Meldung «Ungültige Auswahl. Bitte 1, 2 oder 3 eingeben.» angezeigt und die Frage erneut gestellt.
- Wählt der Benutzer nach dem Speichern «bestehende Aufgabe verwalten» (US-FE1), werden alle Aufgaben nummeriert mit Titel, Deadline, Quadrant, Score und Status angezeigt, nach Score absteigend sortiert (US-SC3). Vorher kann die Liste mit einem Filter aus US-FI1 bis US-FI3 eingegrenzt werden.
- Der Benutzer wählt eine Aufgabe über ihre Nummer aus. Danach stehen zur Auswahl: 1 = Bearbeiten, 2 = Löschen, 3 = Als erledigt markieren, 4 = Zurück.
- Beim Bearbeiten werden alle Eingabefelder wie bei der Korrektur (Auswahl 2) erneut abgefragt. Quadrant und Score werden neu berechnet, die uid der Aufgabe (US-KA1) bleibt unverändert.
- Beim Löschen erscheint die Rückfrage «Aufgabe «&lt;Titel>» wirklich löschen? (j/n)». Bei j wird die Aufgabe entfernt, bei n bleibt sie unverändert.
- Beim Markieren als erledigt wechselt der Status von «offen» zu «erledigt». Die Aufgabe bleibt gespeichert, erscheint aber im Filter «überfällig» (US-FI2) nicht mehr.
- Nach jedem Bearbeiten, Löschen oder Markieren wird die Aufgabenliste automatisch gespeichert (US-KA1) und eine Rückmeldung gemäss US-FE1 angezeigt.
- Gegeben, es sind keine Aufgaben vorhanden oder der Filter trifft auf keine Aufgabe zu, wenn der Benutzer eine Aufgabe verwalten will, dann erscheint die Meldung «Keine Aufgaben gefunden.» und die Anwendung kehrt zur Auswahl nach dem Speichern (US-FE1) zurück.
- Gegeben, der Benutzer gibt eine Nummer ein, die zu keiner Aufgabe gehört, oder eine Auswahl ausserhalb von 1 bis 4, wenn die Eingabe geprüft wird, dann erscheint eine Fehlermeldung und die Frage wird erneut gestellt.

**Umsetzung:** `frontend.py` (`erfasse_aufgabe`, `zeige_zusammenfassung`, `verwalte_aufgaben`, `frage_vorfilter`, `waehle_aufgabe`)

### Scoreberechnung

*Verantwortlich: Matthias*

#### US-SC1: Kategorisierung nach Eisenhower

> Als Benutzer möchte ich, dass jede erfasste Aufgabe automatisch einem Quadranten der Eisenhower-Matrix zugeordnet wird, damit ich sofort sehe, wie ich damit umgehen soll (erledigen, planen, delegieren, eliminieren).

**Akzeptanzkriterien**

- Eine Aufgabe gilt als wichtig, wenn die Wichtigkeit 3 oder höher ist (Skala 1–5).
- Eine Aufgabe gilt als dringend, wenn der Benutzer die Dringlichkeit mit j beantwortet hat oder die Deadline in höchstens 48 Stunden erreicht bzw. bereits überschritten ist.
- Gegeben Wichtigkeit 4, Dringlichkeit j und Deadline in 10 Tagen, wenn die Berechnung läuft, dann ist das Ergebnis Quadrant 1 «Sofort erledigen».
- Gegeben Wichtigkeit 4, Dringlichkeit n und Deadline in 24 Stunden, dann ist das Ergebnis Quadrant 1 «Sofort erledigen», weil die nahe Deadline die Aufgabe dringend macht.
- Gegeben Wichtigkeit 4, Dringlichkeit n und Deadline in 10 Tagen, dann ist das Ergebnis Quadrant 2 «Planen».
- Gegeben Wichtigkeit 2, Dringlichkeit j und Deadline in 10 Tagen, dann ist das Ergebnis Quadrant 3 «Delegieren».
- Gegeben Wichtigkeit 1, Dringlichkeit n und Deadline in 10 Tagen, dann ist das Ergebnis Quadrant 4 «Eliminieren».
- Jeder gültige Input führt zu genau einem Quadranten. Die Grenzwerte (Wichtigkeit = 3, Deadline in genau 48 Stunden) sind eindeutig definiert und getestet.
- Gleiche Eingabewerte ergeben immer den gleichen Quadranten, unabhängig von Titel oder Reihenfolge der Aufgaben.
- Für alle vier Quadranten und die Grenzwerte gibt es Unit Tests, und diese laufen durch.

**Umsetzung:** `score/score.py` (`berechne`, `ist_dringend`, `bestimme_quadrant`), Tests in `score/test_score.py`

#### US-SC2: Umgang mit ungültigen Eingaben

> Als Benutzer möchte ich bei fehlenden oder ungültigen Angaben eine verständliche Rückmeldung erhalten, damit ich meine Eingabe korrigieren kann und die Berechnung und damit auch das Programm nicht abstürzt.

**Akzeptanzkriterien**

- Die Berechnung stellt eine klar definierte Funktion bereit (z. B. berechne_kategorie(wichtigkeit, dringend, deadline)), deren Parameter und Rückgabewerte (Quadrant, Score, Begründung) mit dem Frontend abgesprochen und dokumentiert sind.
- Gegeben eine Wichtigkeit ausserhalb von 1–5 (z. B. 0, 7 oder «abc»), dann wirft die Berechnung einen definierten Fehler (z. B. ValueError) mit einer sprechenden Meldung. Es gibt keinen Absturz und kein falsches Ergebnis.
- Gegeben eine Dringlichkeit, die nicht Ja oder Nein ist, dann wird dies ebenfalls als definierter Fehler gemeldet.
- Gegeben eine fehlende Deadline, eine Deadline ohne Uhrzeit oder eine Deadline in ungültigem Format (nicht TT.MM.JJJJ HH:MM), dann wird dies als definierter Fehler gemeldet.
- Gegeben eine Deadline in der Vergangenheit, dann wird diese als dringend eingestuft.
- Die Berechnung gibt selbst nichts auf der Konsole aus. Sie meldet Fehler nur an den Aufrufer, und das Frontend zeigt die Meldung dem Benutzer an (US-FE1).
- Für jeden Fehlerfall gibt es einen Unit Test.

**Umsetzung:** `score/score.py` (`pruefe_wichtigkeit`, `pruefe_dringlichkeit`, `lese_deadline`)

> **Hinweis zur Umsetzung:** Tag, Monat, Stunde und Minute dürfen auch einstellig eingegeben werden (`1.1.2027 9:05`). Das Jahr muss vierstellig sein.

#### US-SC3: Nachvollziehbarer Score

> Als Benutzer möchte ich sehen, welchen Score eine Aufgabe erhalten hat und warum sie in einem bestimmten Quadranten gelandet ist, damit ich der Einteilung vertrauen und Aufgaben innerhalb eines Quadranten priorisieren kann.

**Akzeptanzkriterien**

- Die Berechnung liefert neben dem Quadranten einen ganzzahligen Score von 0 bis 100 zurück.
- Der Score berücksichtigt Wichtigkeit, Dringlichkeit und die verbleibende Zeit bis zur Deadline (Datum und Uhrzeit).
- Der Score ist die einzige Priorisierung der Anwendung. Eine manuelle Priorität wird nicht erfasst.
- Die Berechnung liefert eine kurze Begründung mit (z. B. «Wichtig (4/5), dringend (Deadline in 20 Stunden)»).
- Innerhalb desselben Quadranten hat eine wichtigere Aufgabe oder eine Aufgabe mit früherer Deadline einen höheren Score.
- Aufgaben lassen sich anhand des Scores absteigend sortieren.
- Die Score-Formel ist im Code bzw. in der Dokumentation beschrieben.

**Umsetzung:** `score/score.py` (`berechne_zeitpunkte`, `berechne_score`, `erstelle_begruendung`, `sortiere_nach_score`), Formel unter [Scoreberechnung](#scoreberechnung)

> **Hinweis zur Umsetzung:** Der Score ist eine ganze Zahl. Liegen zwei weit entfernte Deadlines nahe beieinander, können sie denselben Score erhalten.

### Filter

*Verantwortlich: Nikola*

#### US-FI1: Aufgaben nach Eisenhower-Quadrant filtern

> Als Benutzer möchte ich meine Aufgaben nach Eisenhower-Quadrant filtern können, damit ich gezielt nur Aufgaben aus einem bestimmten Quadranten sehe.

**Akzeptanzkriterien**

- Der Benutzer kann einen Quadranten durch Eingabe einer Zahl von 1 bis 4 auswählen. Die Nummerierung entspricht US-SC1.
- Es werden nur Aufgaben angezeigt, die dem gewählten Quadranten entsprechen.
- Die angezeigten Aufgaben sind nach Score (US-SC3) absteigend sortiert.
- Die gespeicherten Aufgaben werden durch den Filter nicht verändert.
- Gegeben, es existieren fünf Aufgaben, davon zwei in Q1, wenn der Benutzer nach Quadrant 1 filtert, dann werden genau diese zwei Aufgaben angezeigt.
- Gegeben, der Benutzer gibt einen Wert ausserhalb von 1 bis 4 oder einen ungültigen Wert ein, wenn die Eingabe geprüft wird, dann erscheint eine Fehlermeldung und die Auswahl wird erneut abgefragt.
- Gegeben, keine Aufgabe gehört zum gewählten Quadranten, wenn der Filter angewendet wird, dann erscheint die Meldung «Keine Aufgaben gefunden.»

**Umsetzung:** `filter.py` (`filter_nach_quadrant`)

#### US-FI2: Aufgaben nach Deadline filtern

> Als Benutzer möchte ich meine Aufgaben nach Deadline filtern können, damit ich überfällige oder bis zu einem bestimmten Datum fällige Aufgaben schnell erkenne.

**Akzeptanzkriterien**

- Der Benutzer kann zwischen folgenden Filtermöglichkeiten wählen: 1 = überfällige Aufgaben; 2 = Aufgaben bis zu einem bestimmten Datum.
- Beim Filter «überfällig» werden nur offene Aufgaben angezeigt, deren Deadline (Datum und Uhrzeit) vor dem aktuellen Zeitpunkt liegt.
- Beim Filter «bis zu einem bestimmten Datum» gibt der Benutzer ein Datum im Format TT.MM.JJJJ ein. Angezeigt werden alle Aufgaben mit Deadline bis und mit diesem Datum (23:59 Uhr).
- Die gespeicherten Aufgaben werden durch den Filter nicht verändert.
- Gegeben, eine offene Aufgabe hat die Deadline 01.10.2026, 17:00 Uhr und der aktuelle Zeitpunkt ist 08.10.2026, 10:00 Uhr, wenn der Benutzer nach überfälligen Aufgaben filtert, dann wird diese Aufgabe angezeigt.
- Gegeben, eine offene Aufgabe hat die Deadline 08.10.2026, 08:00 Uhr und der aktuelle Zeitpunkt ist 08.10.2026, 10:00 Uhr, wenn der Benutzer nach überfälligen Aufgaben filtert, dann wird diese Aufgabe angezeigt.
- Gegeben, der Benutzer gibt beim Datumsfilter ein ungültiges Datum wie 31.02.2026 ein, wenn die Eingabe geprüft wird, dann wird das Datum abgelehnt und erneut abgefragt.
- Gegeben, keine Aufgabe entspricht den gewählten Deadline-Kriterien, wenn der Filter angewendet wird, dann erscheint die Meldung «Keine Aufgaben gefunden.»

**Umsetzung:** `filter.py` (`filter_nach_deadline`)

#### US-FI3: Aufgaben nach Stichwort im Titel oder in der Kurzbeschreibung filtern

> Als Benutzer möchte ich Aufgaben anhand eines Stichworts im Titel oder in der Kurzbeschreibung filtern können, damit ich bestimmte Aufgaben auch dann schnell wiederfinde, wenn das gesuchte Stichwort nicht im Titel steht.

**Akzeptanzkriterien**

- Der Benutzer kann ein Stichwort eingeben.
- Es werden nur Aufgaben angezeigt, bei denen das eingegebene Stichwort entweder im Titel oder in der Kurzbeschreibung vorkommt.
- Gross- und Kleinschreibung werden bei der Suche nicht berücksichtigt.
- Das Stichwort darf auch nur ein Teil eines Wortes oder Satzes sein.
- Die gespeicherten Aufgaben werden durch die Suche nicht verändert.
- Gegeben, eine Aufgabe hat den Titel «Projektarbeit» und die Kurzbeschreibung «Präsentation vorbereiten», wenn der Benutzer nach «präsentation» sucht, dann wird diese Aufgabe angezeigt.
- Gegeben, eine Aufgabe hat den Titel «Steuererklärung vorbereiten», wenn der Benutzer nach «steuer» sucht, dann wird diese Aufgabe angezeigt.
- Gegeben, keine Aufgabe enthält das eingegebene Stichwort im Titel oder in der Kurzbeschreibung, wenn der Filter angewendet wird, dann erscheint die Meldung «Keine Aufgaben gefunden.»

**Umsetzung:** `filter.py` (`filter_nach_stichwort`)

### Kalender und Datenspeicherung

*Verantwortlich: Huy*

#### US-KA1: Aufgaben dauerhaft speichern

> Als Benutzer möchte ich meine Aufgaben beim Beenden der Anwendung gespeichert und beim nächsten Start wieder geladen bekommen, damit ich jederzeit mit dem aktuellen Stand weiterarbeiten kann, ohne meine Aufgaben neu zu erfassen.

**Akzeptanzkriterien**

- Die Aufgabenliste wird in der Datei aufgaben.json im Programmverzeichnis gehalten. Das Format JSON wird gewählt, weil Kurzbeschreibungen Kommas, Semikolons und Zeilenumbrüche enthalten dürfen, die eine einfache CSV-Datei zerstören würden.
- Gespeichert werden je Aufgabe die Felder uid, Titel, Kurzbeschreibung, Wichtigkeit, Dringlichkeit, Deadline und Status. Die Deadline wird im selben Format abgelegt, in dem sie erfasst wird: TT.MM.JJJJ HH:MM.
- Quadrant, Score und Begründung werden nicht gespeichert. Sie werden beim Laden für jede Aufgabe über die Berechnungsfunktion aus US-SC1 neu ermittelt, weil sie sich laut US-SC1 und US-SC3 allein durch Zeitablauf ändern.
- Jede neue Aufgabe erhält beim Anlegen eine uid, die eindeutig ist und danach nie mehr verändert wird.
- Gespeichert wird automatisch nach jeder Änderung an der Aufgabenliste: nach dem Bestätigen einer neuen Aufgabe (US-FE3), nach dem Bearbeiten, Löschen oder Markieren als erledigt (US-FE3) und nach einem Import (US-KA3). Der Benutzer muss nie selbst speichern.
- Der Erfolg wird nach US-FE1 gemeldet: «Aufgabe erfolgreich gespeichert». Schlägt das Schreiben fehl, erscheint «Aufgabe konnte nicht gespeichert werden», die Aufgabe bleibt in der laufenden Sitzung erhalten und das Programm bleibt bedienbar.
- Beim Start liest die Anwendung aufgaben.json und zeigt die geladenen Aufgaben über die bestehenden Anzeige- und Filterfunktionen (US-FI1 bis US-FI3) an.
- Gegeben aufgaben.json existiert nicht, wenn die Anwendung startet, dann startet sie mit einer leeren Aufgabenliste ohne Fehlermeldung, und die Datei wird beim ersten Speichern angelegt.
- Gegeben aufgaben.json enthält kein gültiges JSON, wenn die Anwendung startet, dann erscheint «Die gespeicherten Aufgaben konnten nicht gelesen werden.», die beschädigte Datei wird als aufgaben_defekt.json gesichert, die Anwendung startet mit leerer Liste und stürzt nicht ab.
- Gegeben ein einzelner Eintrag in der Datei hat keine uid, ein unbekanntes Feld oder eine Deadline in ungültigem Format, wenn die Datei geladen wird, dann wird nur dieser Eintrag mit einer Warnung übersprungen und alle übrigen Aufgaben werden geladen.
- Gegeben eine Aufgabe wurde erfasst und die Anwendung wurde beendet, wenn sie neu gestartet wird, dann ist die Aufgabe mit unveränderter uid und unverändertem Status vorhanden.
- Gegeben eine Aufgabe mit Deadline in 60 Stunden wurde gespeichert und liegt beim nächsten Start nur noch 20 Stunden in der Zukunft, wenn die Anwendung startet, dann zeigt sie den neu berechneten Quadranten und Score an und nicht die Werte vom letzten Programmlauf.
- Gegeben die Datei kann nicht geschrieben werden, zum Beispiel wegen fehlender Schreibrechte, wenn gespeichert wird, dann erscheint eine verständliche Meldung nach US-FE1 ohne technische Python-Fehlermeldung.

**Umsetzung:** `speicherung.py` (`lade_aufgaben`, `speichere_aufgaben`, `pruefe_eintrag`, `neue_uid`, `sicherungsziel`)

#### US-KA2: Aufgaben als ICS-Datei exportieren

> Als Benutzer möchte ich meine Aufgaben als .ics-Datei exportieren, damit ich sie im Kalender meiner Wahl (Apple Kalender, Google Calendar oder Outlook) neben meinen übrigen Terminen sehe.

**Akzeptanzkriterien**

- Wenn der Benutzer die Aufgabenerfassung beendet (US-FE1), fragt die Anwendung «Aufgaben als Kalenderdatei (.ics) exportieren? (j/n)». Bei n wird die Anwendung ohne Export beendet.
- Bei j fragt die Anwendung in dieser Reihenfolge: zuerst die Auswahl des Quadranten (US-KA4), danach den Dateinamen, zuletzt gegebenenfalls die Rückfrage zum Überschreiben.
- Die Anwendung schlägt einen Dateinamen vor, der zur gewählten Auswahl passt, und übernimmt ihn bei leerer Eingabe. Ohne Einschränkung lautet der Vorschlag eisenhower_export.ics.
- Existiert die Datei bereits, erscheint die Rückfrage «Datei überschreiben? (j/n)». Bei n wird der Export ohne Änderung abgebrochen.
- Jede Aufgabe wird als genau ein VEVENT geschrieben. Die Zuordnung der Felder entspricht der Tabelle «Abbildung des Datenmodells auf die Dateien».
- DTSTART enthält Datum und Uhrzeit der Deadline im Format JJJJMMTTTHHMMSS ohne Zeitzonenangabe, wird also als lokale Zeit geschrieben. DTEND liegt 30 Minuten nach DTSTART, damit der Termin im Kalender sichtbar ist.
- SUMMARY hat das Format [Q&lt;n>] &lt;Titel>; die Quadrantennummer entspricht der Nummerierung aus US-SC1.
- DESCRIPTION enthält die Kurzbeschreibung und darunter die Zeilen Wichtigkeit: &lt;1-5> und Dringlichkeit: &lt;j/n>, damit eine selbst exportierte Datei über US-KA3 vollständig wieder eingelesen werden kann.
- Die Datei beginnt mit BEGIN:VCALENDAR, VERSION:2.0, PRODID:-//FHNW//Eisenhower-Aufgabenplaner//DE und CALSCALE:GREGORIAN und endet mit END:VCALENDAR. Jedes VEVENT enthält UID und DTSTAMP.
- Als UID wird die uid der Aufgabe aus US-KA1 verwendet, damit ein zweiter Export denselben Termin im Kalender wiedererkennt.
- Alle Zeilen werden mit CRLF abgeschlossen.
- In Textfeldern werden Sonderzeichen maskiert: aus einem Backslash wird `\\`, aus einem Semikolon `\;`, aus einem Komma `\,` und aus einem Zeilenumbruch `\n`.
- Die Aufgaben werden nach Score absteigend (US-SC3) verarbeitet, damit die Kontrollausgabe dieselbe Reihenfolge hat wie die Anzeige in US-FI1.
- Die Erfolgsmeldung hat einheitlich das Format «&lt;Anzahl> Aufgaben (&lt;Auswahl>) nach &lt;Dateiname> exportiert.», wobei &lt;Auswahl> entweder «alle Quadranten» oder den gewählten Quadranten nennt.
- Gegeben die Liste enthält 5 Aufgaben und es wird keine Einschränkung gewählt, wenn der Export ausgeführt wird, dann enthält die Datei genau 5 Zeilen BEGIN:VEVENT und es erscheint «5 Aufgaben (alle Quadranten) nach eisenhower_export.ics exportiert.»
- Gegeben die Aufgabenliste ist leer, wenn der Export ausgeführt wird, dann wird keine Datei erstellt und es erscheint «Keine Aufgaben vorhanden – Export abgebrochen.»
- Gegeben eine Aufgabe besitzt entgegen dem Datenmodell keine gültige Deadline, wenn exportiert wird, dann wird nur diese Aufgabe mit einer Warnung übersprungen und der Export läuft für die übrigen Aufgaben weiter.
- Gegeben die Datei kann nicht geschrieben werden, wenn der Export ausgeführt wird, dann erscheint eine verständliche Meldung gemäss US-FE1 ohne technische Python-Fehlermeldung, und das Programm bleibt bedienbar.
- Gegeben die exportierte Datei, wenn sie in Apple Kalender importiert wird, dann erscheint jede Aufgabe als Termin zum Zeitpunkt ihrer Deadline. Die Datei enthält keine herstellerspezifischen Erweiterungen; der Import in Google Calendar und Outlook wird zusätzlich geprüft.

**Umsetzung:** `kalender.py` (`exportiere_ics`, `erstelle_termin`, `maskiere`, `frage_dateiname`)

> **Hinweis zur Umsetzung:** Die Exportfrage erscheint beim Beenden des Programms (Auswahl 0). Zusätzlich ist der Export jederzeit über das Hauptmenü (Auswahl 4) möglich. Der Import in Apple Kalender, Google Calendar und Outlook ist noch zu prüfen.

#### US-KA3: ICS-Datei importieren, ohne Duplikate zu erzeugen

> Als Benutzer möchte ich eine .ics-Datei in die Anwendung importieren und dieselbe Datei auch mehrfach einlesen können, damit ich bestehende Termine als Aufgaben übernehmen kann, ohne dass doppelte Einträge entstehen.

**Akzeptanzkriterien**

- Beim Start fragt die Anwendung nach dem Laden der gespeicherten Aufgaben (US-KA1): «Kalenderdatei (.ics) importieren? (j/n)». Bei n beginnt direkt die Aufgabenerfassung (US-FE2).
- Bei j fragt die Anwendung nach dem Pfad der .ics-Datei. Nach Abschluss des Imports beginnt die Aufgabenerfassung (US-FE2).
- Gegeben der eingegebene Pfad existiert nicht, wenn der Import gestartet wird, dann erscheint «Datei nicht gefunden: &lt;Pfad>» gemäss US-FE1, das Programm stürzt nicht ab und fährt ohne Import mit der Aufgabenerfassung fort.
- Gegeben die Datei enthält keine Zeile BEGIN:VCALENDAR, wenn sie eingelesen wird, dann erscheint «Keine gültige ICS-Datei – Import abgebrochen.»
- Je VEVENT werden übernommen: SUMMARY als Titel (ein vorhandenes Präfix [Q1] bis [Q4] wird entfernt), DESCRIPTION als Kurzbeschreibung, DTSTART als Deadline und UID als uid der Aufgabe.
- Aus DESCRIPTION werden die Markierungszeilen Wichtigkeit: und Dringlichkeit: abgetrennt, bevor der Rest als Kurzbeschreibung übernommen wird. Sie dürfen nicht Teil der Kurzbeschreibung werden, sonst wächst diese bei jedem Export-Import-Zyklus an.
- DTSTART mit Uhrzeit wird mit Datum und Uhrzeit übernommen. Ein ganztägiger Termin aus einem fremden Kalender (VALUE=DATE) erhält die Uhrzeit 23:59, passend zur Auslegung des Datumsfilters in US-FI2.
- Enthält DESCRIPTION die Zeilen Wichtigkeit: und Dringlichkeit:, werden diese Werte übernommen. Das ist der Fall bei einer zuvor selbst exportierten Datei.
- Fehlen diese Zeilen, fragt die Anwendung einmalig zu Beginn des Imports nach einer Wichtigkeit (1 bis 5) und einer Dringlichkeit (j/n), die für alle Termine dieses Imports gilt. Die Eingaben werden wie in US-FE2 geprüft.
- Quadrant, Score und Begründung werden für jede importierte Aufgabe über die Berechnungsfunktion aus US-SC1 ermittelt und nicht aus der Datei übernommen.
- Jede importierte Aufgabe erhält den Status «offen», wie in US-FE2 für neue Aufgaben festgelegt.
- Nach dem Import wird die Aufgabenliste gemäss US-KA1 automatisch gespeichert.
- Die Maskierungen `\\`, `\;`, `\,` und `\n` werden beim Einlesen zurück in Backslash, Semikolon, Komma und einen Zeilenumbruch übersetzt.
- Duplikatschutz: Ist die UID eines VEVENT in der Aufgabenliste bereits vorhanden, wird keine neue Aufgabe angelegt. Stattdessen werden Titel, Kurzbeschreibung und Deadline der bestehenden Aufgabe aktualisiert und Quadrant und Score neu berechnet.
- Ist die UID unbekannt, stimmen aber Titel und Deadline mit einer bestehenden Aufgabe überein, erscheint die Rückfrage «Ähnliche Aufgabe vorhanden: &lt;Titel> (&lt;Deadline>). Trotzdem anlegen? (j/n)».
- Nach jedem Import gibt die Anwendung eine Bilanz aus, zum Beispiel «3 neu, 0 aktualisiert, 1 übersprungen.»
- Gegeben eine Datei mit 3 bisher unbekannten Terminen, wenn sie importiert wird, dann enthält die Aufgabenliste 3 zusätzliche Aufgaben und es erscheint «3 neu, 0 aktualisiert, 0 übersprungen.»
- Gegeben dieselbe Datei wurde bereits importiert, wenn sie ein zweites Mal importiert wird, dann bleibt die Anzahl der Aufgaben unverändert und es erscheint «0 neu, 3 aktualisiert, 0 übersprungen.»
- Gegeben die Anwendung wurde zwischen den beiden Importen neu gestartet, wenn dieselbe Datei erneut importiert wird, dann gilt dasselbe Ergebnis, weil die uid nach US-KA1 den Neustart übersteht.
- Gegeben ein VEVENT besitzt kein SUMMARY, kein DTSTART oder ein ungültiges Datum wie 20261232, wenn die Datei importiert wird, dann wird nur dieses VEVENT mit einer Warnung übersprungen, alle übrigen Termine werden importiert und das Programm stürzt nicht ab.
- Gegeben die Berechnung meldet für einen Termin einen Fehler nach US-SC2, wenn dieser importiert wird, dann wird der Fehler abgefangen, als verständliche Meldung nach US-FE1 angezeigt und der betroffene Termin übersprungen.
- Gegeben eine zuvor exportierte Datei, wenn sie erneut in dasselbe Kalenderprogramm importiert wird, dann werden die bestehenden Termine anhand der UID aktualisiert statt verdoppelt. Dieses Verhalten liegt beim Kalenderprogramm und wird für den Demonstrationskalender nachgewiesen, nicht für alle Kalender garantiert.

**Umsetzung:** `kalender.py` (`frage_import`, `importiere_ics`, `finde_pfad`, `wandle_termin`, `uebernimm_termin`)

> **Hinweis zur Umsetzung:** Nach der Importfrage und nach dem Import erscheint das Hauptmenü. Die Erfassung wird dort mit Auswahl 1 gestartet.

#### US-KA4: Aufgaben eines Eisenhower-Quadranten exportieren

> Als Benutzer möchte ich beim Export einen Eisenhower-Quadranten auswählen können, damit ich zum Beispiel nur die Aufgaben aus Quadrant 1 «Sofort erledigen» in meinem Kalender sehe.

**Akzeptanzkriterien**

- Nach der Bestätigung des Exports (US-KA2) fragt die Anwendung: «Nur einen Quadranten exportieren? (j/n)». Bei n werden die Aufgaben aller Quadranten exportiert.
- Bei j wird der Quadranten-Filter aus US-FI1 verwendet. Der Export enthält keine eigene Auswahl- oder Filterlogik.
- Eingabe, Prüfung und Fehlermeldungen der Quadrantenauswahl entsprechen US-FI1: Zahl von 1 bis 4, bei ungültiger Eingabe erscheint eine Fehlermeldung und die Auswahl wird erneut abgefragt.
- Der vorgeschlagene Dateiname enthält den gewählten Quadranten, zum Beispiel eisenhower_q1.ics bei Quadrant 1.
- Vor dem Schreiben gibt die Anwendung die Auswahl zur Kontrolle aus, zum Beispiel «Auswahl: Q1 – 3 Aufgaben werden exportiert.»
- Die ausgewählten Aufgaben werden in der Reihenfolge aus US-FI1 verarbeitet, also nach Score absteigend (US-SC3).
- Gegeben die Liste enthält 10 Aufgaben, davon 3 im Quadranten 1, wenn Quadrant 1 gewählt wird, dann enthält die Datei genau 3 VEVENT und es erscheint «3 Aufgaben (Q1) nach eisenhower_q1.ics exportiert.»
- Gegeben der Benutzer beantwortet die Frage nach einem Quadranten mit n, wenn exportiert wird, dann enthält die Datei die Aufgaben aller vier Quadranten.
- Gegeben die Antwort auf die Frage «Nur einen Quadranten exportieren?» ist weder j noch n, wenn sie geprüft wird, dann erscheint eine Fehlermeldung und die Frage wird erneut gestellt.
- Gegeben der gewählte Quadrant enthält keine Aufgabe, wenn exportiert wird, dann wird keine Datei erstellt und es erscheint «Keine Aufgaben gefunden.», dieselbe Meldung wie in US-FI1.

**Umsetzung:** `kalender.py` (`exportiere_auswahl`) zusammen mit `filter.py` (`filter_nach_quadrant`)
