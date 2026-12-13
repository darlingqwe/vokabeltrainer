"""Aufgaben einer Lerneinheit und ihre Antwortprüfung (Strategy-Muster, OCP)."""

from abc import ABC, abstractmethod

from vokabeltrainer.logik.modelle import Aufgabentyp, Wort


def normalisieren(text: str) -> str:
    """Entfernt Leerzeichen am Anfang und Ende und ignoriert Groß-/Kleinschreibung (REQ-16)."""
    return text.strip().casefold()


class Aufgabe(ABC):
    """Gemeinsame Daten einer Aufgabe; die Prüfung legt die Unterklasse fest."""

    def __init__(self, typ: Aufgabentyp, wort: Wort, frage: str, loesung: str) -> None:
        """Erzeugt eine Aufgabe zu einem Wort mit Frage und richtiger Lösung."""
        self.typ = typ
        self.wort = wort
        self.frage = frage
        self.loesung = loesung

    @abstractmethod
    def pruefen(self, antwort: str) -> bool:
        """Prüft die Antwort des Lernenden."""


class Eintippaufgabe(Aufgabe):
    """Aufgabe mit eingetippter Antwort; auch für die Gegenrichtung (REQ-16, REQ-17, REQ-22)."""

    def pruefen(self, antwort: str) -> bool:
        """Vergleicht die normalisierte Antwort mit der Lösung (inkl. Artikel)."""
        return normalisieren(antwort) == normalisieren(self.loesung)


class Auswahlaufgabe(Aufgabe):
    """Aufgabe mit vier nummerierten Vorschlägen (REQ-20, REQ-21)."""

    def __init__(self, wort: Wort, frage: str, loesung: str, vorschlaege: list[str]) -> None:
        """Erzeugt eine Auswahlaufgabe; ``vorschlaege`` enthält die Lösung genau einmal."""
        super().__init__(Aufgabentyp.AUSWAHL, wort, frage, loesung)
        self.vorschlaege = vorschlaege

    def pruefen(self, antwort: str) -> bool:
        """Prüft, ob die eingegebene Nummer (1–4) auf die Lösung zeigt."""
        try:
            nummer = int(antwort.strip())
        except ValueError:
            return False
        if not 1 <= nummer <= len(self.vorschlaege):
            return False
        return self.vorschlaege[nummer - 1] == self.loesung
