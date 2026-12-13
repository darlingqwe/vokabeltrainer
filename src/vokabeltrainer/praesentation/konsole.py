"""Konsolen-UI: einzige Klasse mit print und input (NFR-09)."""

import sys

from vokabeltrainer.logik.aufgaben import Auswahlaufgabe
from vokabeltrainer.logik.lerneinheit import Lerneinheit
from vokabeltrainer.logik.lernfortschritt import Lernfortschritt
from vokabeltrainer.logik.modelle import Lernrichtung, Profil
from vokabeltrainer.logik.profilverwaltung import ProfilError, Profilverwaltung


class KonsolenUI:
    """Menüs, Eingaben und Ausgaben des Vokabeltrainers."""

    def __init__(
        self,
        profilverwaltung: Profilverwaltung,
        lerneinheit: Lerneinheit,
        lernfortschritt: Lernfortschritt,
    ) -> None:
        """Erhält die Facaden der Geschäftslogik (ADR-01)."""
        self._profilverwaltung = profilverwaltung
        self._lerneinheit = lerneinheit
        self._lernfortschritt = lernfortschritt
        self._profil: Profil | None = None

    def starten(self) -> None:
        """Startet das Programm: Profil wählen, dann Hauptmenü bis zum Beenden."""
        self._utf8_einstellen()
        print("=== Vokabeltrainer ===")
        try:
            self._profil = self._profil_waehlen()
            while True:
                auswahl = self._menue(
                    f"Hauptmenü ({self._profil.name})",
                    ["Lernen", "Lernfortschritt", "Profil wechseln", "Beenden"],
                )
                if auswahl == 1:
                    self._lernen()
                elif auswahl == 2:
                    self._fortschritt_zeigen()
                elif auswahl == 3:
                    self._profil = self._profil_waehlen()
                else:
                    break
        except (EOFError, KeyboardInterrupt):
            print()
        print("Auf Wiedersehen!")

    def _profil_waehlen(self) -> Profil:
        """Zeigt die Profile; ohne Profil wird sofort eines angelegt (UC-02, REQ-04 bis REQ-06)."""
        while True:
            profile = self._profilverwaltung.profile()
            if not profile:
                print("Es gibt noch kein Profil. Bitte lege eines an.")
                return self._profil_anlegen()
            auswahl = self._menue("Profil wählen", [p.name for p in profile] + ["Neues Profil"])
            if auswahl <= len(profile):
                return profile[auswahl - 1]
            return self._profil_anlegen()

    def _profil_anlegen(self) -> Profil:
        """Fragt nach einem Namen, bis er gültig ist (UC-01, REQ-01 bis REQ-03)."""
        while True:
            name = input("Name des Profils: ")
            try:
                profil = self._profilverwaltung.anlegen(name)
            except ProfilError as fehler:
                print(f"Fehler: {fehler}")
                continue
            print(f'Profil "{profil.name}" wurde angelegt.')
            return profil

    def _richtung_und_thema_waehlen(self) -> tuple[Lernrichtung, str]:
        """Lernrichtung und Thema wählen (UC-03, REQ-09, REQ-11)."""
        richtungen = list(Lernrichtung)
        nummer = self._menue("Lernrichtung wählen", [r.value for r in richtungen])
        richtung = richtungen[nummer - 1]
        themen = self._lerneinheit.themen(richtung)
        thema = themen[self._menue("Thema wählen", themen) - 1]
        return richtung, thema

    def _lernen(self) -> None:
        """Führt eine Lerneinheit durch und zeigt das Ergebnis (UC-04, UC-05)."""
        assert self._profil is not None
        richtung, thema = self._richtung_und_thema_waehlen()
        self._lerneinheit.starten(self._profil, richtung, thema)
        anzahl = self._lerneinheit.anzahl_aufgaben()
        nummer = 0
        while (aufgabe := self._lerneinheit.naechste_aufgabe()) is not None:
            nummer += 1
            kopf = f"Aufgabe {nummer}" if nummer <= anzahl else "Wiederholung"
            slang = " [Slang]" if aufgabe.wort.slang else ""
            print(f"\n{kopf} – {aufgabe.typ.value}")
            print(f"  {aufgabe.frage}{slang}")
            if isinstance(aufgabe, Auswahlaufgabe):
                for i, vorschlag in enumerate(aufgabe.vorschlaege, start=1):
                    print(f"  {i}) {vorschlag}")
                antwort = str(self._nummer_eingeben("Ihre Wahl: ", len(aufgabe.vorschlaege)))
            else:
                antwort = input("Ihre Antwort: ")
            if self._lerneinheit.beantworten(aufgabe, antwort):
                print("richtig")
            else:
                print(f"falsch – richtig ist: {aufgabe.loesung}")
        richtige = self._lerneinheit.ergebnis()
        print(f"\nErgebnis: {richtige} von {anzahl} richtig")

    def _fortschritt_zeigen(self) -> None:
        """Zeigt den Lernfortschritt eines Themas (UC-06, REQ-30 bis REQ-32)."""
        assert self._profil is not None
        richtung, thema = self._richtung_und_thema_waehlen()
        fortschritt = self._lernfortschritt.berechnen(self._profil, richtung, thema)
        print(f"\n{thema} ({richtung.value})")
        print(f"  {fortschritt.gelernt} von {fortschritt.gesamt} Wörtern gelernt")
        if fortschritt.prozent_richtig is None:
            print("  noch keine Antworten")
        else:
            print(f"  {fortschritt.prozent_richtig} % richtig")

    def _menue(self, titel: str, eintraege: list[str]) -> int:
        """Zeigt ein nummeriertes Menü und liefert die gewählte Nummer."""
        print(f"\n{titel}:")
        for i, eintrag in enumerate(eintraege, start=1):
            print(f"  {i}) {eintrag}")
        return self._nummer_eingeben("Ihre Wahl: ", len(eintraege))

    @staticmethod
    def _nummer_eingeben(text: str, anzahl: int) -> int:
        """Fragt eine Nummer von 1 bis ``anzahl`` ab, bis sie gültig ist (REQ-13, NFR-03)."""
        while True:
            eingabe = input(text).strip()
            if eingabe.isdigit() and 1 <= int(eingabe) <= anzahl:
                return int(eingabe)
            print(f"Ungültige Eingabe, bitte eine Zahl von 1 bis {anzahl} eingeben.")

    @staticmethod
    def _utf8_einstellen() -> None:
        """Stellt Ein- und Ausgabe auf UTF-8 für Umlaute und Kyrillisch (NFR-07)."""
        for strom in (sys.stdin, sys.stdout):
            if hasattr(strom, "reconfigure"):
                strom.reconfigure(encoding="utf-8")
