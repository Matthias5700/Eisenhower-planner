# Kalender (US-KA2 bis US-KA4)
# Export und Import von Aufgaben als .ics-Datei.

import os
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path

from filter import filter_nach_quadrant
from frontend import frage_ja_nein, frage_wichtigkeit, frage_dringlichkeit, speichere_und_melde
from score.score import berechne, lese_deadline, sortiere_nach_score
from speicherung import neue_uid

VORSCHLAG = "eisenhower_export.ics"


# ---------- Export ----------

def ics_zeit(datum):
    """Wandelt ein Datum in das ics-Format um, z.B. 20261205T180000."""
    return datum.strftime("%Y%m%dT%H%M00")


def maskiere(text):
    """Setzt vor Sonderzeichen den Backslash, den das ics-Format verlangt."""
    text = text.replace("\\", "\\\\")     # zuerst, sonst wird doppelt maskiert
    text = text.replace(";", "\\;")
    text = text.replace(",", "\\,")
    text = text.replace("\r\n", "\\n")
    text = text.replace("\n", "\\n")
    return text


def mit_werten(aufgaben):
    """Gibt Kopien mit aktuellem Quadrant und Score zurück, fehlerhafte fallen weg."""
    liste = []
    for aufgabe in aufgaben:
        kopie = dict(aufgabe)
        try:
            kopie.update(berechne(kopie))
            liste.append(kopie)
        except ValueError as fehler:
            print(f"Warnung: Aufgabe «{kopie.get('titel')}» wird übersprungen. {fehler}")
    return liste


def erstelle_termin(aufgabe, zeitstempel):
    """Erzeugt die Zeilen eines VEVENT."""
    start = lese_deadline(aufgabe["deadline"])
    try:
        ende = start + timedelta(minutes=30)     # damit der Termin sichtbar ist
    except OverflowError:
        ende = datetime.max                      # am 31.12.9999 kurz vor Mitternacht

    beschreibung = (f"Wichtigkeit: {aufgabe['wichtigkeit']}\n"
                    f"Dringlichkeit: {aufgabe['dringlichkeit']}")
    if aufgabe["kurzbeschreibung"] != "":
        beschreibung = aufgabe["kurzbeschreibung"] + "\n" + beschreibung

    return [
        "BEGIN:VEVENT",
        f"UID:{aufgabe['uid']}",
        f"DTSTAMP:{zeitstempel}",
        f"DTSTART:{ics_zeit(start)}",
        f"DTEND:{ics_zeit(ende)}",
        f"SUMMARY:[Q{aufgabe['quadrant']}] {maskiere(aufgabe['titel'])}",
        f"DESCRIPTION:{maskiere(beschreibung)}",
        "END:VEVENT",
    ]


def frage_dateiname(vorschlag):
    """Fragt den Dateinamen ab. Enter übernimmt den Vorschlag."""
    eingabe = input(f"Dateiname für den Export [{vorschlag}]: ").strip()
    if eingabe == "":
        eingabe = vorschlag
    if not eingabe.lower().endswith(".ics"):
        eingabe = eingabe + ".ics"
    return os.path.expanduser(eingabe)      # ~ steht für den Benutzerordner


def exportiere_ics(aufgaben, auswahl="alle Quadranten", vorschlag=VORSCHLAG):
    """Schreibt die Aufgaben in eine .ics-Datei, höchster Score zuerst."""
    if len(aufgaben) == 0:
        print("Keine Aufgaben vorhanden – Export abgebrochen.")
        return

    dateiname = frage_dateiname(vorschlag)

    zeitstempel = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    zeilen = ["BEGIN:VCALENDAR",
              "VERSION:2.0",
              "PRODID:-//FHNW//Eisenhower-Aufgabenplaner//DE",
              "CALSCALE:GREGORIAN"]
    liste = sortiere_nach_score(mit_werten(aufgaben))
    for aufgabe in liste:
        zeilen = zeilen + erstelle_termin(aufgabe, zeitstempel)
    zeilen.append("END:VCALENDAR")

    if len(liste) == 0:
        print("Keine Aufgaben vorhanden – Export abgebrochen.")
        return

    try:
        if Path(dateiname).exists() and not frage_ja_nein("Datei überschreiben? (j/n)"):
            print("Export abgebrochen.")
            return
        # newline="" verhindert, dass Windows die Zeilenenden verändert
        with open(dateiname, "w", encoding="utf-8", newline="") as datei:
            datei.write("\r\n".join(zeilen) + "\r\n")
    except OSError:
        print("Die Kalenderdatei konnte nicht geschrieben werden.")
        return

    print(f"{len(liste)} Aufgaben ({auswahl}) nach {dateiname} exportiert.")


