

from score.score import lese_deadline, berechne


def zeige_eisenhower_hilfe():
    """Erklärt das Eisenhower Prinzip."""
    print("\n=== Neue Aufgabe erfassen ===")
    print("Das Eisenhower Prinzip hilft dir, Aufgaben")
    print("nach Wichtigkeit und Dringlichkeit einzuteilen.")
    print("\nQ1: Sofort erledigen")
    print("Q2: Planen")
    print("Q3: Delegieren")
    print("Q4: Eliminieren")
    print("\nQuadrant und Score werden automatisch berechnet.\n")


def frage_titel():
    """Fragt den Titel einer neuen Aufgabe ab."""

    while True:
        titel = input("Titel der Aufgabe: ").strip()

        if titel != "":
            return titel

        print("Bitte gib einen Titel ein.")


def frage_kurzbeschreibung():
    """Fragt eine optionale Kurzbeschreibung ab."""
    beschreibung = input("Kurzbeschreibung (optional): ").strip()
    return beschreibung


def frage_wichtigkeit():
    """Fragt die Wichtigkeit einer Aufgabe von 1 bis 5 ab."""

    while True:
        eingabe = input("Wichtigkeit (1 bis 5, ? für Hilfe): ").strip()

        if eingabe == "?":
            print("1 = Sehr wenig wichtig")
            print("2 = Eher wenig wichtig")
            print("3 = Mittelmässig wichtig")
            print("4 = Wichtig")
            print("5 = Sehr wichtig")
            print("Beispiel: Eine wichtige Prüfung vorbereiten = 5")

        else:
            try:
                wichtigkeit = int(eingabe)

                if 1 <= wichtigkeit <= 5:
                    return wichtigkeit

                print("Bitte gib eine Zahl zwischen 1 und 5 ein.")

            except ValueError:
                print("Ungültige Eingabe. Bitte gib eine ganze Zahl ein.")


def frage_dringlichkeit():
    """Fragt die Dringlichkeit einer Aufgabe ab."""

    while True:
        dringlichkeit = input(
            "Ist die Aufgabe dringend? (j/n, ? für Hilfe): "
        ).strip().lower()

        if dringlichkeit == "?":
            print("Dringend bedeutet, dass eine Aufgabe "
                  "zeitnah erledigt werden muss.")
            print("Beispiel: Eine Aufgabe, die heute erledigt sein muss.")

        elif dringlichkeit in ["j", "n"]:
            return dringlichkeit

        else:
            print("Ungültige Eingabe. Bitte j, n oder ? eingeben.")


def frage_deadline():
    """Fragt die Deadline einer Aufgabe ab."""

    while True:
        eingabe = input("Deadline (TT.MM.JJJJ HH:MM): ").strip()

        try:
            lese_deadline(eingabe)
            return eingabe

        except ValueError:
            print("Ungültige Deadline. Bitte Datum "
                  "und Uhrzeit korrekt eingeben.")


def zeige_vorschau(aufgabe, ergebnis):
    """Zeigt die erfasste Aufgabe vor dem Speichern an."""
    print("\n=== Aufgabenvorschau ===")
    print("Titel:", aufgabe["titel"])
    print("Kurzbeschreibung:", aufgabe["kurzbeschreibung"])
    print("Wichtigkeit:", aufgabe["wichtigkeit"])
    print("Dringlichkeit:", aufgabe["dringlichkeit"])
    print("Deadline:", aufgabe["deadline"])
    print("Quadrant:", ergebnis["quadrant"])
    print("Score:", ergebnis["score"])
    print("Begründung:", ergebnis["begruendung"])


def erfasse_aufgabe():
    """Erfasst, prüft und bestätigt eine neue Aufgabe."""
    zeige_eisenhower_hilfe()

    titel = frage_titel()
    beschreibung = frage_kurzbeschreibung()
    wichtigkeit = frage_wichtigkeit()
    dringlichkeit = frage_dringlichkeit()
    deadline = frage_deadline()
    aufgabe = {
        "titel": titel,
        "kurzbeschreibung": beschreibung,
        "wichtigkeit": wichtigkeit,
        "dringlichkeit": dringlichkeit,
        "deadline": deadline
    }
    while True:
        ergebnis = berechne(aufgabe)
        zeige_vorschau(aufgabe, ergebnis)
        while True:
            auswahl = input(
                "Aufgabe bestätigen (b), korrigieren (k) oder verwerfen (v)? "
            ).strip().lower()

            if auswahl in ["b", "k", "v"]:
                break

            print("Ungültige Eingabe. Bitte b, k oder v eingeben.")

        if auswahl == "b":
            aufgabe.update(ergebnis)
            print("Aufgabe bestätigt.")
            return aufgabe

        elif auswahl == "v":
            print("Aufgabe verworfen.")
            return None
        elif auswahl == "k":
            korrigiere_aufgabe(aufgabe)


def korrigiere_aufgabe(aufgabe):
    """Ermöglicht die Korrektur einer erfassten Aufgabe."""
    print("\n=== Aufgabe korrigieren ===")
    print("Was möchtest du korrigieren?")
    print("1 = Titel")
    print("2 = Kurzbeschreibung")
    print("3 = Wichtigkeit")
    print("4 = Dringlichkeit")
    print("5 = Deadline")

    while True:
        feld = input("Bitte wähle eine Zahl von 1 bis 5: ").strip()

        if feld in ["1", "2", "3", "4", "5"]:
            break

        print("Ungültige Auswahl. Bitte eine Zahl von 1 bis 5 eingeben.")

    if feld == "1":
        aufgabe["titel"] = frage_titel()
        print("Titel wurde korrigiert.")
    elif feld == "2":
        aufgabe["kurzbeschreibung"] = frage_kurzbeschreibung()
        print("Kurzbeschreibung wurde korrigiert.")
    elif feld == "3":
        aufgabe["wichtigkeit"] = frage_wichtigkeit()
        print("Wichtigkeit wurde korrigiert.")
    elif feld == "4":
        aufgabe["dringlichkeit"] = frage_dringlichkeit()
        print("Dringlichkeit wurde korrigiert.")
    elif feld == "5":
        aufgabe["deadline"] = frage_deadline()
        print("Deadline wurde korrigiert.")
