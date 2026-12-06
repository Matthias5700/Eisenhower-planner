# Demodaten für den Eisenhower Planner

Die Datei `demodaten.json` enthält 40 fiktive Aufgaben aus Studium, Arbeit, Familie mit Kindern, Haushalt, Finanzen, Vereinsarbeit, Freizeit, Sport, Gesundheit und Erholung. Sie veranschaulicht, wie die Anwendung hilft, bei vielen gleichzeitigen Verpflichtungen den Überblick zu behalten und bewusst Prioritäten zu setzen.

## Vorbereitung

1. Das Repository herunterladen oder klonen.
2. Falls im Projektordner bereits eine persönliche `aufgaben.json` vorhanden ist, diese zuerst sichern.
3. `demodaten.json` im selben Ordner wie `main.py` kopieren und die Kopie `aufgaben.json` nennen.
4. Im Terminal im Projektordner `python main.py` (Windows) oder `python3 main.py` (macOS/Linux) ausführen.
5. Die Frage nach einem Kalenderimport mit `n` beantworten.

Die originale Demodatei bleibt unverändert. Die Anwendung speichert Änderungen ausschliesslich in `aufgaben.json`. Diese Datei wird gemäss `.gitignore` nicht auf GitHub hochgeladen.

## Inhalt

Für den Präsentationstermin am 8. Dezember 2026 sind zehn Aufgaben pro Quadrant vorgesehen, davon je acht offene und zwei erledigte. Einige Aufgaben sind überfällig; andere sind in den kommenden Tagen oder Wochen fällig. Quadrant, Score und Begründung werden beim Laden automatisch berechnet. Die Einteilung verändert sich im Laufe der Zeit, insbesondere wenn eine Deadline näher rückt.

## Beispiel für die Live-Demo

| Funktion | Eingabe oder Beispiel | Was sichtbar wird |
|---|---|---|
| Übersicht | Hauptmenü 3, danach 1 | 40 Aufgaben, nach Score sortiert |
| Quadrantenfilter | Hauptmenü 3, danach 2, Quadrant 1 | Wichtige und dringende Aufgaben |
| Stichwortfilter | Hauptmenü 3, danach 4, Stichwort Studium | Aufgaben, die Studium im Titel oder in der Beschreibung enthalten |
| Deadlinefilter | Hauptmenü 3, danach 3, Auswahl 1 | Offene überfällige Aufgaben |
| Neue Aufgabe | Hauptmenü 1, bei Wichtigkeit h eingeben | Geführte Eingabe, Hilfe und Vorschau; anschliessend bestätigen oder abbrechen |
| Aufgabe verwalten | Hauptmenü 2, gewählte Aufgabe als erledigt markieren | Statusänderung und Speicherung |
| Kalenderexport | Hauptmenü 4, einen Quadranten wählen | Eine ICS-Datei mit der gewählten Aufgabengruppe |
| Beenden | Hauptmenü 0, Exportfrage beantworten | Nutzende entscheiden selbst über das Programmende |

Für einen weiteren Testlauf kann die unveränderte Demodatei erneut als `aufgaben.json` kopiert werden. Vorhandene persönliche Daten vorher sichern.
