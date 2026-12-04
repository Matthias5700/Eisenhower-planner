from filter import filter_nach_quadrant
from filter import filter_nach_deadline
from filter import filter_nach_stichwort
from score.score import lese_deadline, berechne, sortiere_nach_score
from speicherung import speichere_aufgaben


def frage_ja_nein(frage):
    """Stellt eine Ja/Nein-Frage und gibt True für j zurück."""
    while True:
        antwort = input(frage + " ").strip().lower()

        if antwort in ["j", "n"]:
            return antwort == "j"

        print("Ungültige Eingabe. Bitte j oder n eingeben.")


def mit_bisher(frage, bisher):
    """Hängt bei einer Korrektur den bisherigen Wert an die Frage an."""
    if bisher is None:
        return frage + ": "
    return f"{frage} [{bisher}, Enter = behalten]: "


def frage_titel(bisher=None):
    """Fragt den Titel einer Aufgabe ab."""

    while True:
        titel = input(mit_bisher("Titel der Aufgabe", bisher)).strip()

        if titel != "":
            return titel

        if bisher is not None:
            return bisher

        print("Bitte gib einen Titel ein.")


def frage_kurzbeschreibung(bisher=None):
    """Fragt eine optionale Kurzbeschreibung ab."""
    beschreibung = input(mit_bisher("Kurzbeschreibung (optional)", bisher)).strip()

    if beschreibung == "" and bisher is not None:
        return bisher

    return beschreibung


def frage_wichtigkeit(bisher=None):
    """Fragt die Wichtigkeit einer Aufgabe von 1 bis 5 ab."""

    while True:
        eingabe = input(mit_bisher(
            "Wichtigkeit (1 = unwichtig bis 5 = sehr wichtig, h für Hilfe)", bisher
        )).strip().lower()

        if eingabe == "" and bisher is not None:
            return bisher

        if eingabe == "h":
            print("Wichtig ist, was dich deinen Zielen näher bringt oder Folgen hat.")
            print("1 = unwichtig, 2 = eher unwichtig, 3 = mittel, 4 = wichtig, 5 = sehr wichtig")
            print("Beispiel: Die Abgabe der Projektarbeit ist eine 5, den Desktop aufräumen eine 1.")

        else:
            try:
                wichtigkeit = int(eingabe)

                if 1 <= wichtigkeit <= 5:
                    return wichtigkeit

                print("Bitte gib eine Zahl zwischen 1 und 5 ein.")

            except ValueError:
                print("Ungültige Eingabe. Bitte gib eine ganze Zahl ein.")


def frage_dringlichkeit(bisher=None):
    """Fragt die Dringlichkeit einer Aufgabe ab."""

    while True:
        eingabe = input(mit_bisher(
            "Ist die Aufgabe dringend? (j/n, h für Hilfe)", bisher
        )).strip().lower()

        if eingabe == "" and bisher is not None:
            return bisher

        if eingabe == "h":
            print("Dringend ist eine Aufgabe, die du sofort anpacken musst.")
            print("Beispiel: Eine Rechnung, die heute bezahlt werden muss, ist dringend (j).")
            print("Eine Ferienplanung für nächstes Jahr ist nicht dringend (n).")

        elif eingabe in ["j", "n"]:
            return eingabe

        else:
            print("Ungültige Eingabe. Bitte j, n oder h eingeben.")


def frage_datum(bisher=None):
    """Fragt das Datum der Deadline ab."""

    while True:
        eingabe = input(mit_bisher("Datum der Deadline (TT.MM.JJJJ)", bisher)).strip()

        if eingabe == "" and bisher is not None:
            return bisher

        try:
            lese_deadline(eingabe + " 00:00")
            return eingabe

        except ValueError:
            print("Ungültiges Datum. Bitte im Format TT.MM.JJJJ eingeben.")


def frage_uhrzeit(datum, bisher=None):
    """Fragt die Uhrzeit der Deadline ab."""

    while True:
        eingabe = input(mit_bisher("Uhrzeit der Deadline (HH:MM)", bisher)).strip()

        if eingabe == "" and bisher is not None:
            return bisher

        try:
            lese_deadline(datum + " " + eingabe)
            return eingabe

        except ValueError:
            print("Ungültige Uhrzeit. Bitte im Format HH:MM eingeben.")


def frage_deadline(bisher=None):
    """Fragt Datum und Uhrzeit ab und gibt TT.MM.JJJJ HH:MM zurück."""
    if bisher is None:
        bisheriges_datum, bisherige_zeit = None, None
    else:
        bisheriges_datum, bisherige_zeit = bisher.split(" ")

    datum = frage_datum(bisheriges_datum)
    uhrzeit = frage_uhrzeit(datum, bisherige_zeit)
    return datum + " " + uhrzeit


def frage_alle_felder(bisher=None):
    """Fragt alle Eingabefelder ab. Mit `bisher` übernimmt Enter den alten Wert."""
    if bisher is None:
        bisher = {}

    return {
        "titel": frage_titel(bisher.get("titel")),
        "kurzbeschreibung": frage_kurzbeschreibung(bisher.get("kurzbeschreibung")),
        "wichtigkeit": frage_wichtigkeit(bisher.get("wichtigkeit")),
        "dringlichkeit": frage_dringlichkeit(bisher.get("dringlichkeit")),
        "deadline": frage_deadline(bisher.get("deadline")),
    }


