from frontend import erfasse_aufgabe
from speicherung import lade_aufgaben, speichere_aufgaben


def zeige_hauptmenu():
    """Zeigt das Hauptmenü an."""
    print("\n=== Eisenhower Planner ===")
    print("1. Neue Aufgabe erfassen")
    print("2. Aufgaben verwalten")
    print("3. Aufgaben anzeigen und filtern")
    print("4. Kalenderexport")
    print("0. Programm beenden")


def frage_menuauswahl():
    """Fragt die gewünschte Menüauswahl ab."""
    return input("Bitte wähle eine Option: ").strip()


def zeige_verabschiedung():
    """Zeigt die Verabschiedung an."""
    print("Auf Wiedersehen!")


def main():
    aufgaben = lade_aufgaben()

    while True:
        zeige_hauptmenu()
        auswahl = frage_menuauswahl()

        if auswahl == "1":
            aufgabe = erfasse_aufgabe()

            if aufgabe is not None:
                aufgaben.append(aufgabe)

                try:
                    speichere_aufgaben(aufgaben)
                    print("Aufgabe erfolgreich gespeichert.")
                except OSError:
                    aufgaben.remove(aufgabe)
                    print("Aufgabe konnte nicht gespeichert werden.")

        elif auswahl == "2":
            print("Aufgabenverwaltung noch nicht integriert.")

        elif auswahl == "3":
            print("Filterfunktion noch nicht integriert.")

        elif auswahl == "4":
            print("Kalenderexport noch nicht integriert.")

        elif auswahl == "0":
            break

        else:
            print("Ungültige Auswahl.")

    zeige_verabschiedung()


if __name__ == "__main__":
    main()
