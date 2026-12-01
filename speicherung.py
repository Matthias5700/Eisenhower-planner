import json
from score.score import berechne

DATEI = "aufgaben.json"


def speichere_aufgaben(aufgaben):
    """Speichert die Aufgaben in aufgaben.json."""
    # höchste bisherige uid suchen, neue Aufgaben bekommen die nächste Nummer
    hoechste_uid = 0
    for aufgabe in aufgaben:
        if "uid" in aufgabe and aufgabe["uid"] > hoechste_uid:
            hoechste_uid = aufgabe["uid"]

    liste = []
    for aufgabe in aufgaben:
        if "uid" not in aufgabe:
            hoechste_uid = hoechste_uid + 1
            aufgabe["uid"] = hoechste_uid
        if "status" not in aufgabe:
            aufgabe["status"] = "offen"

        # nur die festen Felder speichern, den Rest berechnen wir beim Laden neu
        eintrag = {
            "uid": aufgabe["uid"],
            "titel": aufgabe["titel"],
            "kurzbeschreibung": aufgabe["kurzbeschreibung"],
            "wichtigkeit": aufgabe["wichtigkeit"],
            "dringlichkeit": aufgabe["dringlichkeit"],
            "deadline": aufgabe["deadline"],
            "status": aufgabe["status"],
        }
        liste.append(eintrag)

    with open(DATEI, "w", encoding="utf-8") as datei:
        json.dump(liste, datei, indent=2)


def lade_aufgaben():
    """Laedt die Aufgaben aus aufgaben.json und berechnet Quadrant und Score neu."""
    try:
        with open(DATEI, "r", encoding="utf-8") as datei:
            aufgaben = json.load(datei)
    except FileNotFoundError:
        return []  # erster Start: noch keine Datei, also leere Liste

    for aufgabe in aufgaben:
        ergebnis = berechne(aufgabe)
        aufgabe["quadrant"] = ergebnis["quadrant"]
        aufgabe["score"] = ergebnis["score"]
        aufgabe["begruendung"] = ergebnis["begruendung"]

    return aufgaben