def zeige_zusammenfassung(aufgabe):
    """Zeigt alle Angaben samt Quadrant, Score und Begründung."""
    print("\n--- Zusammenfassung ---")
    print("Titel:", aufgabe["titel"])
    print("Kurzbeschreibung:", aufgabe["kurzbeschreibung"])
    print("Wichtigkeit:", aufgabe["wichtigkeit"])
    print("Dringlichkeit:", aufgabe["dringlichkeit"])
    print("Deadline:", aufgabe["deadline"])
    print("Quadrant:", aufgabe["quadrant"])
    print("Score:", aufgabe["score"])
    print("Begründung:", aufgabe["begruendung"])


def erfasse_aufgabe():
    """Führt durch die Erfassung. Gibt die Aufgabe oder None (abgebrochen) zurück."""
    aufgabe = frage_alle_felder()
    aufgabe["status"] = "offen"

    while True:
        try:
            aufgabe.update(berechne(aufgabe))
        except ValueError as fehler:
            print(fehler)
            return None

        zeige_zusammenfassung(aufgabe)

        while True:
            auswahl = input("1 = bestätigen, 2 = korrigieren, 3 = abbrechen: ").strip()

            if auswahl in ["1", "2", "3"]:
                break

            print("Ungültige Auswahl. Bitte 1, 2 oder 3 eingeben.")

        if auswahl == "1":
            return aufgabe

        if auswahl == "3":
            print("Erfassung abgebrochen. Die Aufgabe wurde nicht gespeichert.")
            return None

        aufgabe.update(frage_alle_felder(aufgabe))


def speichere_und_melde(aufgaben):
    """Speichert die Liste und meldet, ob es geklappt hat."""
    try:
        speichere_aufgaben(aufgaben)
        print("Aufgabe erfolgreich gespeichert.")
    except OSError:
        print("Aufgabe konnte nicht gespeichert werden.")


def aktualisiere_werte(aufgaben):
    """Berechnet Quadrant, Score und Begründung neu, weil Zeit vergangen ist."""
    for aufgabe in aufgaben:
        aufgabe.update(berechne(aufgabe))


def frage_vorfilter(aufgaben):
    """Grenzt die Liste auf Wunsch mit einem Filter ein."""
    while True:
        print("Liste eingrenzen: 0 = alle, 1 = Quadrant, 2 = Deadline, 3 = Stichwort")
        auswahl = input("Bitte wähle eine Option: ").strip()

        if auswahl == "0":
            return aufgaben
        if auswahl == "1":
            return filter_nach_quadrant(aufgaben)
        if auswahl == "2":
            return filter_nach_deadline(aufgaben)
        if auswahl == "3":
            return filter_nach_stichwort(aufgaben)

        print("Ungültige Auswahl. Bitte eine Zahl von 0 bis 3 eingeben.")


def waehle_aufgabe(liste):
    """Zeigt die nummerierte Liste und gibt die gewählte Aufgabe zurück."""
    print()
    for nummer, aufgabe in enumerate(liste, start=1):
        print(f"{nummer}. {aufgabe['titel']} | Deadline: {aufgabe['deadline']} | "
              f"Quadrant: {aufgabe['quadrant']} | Score: {aufgabe['score']} | "
              f"Status: {aufgabe['status']}")

    while True:
        eingabe = input("Nummer der Aufgabe: ").strip()

        for nummer, aufgabe in enumerate(liste, start=1):
            if eingabe == str(nummer):
                return aufgabe

        print(f"Ungültige Nummer. Bitte eine Zahl von 1 bis {len(liste)} eingeben.")


def verwalte_aufgaben(aufgaben):
    """Bestehende Aufgaben bearbeiten, löschen oder als erledigt markieren."""
    if len(aufgaben) == 0:
        print("Keine Aufgaben gefunden.")
        return

    aktualisiere_werte(aufgaben)
    liste = frage_vorfilter(aufgaben)

    if len(liste) == 0:
        return      # die Meldung hat der Filter schon ausgegeben

    aufgabe = waehle_aufgabe(sortiere_nach_score(liste))

    while True:
        auswahl = input(
            "1 = Bearbeiten, 2 = Löschen, 3 = Als erledigt markieren, 4 = Zurück: "
        ).strip()

        if auswahl in ["1", "2", "3", "4"]:
            break

        print("Ungültige Auswahl. Bitte eine Zahl von 1 bis 4 eingeben.")

    if auswahl == "1":
        aufgabe.update(frage_alle_felder(aufgabe))     # uid und Status bleiben
        aufgabe.update(berechne(aufgabe))
        zeige_zusammenfassung(aufgabe)
        speichere_und_melde(aufgaben)

    elif auswahl == "2":
        if frage_ja_nein(f"Aufgabe «{aufgabe['titel']}» wirklich löschen? (j/n)"):
            aufgaben.remove(aufgabe)
            print("Aufgabe gelöscht.")
            speichere_und_melde(aufgaben)

    elif auswahl == "3":
        aufgabe["status"] = "erledigt"
        print("Aufgabe als erledigt markiert.")
        speichere_und_melde(aufgaben)
