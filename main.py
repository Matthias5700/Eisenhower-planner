from frontend import erfasse_aufgabe, verwalte_aufgaben
from frontend import speichere_und_melde, aktualisiere_werte, frage_ja_nein
from kalender import exportiere_auswahl, frage_import
from speicherung import lade_aufgaben
from filter import filter_nach_quadrant
from filter import filter_nach_deadline
from filter import filter_nach_stichwort
from score.score import sortiere_nach_score


def zeige_hauptmenu():
    """Zeigt das Hauptmenü an."""
    print("\n=== Eisenhower Planner ===")
    print("1. Neue Aufgabe erfassen")
    print("2. Aufgaben verwalten")
    print("3. Aufgaben anzeigen und filtern")
    print("4. Kalenderexport")
    print("0. Programm beenden")

def zeige_aufgaben(aufgaben):
    """Zeigt die Aufgaben übersichtlich an."""
    for aufgabe in aufgaben:
        print("\n--------------------")
        print("Titel:", aufgabe["titel"])
        print("Kurzbeschreibung:", aufgabe["kurzbeschreibung"])
        print("Deadline:", aufgabe["deadline"])
        print("Status:", aufgabe["status"])
        print("Quadrant:", aufgabe["quadrant"])
        print("Score:", aufgabe["score"])

def zeige_filtermenu():
    """Zeigt das Filtermenü an."""
    print("\n=== Aufgaben anzeigen und filtern ===")
    print("1. Alle Aufgaben anzeigen")
    print("2. Nach Quadrant filtern")
    print("3. Nach Deadline filtern")
    print("4. Nach Stichwort filtern")
    print("0. Zurück zum Hauptmenü")

def frage_menuauswahl():
    """Fragt die gewünschte Menüauswahl ab."""
    return input("Bitte wähle eine Option: ").strip()


def zeige_verabschiedung():
    """Zeigt die Verabschiedung an."""
    print("Auf Wiedersehen!")

def filtermenu(aufgaben):
    """Steuert die Auswahl und Ausführung der Filterfunktionen."""
    aktualisiere_werte(aufgaben)

    zeige_filtermenu()
    while True:
        filterauswahl = frage_menuauswahl()
        if filterauswahl in ["0", "1", "2", "3", "4"]:
            break
        print("Ungültige Auswahl. Bitte eine Zahl von 0 bis 4 eingeben.")

    if filterauswahl == "1":
        if len(aufgaben) == 0:
            print("Keine Aufgaben gefunden.")
        zeige_aufgaben(sortiere_nach_score(aufgaben))

    elif filterauswahl == "2":
        zeige_aufgaben(filter_nach_quadrant(aufgaben))

    elif filterauswahl == "3":
        zeige_aufgaben(filter_nach_deadline(aufgaben))

    elif filterauswahl == "4":
        zeige_aufgaben(filter_nach_stichwort(aufgaben))

    elif filterauswahl == "0":
        return

def erfassung(aufgaben):
    """Erfasst Aufgaben, bis der Benutzer die Erfassung beendet."""
    while True:
        aufgabe = erfasse_aufgabe()

        if aufgabe is None:
            return

        aufgaben.append(aufgabe)
        speichere_und_melde(aufgaben)

        while True:
            print("\n1 = weitere Aufgabe erfassen, 2 = bestehende Aufgabe verwalten, "
                  "3 = Erfassung beenden")
            auswahl = frage_menuauswahl()

            if auswahl == "1":
                break
            elif auswahl == "2":
                verwalte_aufgaben(aufgaben)
            elif auswahl == "3":
                return
            else:
                print("Ungültige Auswahl. Bitte 1, 2 oder 3 eingeben.")

def main():
    aufgaben = lade_aufgaben()
    frage_import(aufgaben)

    while True:
        zeige_hauptmenu()
        auswahl = frage_menuauswahl()

        if auswahl == "1":
            erfassung(aufgaben)

        elif auswahl == "2":
            verwalte_aufgaben(aufgaben)

        elif auswahl == "3":
            filtermenu(aufgaben)

        elif auswahl == "4":
            exportiere_auswahl(aufgaben)

        elif auswahl == "0":
            if frage_ja_nein("Aufgaben als Kalenderdatei (.ics) exportieren? (j/n)"):
                exportiere_auswahl(aufgaben)
            break

        else:
            print("Ungültige Auswahl.")

    zeige_verabschiedung()


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):      # Ctrl+C oder Ctrl+D
        print("\nProgramm beendet.")
