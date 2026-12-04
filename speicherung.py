# Datenspeicherung (US-KA1)
# Speichert die Aufgaben in aufgaben.json und lädt sie beim Start wieder.

import filecmp
import json
import os
import shutil
import uuid
from pathlib import Path

from score.score import berechne

ORDNER = Path(__file__).resolve().parent         # Programmverzeichnis
DATEI = ORDNER / "aufgaben.json"
SICHERUNG = ORDNER / "aufgaben_defekt.json"

# Nur diese Felder werden gespeichert, alles andere wird beim Laden neu berechnet
FELDER = ["uid", "titel", "kurzbeschreibung", "wichtigkeit", "dringlichkeit",
          "deadline", "status"]


def neue_uid():
    """Erzeugt eine eindeutige Kennung, die nie ein zweites Mal vorkommt."""
    return str(uuid.uuid4())


def speichere_aufgaben(aufgaben):
    """Speichert die Aufgaben. Löst OSError aus, wenn nicht geschrieben werden kann."""
    liste = []
    for aufgabe in aufgaben:
        if "uid" not in aufgabe:
            aufgabe["uid"] = neue_uid()
        if "status" not in aufgabe:
            aufgabe["status"] = "offen"

        eintrag = {}
        for feld in FELDER:
            eintrag[feld] = aufgabe[feld]
        liste.append(eintrag)

    if DATEI.exists() and not os.access(DATEI, os.W_OK):
        raise PermissionError("aufgaben.json ist schreibgeschützt.")

    # Zuerst in eine Hilfsdatei schreiben, damit bei einem Fehler nichts verloren geht
    hilfsdatei = ORDNER / "aufgaben.tmp"
    try:
        with open(hilfsdatei, "w", encoding="utf-8") as datei:
            json.dump(liste, datei, indent=2, ensure_ascii=False)
        os.replace(hilfsdatei, DATEI)
    finally:
        if hilfsdatei.exists():
            hilfsdatei.unlink()


def pruefe_eintrag(eintrag):
    """Prüft einen geladenen Eintrag und gibt die vollständige Aufgabe zurück."""
    if type(eintrag) != dict:
        raise ValueError("Der Eintrag ist keine Aufgabe.")
    for feld in FELDER:
        if feld not in eintrag:
            raise ValueError("Das Feld " + feld + " fehlt.")
    for feld in eintrag:
        if feld not in FELDER:
            raise ValueError("Unbekanntes Feld " + feld + ".")
    if eintrag["uid"] in ["", None]:
        raise ValueError("Die uid ist leer.")
    if type(eintrag["titel"]) != str or type(eintrag["kurzbeschreibung"]) != str:
        raise ValueError("Titel und Kurzbeschreibung müssen Text sein.")
    if eintrag["titel"].strip() == "":
        raise ValueError("Der Titel ist leer.")
    if eintrag["status"] not in ["offen", "erledigt"]:
        raise ValueError("Der Status muss offen oder erledigt sein.")

    aufgabe = dict(eintrag)
    aufgabe.update(berechne(aufgabe))   # prüft auch Wichtigkeit, Dringlichkeit, Deadline
    return aufgabe


def sicherungsziel():
    """Wählt aufgaben_defekt.json, aufgaben_defekt_2.json usw., ohne Älteres zu überschreiben."""
    ziel = SICHERUNG
    nummer = 2
    while ziel.exists():
        if os.access(DATEI, os.R_OK) and filecmp.cmp(ziel, DATEI, shallow=False):
            break       # genau diese Fassung ist schon gesichert
        ziel = ORDNER / f"aufgaben_defekt_{nummer}.json"
        nummer = nummer + 1
    return ziel


def lade_aufgaben():
    """Lädt die Aufgaben und berechnet Quadrant, Score und Begründung neu."""
    if not DATEI.exists():
        return []       # erster Start

    try:
        with open(DATEI, "r", encoding="utf-8-sig") as datei:   # auch mit BOM
            eintraege = json.load(datei)
        if type(eintraege) != list:
            raise ValueError("Die Datei enthält keine Aufgabenliste.")
    except (OSError, ValueError):
        print("Die gespeicherten Aufgaben konnten nicht gelesen werden.")
        try:
            os.replace(DATEI, sicherungsziel())
        except OSError:
            print("Die beschädigte Datei konnte nicht gesichert werden.")
        return []

    aufgaben = []
    vergeben = set()        # bereits verwendete uids
    fehlerhaft = False
    for nummer, eintrag in enumerate(eintraege, start=1):
        try:
            aufgabe = pruefe_eintrag(eintrag)
        except ValueError as fehler:
            print(f"Warnung: Eintrag {nummer} wird übersprungen. {fehler}")
            fehlerhaft = True
            continue

        if str(aufgabe["uid"]) in vergeben:
            print(f"Warnung: Eintrag {nummer} hat eine doppelte uid und erhält eine neue.")
            aufgabe["uid"] = neue_uid()
            fehlerhaft = True
        vergeben.add(str(aufgabe["uid"]))
        aufgaben.append(aufgabe)

    if fehlerhaft:
        # Original aufbewahren, weil das nächste Speichern die Einträge entfernt
        try:
            shutil.copyfile(DATEI, sicherungsziel())
        except OSError:
            print("Die Datei konnte nicht gesichert werden.")

    return aufgaben