def exportiere_auswahl(aufgaben):
    """Fragt nach einem Quadranten und exportiert die Auswahl."""
    liste = mit_werten(aufgaben)
    if len(liste) == 0:
        print("Keine Aufgaben vorhanden – Export abgebrochen.")
        return

    if frage_ja_nein("Nur einen Quadranten exportieren? (j/n)"):
        liste = filter_nach_quadrant(liste)
        if len(liste) == 0:
            return      # die Meldung hat der Filter schon ausgegeben
        quadrant = liste[0]["quadrant"]
        auswahl = f"Q{quadrant}"
        vorschlag = f"eisenhower_q{quadrant}.ics"
    else:
        auswahl = "alle Quadranten"
        vorschlag = VORSCHLAG

    print(f"Auswahl: {auswahl} – {len(liste)} Aufgaben werden exportiert.")
    exportiere_ics(liste, auswahl, vorschlag)


# ---------- Import ----------

def demaskiere(text):
    """Macht die Maskierungen des ics-Formats wieder rückgängig."""
    def ersetze(treffer):
        zeichen = treffer.group(1)
        if zeichen in ["n", "N"]:
            return "\n"
        return zeichen

    return re.sub(r"\\([\\;,nN])", ersetze, text)


def entfalte(text):
    """Fügt umgebrochene Zeilen wieder zusammen (Folgezeilen beginnen mit Leerzeichen)."""
    zeilen = []
    # Nur echte Zeilenenden trennen, nicht Sonderzeichen innerhalb eines Textes
    for zeile in re.split(r"\r\n|\r|\n", text):
        if zeile[:1] in [" ", "\t"] and zeilen:
            zeilen[-1] = zeilen[-1] + zeile[1:]
        else:
            zeilen.append(zeile)
    return zeilen


def lese_termine(zeilen):
    """Liest alle VEVENT als Dictionary: Name -> (Parameter, Wert)."""
    termine = []
    termin = None
    tiefe = 0       # Unterblöcke wie VALARM werden ignoriert

    for zeile in zeilen:
        if zeile == "BEGIN:VEVENT":
            termin = {}
            tiefe = 0
        elif termin is None:
            continue
        elif zeile == "END:VEVENT":
            termine.append(termin)
            termin = None
        elif zeile.startswith("BEGIN:"):
            tiefe = tiefe + 1
        elif zeile.startswith("END:"):
            tiefe = tiefe - 1
        elif tiefe == 0:
            kopf, _, wert = zeile.partition(":")
            name, _, parameter = kopf.partition(";")
            termin[name.upper()] = (parameter.upper(), wert)

    return termine


def lese_beginn(parameter, wert):
    """Wandelt DTSTART in TT.MM.JJJJ HH:MM um."""
    wert = wert.strip()

    if "VALUE=DATE" in parameter.split(";") or len(wert) == 8:
        datum = datetime.strptime(wert, "%Y%m%d").replace(hour=23, minute=59)
    elif wert.endswith("Z"):
        # Weltzeit in die lokale Zeit umrechnen
        utc = datetime.strptime(wert, "%Y%m%dT%H%M%SZ").replace(tzinfo=timezone.utc)
        datum = utc.astimezone()
    else:
        datum = datetime.strptime(wert, "%Y%m%dT%H%M%S")

    return datum.strftime("%d.%m.%Y %H:%M")


def trenne_beschreibung(text):
    """Trennt die Zeilen Wichtigkeit: und Dringlichkeit: von der Kurzbeschreibung."""
    zeilen = text.split("\n")
    werte = {}

    while zeilen:
        treffer = re.fullmatch(r"(Wichtigkeit|Dringlichkeit):\s*(.*?)\s*", zeilen[-1])
        if treffer is None:
            break
        name = treffer.group(1).lower()
        if name in werte:
            break       # diese Zeile hat der Benutzer selbst geschrieben
        wert = treffer.group(2)
        if name == "wichtigkeit" and wert.isdigit():
            wert = int(wert)
        werte[name] = wert
        zeilen.pop()

    return "\n".join(zeilen).strip(), werte


def wandle_termin(termin):
    """Macht aus einem VEVENT eine Aufgabe (noch ohne Quadrant und Score)."""
    titel = demaskiere(termin.get("SUMMARY", ("", ""))[1])
    titel = re.sub(r"^\[Q[1-4]\]\s*", "", titel).strip()
    if titel == "":
        raise ValueError("Der Titel (SUMMARY) fehlt.")

    if "DTSTART" not in termin:
        raise ValueError(f"Bei «{titel}» fehlt der Beginn (DTSTART).")
    try:
        deadline = lese_beginn(*termin["DTSTART"])
        lese_deadline(deadline)
    except (ValueError, OverflowError, OSError):
        raise ValueError(f"Bei «{titel}» ist das Datum ungültig.")

    beschreibung = demaskiere(termin.get("DESCRIPTION", ("", ""))[1])
    kurzbeschreibung, werte = trenne_beschreibung(beschreibung)

    aufgabe = {"uid": termin.get("UID", ("", ""))[1].strip(),
               "titel": titel,
               "kurzbeschreibung": kurzbeschreibung,
               "deadline": deadline}
    aufgabe.update(werte)
    return aufgabe


