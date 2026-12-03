from datetime import timedelta
from pathlib import Path

from score.score import lese_deadline, sortiere_nach_score

VORSCHLAG = "aufgaben.ics"


def zwei_stellen(zahl):
    """Macht aus 5 den Text "05", damit Monat, Tag usw. immer zwei Stellen haben."""
    if zahl < 10:
        return "0" + str(zahl)
    return str(zahl)


def ics_zeit(datum):
    """Wandelt ein Datum in das ics-Format um, z.B. 20261205T180000."""
    tag = str(datum.year) + zwei_stellen(datum.month) + zwei_stellen(datum.day)
    zeit = zwei_stellen(datum.hour) + zwei_stellen(datum.minute) + "00"
    return tag + "T" + zeit


def ics_text(text):
    """Komma und Strichpunkt brauchen in einer ics-Datei einen Backslash davor."""
    text = text.replace(",", "\\,")
    text = text.replace(";", "\\;")
    return text


def frage_dateiname():
    """Fragt den Dateinamen ab. Enter übernimmt den Vorschlag."""
    eingabe = input("Dateiname für den Export [" + VORSCHLAG + "]: ").strip()
    if eingabe == "":
        eingabe = VORSCHLAG
    if not eingabe.endswith(".ics"):
        eingabe = eingabe + ".ics"
    return eingabe


def darf_schreiben(dateiname):
    """Fragt nach, falls die Datei schon existiert."""
    if not Path(dateiname).exists():
        return True

    while True:
        antwort = input("Datei überschreiben? (j/n): ").strip().lower()
        if antwort == "j":
            return True
        if antwort == "n":
            return False
        print("Bitte j oder n eingeben.")


def exportiere_ics(aufgaben):
    """Exportiert die Aufgaben als Kalenderdatei (.ics)."""
    if len(aufgaben) == 0:
        print("Keine Aufgaben gefunden.")
        return

    dateiname = frage_dateiname()
    if not darf_schreiben(dateiname):
        print("Export abgebrochen.")
        return

    aufgaben = sortiere_nach_score(aufgaben)  # höchster Score zuerst

    with open(dateiname, "w", encoding="utf-8") as datei:
        datei.write("BEGIN:VCALENDAR\r\n")
        datei.write("VERSION:2.0\r\n")
        datei.write("PRODID:-//Team E//Eisenhower-Planner//DE\r\n")

        for aufgabe in aufgaben:
            start = lese_deadline(aufgabe["deadline"])
            ende = start + timedelta(minutes=30)  # jeder Termin dauert 30 Minuten

            beschreibung = ics_text(aufgabe["kurzbeschreibung"])
            beschreibung = beschreibung + "\\nWichtigkeit: " + str(aufgabe["wichtigkeit"])
            beschreibung = beschreibung + "\\nDringlichkeit: " + aufgabe["dringlichkeit"]

            datei.write("BEGIN:VEVENT\r\n")
            datei.write("UID:" + str(aufgabe["uid"]) + "@eisenhower-planner\r\n")
            datei.write("DTSTART:" + ics_zeit(start) + "\r\n")
            datei.write("DTEND:" + ics_zeit(ende) + "\r\n")
            datei.write("SUMMARY:[Q" + str(aufgabe["quadrant"]) + "] " + ics_text(aufgabe["titel"]) + "\r\n")
            datei.write("DESCRIPTION:" + beschreibung + "\r\n")
            datei.write("END:VEVENT\r\n")

        datei.write("END:VCALENDAR\r\n")

    print(f"{len(aufgaben)} Aufgaben nach {dateiname} exportiert.")
    

def frage_quadranten():
    """Fragt, welche Quadranten exportiert werden sollen. Enter = alle."""
    while True:
        eingabe = input("Welche Quadranten exportieren? (z.B. 1 oder 3 / Enter = alle): ").strip()
        if eingabe == "":
            return [1, 2, 3, 4]

        teile = eingabe.split(",")
        quadranten = []
        gueltig = True
        for teil in teile:
            teil = teil.strip()
            if teil in ["1", "2", "3", "4"]:
                quadranten.append(int(teil))
            else:
                gueltig = False

        if gueltig:
            return quadranten
        print("Ungültige Eingabe. Bitte Zahlen von 1 bis 4 mit Komma trennen, z.B. 1,3.")


def exportiere_auswahl(aufgaben):
    """Exportiert nur offene Aufgaben aus den gewählten Quadranten."""
    quadranten = frage_quadranten()

    auswahl = []
    for aufgabe in aufgaben:
        if aufgabe["status"] == "offen" and aufgabe["quadrant"] in quadranten:
            auswahl.append(aufgabe)

    exportiere_ics(auswahl)
