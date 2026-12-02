# Testdokumentation Frontend

## Allgemeine Informationen

- Projekt: WHATNOW? (Eisenhower Planner)
- Verantwortlich: Alice Kurz
- Testdatum: 02.12.2026
- Branch: feature/frontend
- Commit: bff8721
- Testart: Manuelle Funktionstests
- Testumgebung: VS Code, Python, Konsolenanwendung

## US-FE1: Rückmeldungen nach Aktionen

| ID | Testfall | Erwartetes Ergebnis | Status |
|---|---|---|---|
| FE1-01 | Aufgabe speichern | Erfolgsmeldung erscheint | Bestanden |
| FE1-02 | Speicherfehler simulieren | Verständliche Fehlermeldung erscheint | Bestanden |

## US-FE2: Geführte Aufgabenerfassung

| ID | Testfall | Erwartetes Ergebnis | Status |
|---|---|---|---|
| FE2-01 | Aufgabe erfassen | Schrittweise Abfrage aller Angaben | Bestanden |
| FE2-02 | Titel leer lassen | Erneute Eingabe erforderlich | Bestanden |
| FE2-03 | Kurzbeschreibung leer lassen | Eingabe wird akzeptiert | Bestanden |
| FE2-04 | Ungültige Wichtigkeit eingeben | Fehlermeldung und erneute Abfrage | Bestanden |
| FE2-05 | Ungültige Dringlichkeit eingeben | Fehlermeldung und erneute Abfrage | Bestanden |
| FE2-06 | Ungültige Deadline eingeben | Fehlermeldung und erneute Abfrage | Bestanden |
| FE2-07 | Hilfe mit ? aufrufen | Erklärung und Beispiel erscheinen | Bestanden |
| FE2-08 | Aufgabenerfassung starten | Eisenhower Prinzip wird erklärt | Bestanden |

## US-FE3: Aufgabe vor dem Speichern prüfen

| ID | Testfall | Erwartetes Ergebnis | Status |
|---|---|---|---|
| FE3-01 | Aufgabe vollständig erfassen | Vorschau mit allen Angaben erscheint | Bestanden |
| FE3-02 | Titel korrigieren | Titel wird aktualisiert | Bestanden |
| FE3-03 | Kurzbeschreibung korrigieren | Beschreibung wird aktualisiert | Bestanden |
| FE3-04 | Wichtigkeit korrigieren | Wichtigkeit und Berechnung werden aktualisiert | Bestanden |
| FE3-05 | Dringlichkeit korrigieren | Dringlichkeit und Berechnung werden aktualisiert | Bestanden |
| FE3-06 | Deadline korrigieren | Deadline und Berechnung werden aktualisiert | Bestanden |
| FE3-07 | Ungültige Korrekturauswahl | Erneute Auswahl erforderlich | Bestanden |
| FE3-08 | Einzelne Angaben korrigieren | Übrige Angaben bleiben erhalten | Bestanden |
| FE3-09 | Aufgabe bestätigen | Aufgabe wird gespeichert | Bestanden |
| FE3-10 | Aufgabe verwerfen | Aufgabe wird nicht gespeichert | Bestanden |

## Ergänzende Qualitätsprüfungen

- Vorschau und Korrekturfunktion sind ausgelagert.
- Mehrfache Aufgabenerfassung ist möglich.
- Rückkehr zum Hauptmenü funktioniert.
- Programm kann gezielt beendet werden.
- Gemeinsames Datenmodell bleibt unverändert.
- Codeformatierung wurde bereinigt.

## Fazit

Die dokumentierten manuellen Funktionstests der
User Stories FE1, FE2 und FE3 waren erfolgreich.

## Offene Punkte

- Frontend in die Gesamtanwendung integrieren.
- Funktionstests nach der Integration wiederholen.
- Zusammenspiel aller Komponenten gemeinsam prüfen.