def finde_nach_uid(aufgaben, uid):
    """Sucht die Aufgabe mit dieser uid, sonst None."""
    for aufgabe in aufgaben:
        if uid != "" and str(aufgabe.get("uid")) == uid:
            return aufgabe
    return None


def finde_aehnliche(aufgaben, neu):
    """Sucht eine Aufgabe mit gleichem Titel und gleicher Deadline."""
    for aufgabe in aufgaben:
        if (aufgabe["titel"] == neu["titel"]
                and lese_deadline(aufgabe["deadline"]) == lese_deadline(neu["deadline"])):
            return aufgabe
    return None


def uebernimm_termin(aufgaben, neu, standard):
    """Legt einen Termin an oder aktualisiert ihn. Gibt das Ergebnis als Text zurück."""
    bestehende = finde_nach_uid(aufgaben, neu["uid"])

    if bestehende is not None:
        geaendert = dict(bestehende)
        for feld in ["titel", "kurzbeschreibung", "deadline"]:
            geaendert[feld] = neu[feld]
        geaendert.update(berechne(geaendert))
        bestehende.update(geaendert)
        return "aktualisiert"

    aehnliche = finde_aehnliche(aufgaben, neu)
    if aehnliche is not None:
        if not frage_ja_nein(f"Ähnliche Aufgabe vorhanden: {aehnliche['titel']} "
                             f"({aehnliche['deadline']}). Trotzdem anlegen? (j/n)"):
            return "übersprungen"

    aufgabe = dict(standard)
    aufgabe.update(neu)
    aufgabe["status"] = "offen"
    if aufgabe["uid"] == "":
        aufgabe["uid"] = neue_uid()
    aufgabe.update(berechne(aufgabe))
    aufgaben.append(aufgabe)
    return "neu"


def finde_pfad(pfad):
    """Löst ~ auf und versteht Pfade, die ins Terminal gezogen wurden."""
    voll = os.path.expanduser(pfad)
    if os.name != "nt" and not os.path.exists(voll):
        # macOS und Linux setzen beim Hineinziehen \ vor Leerzeichen und Klammern
        ohne = os.path.expanduser(re.sub(r"\\(.)", r"\1", pfad))
        if os.path.exists(ohne):
            return ohne
    return voll


def importiere_ics(aufgaben, pfad):
    """Importiert eine .ics-Datei in die Aufgabenliste, ohne Duplikate zu erzeugen."""
    try:
        with open(Path(finde_pfad(pfad)), "r", encoding="utf-8-sig") as datei:
            zeilen = entfalte(datei.read())
    except FileNotFoundError:
        print(f"Datei nicht gefunden: {pfad}")
        return
    except (OSError, ValueError):
        print("Die Datei konnte nicht gelesen werden. Import abgebrochen.")
        return

    if "BEGIN:VCALENDAR" not in zeilen:
        print("Keine gültige ICS-Datei – Import abgebrochen.")
        return

    anzahl = {"neu": 0, "aktualisiert": 0, "übersprungen": 0}
    gueltige = []
    for termin in lese_termine(zeilen):
        try:
            gueltige.append(wandle_termin(termin))
        except ValueError as fehler:
            print(f"Warnung: Termin übersprungen. {fehler}")
            anzahl["übersprungen"] += 1

    # Fehlende Angaben einmal für alle neuen Termine dieses Imports erfragen
    standard = {}
    neue = [t for t in gueltige if finde_nach_uid(aufgaben, t["uid"]) is None]
    if any("wichtigkeit" not in t or "dringlichkeit" not in t for t in neue):
        print("Für Termine ohne Angaben gelten die folgenden Werte:")
        standard["wichtigkeit"] = frage_wichtigkeit()
        standard["dringlichkeit"] = frage_dringlichkeit()

    for termin in gueltige:
        try:
            anzahl[uebernimm_termin(aufgaben, termin, standard)] += 1
        except ValueError as fehler:
            print(f"Warnung: «{termin['titel']}» übersprungen. {fehler}")
            anzahl["übersprungen"] += 1

    if anzahl["neu"] + anzahl["aktualisiert"] > 0:
        speichere_und_melde(aufgaben)

    print(f"{anzahl['neu']} neu, {anzahl['aktualisiert']} aktualisiert, "
          f"{anzahl['übersprungen']} übersprungen.")


def frage_import(aufgaben):
    """Fragt beim Programmstart, ob eine Kalenderdatei importiert werden soll."""
    if frage_ja_nein("Kalenderdatei (.ics) importieren? (j/n)"):
        pfad = input("Pfad der .ics-Datei: ").strip().strip("'\"")
        importiere_ics(aufgaben, pfad)
