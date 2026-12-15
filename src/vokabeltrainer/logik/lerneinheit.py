"""Lerneinheit: Wörter auswählen, Aufgaben erzeugen und Antworten auswerten (UC-04, UC-05)."""

import random

from vokabeltrainer.logik.aufgaben import Aufgabe, Auswahlaufgabe, Eintippaufgabe
from vokabeltrainer.logik.modelle import Aufgabentyp, Lernrichtung, Lernstand, Profil, Wort
from vokabeltrainer.logik.schnittstellen import ILernstandSpeicher, IWortschatz

ANZAHL_AUFGABEN = 10
"""Anzahl der Aufgaben einer Lerneinheit (REQ-14)."""

ANZAHL_VORSCHLAEGE = 4
"""Anzahl der Vorschläge einer Auswahlaufgabe (REQ-20)."""


class Lerneinheit:
    """Facade der Logik für das Lernen; die Konsolen-UI kennt nur diese Klasse."""

    def __init__(
        self,
        wortschatz: IWortschatz,
        speicher: ILernstandSpeicher,
        zufall: random.Random | None = None,
    ) -> None:
        """Erhält Wortschatz und Lernstandspeicher von außen (ADR-04).

        ``zufall`` erlaubt in Tests eine feste Reihenfolge.
        """
        self._wortschatz = wortschatz
        self._speicher = speicher
        self._zufall = zufall or random.Random()
        self._lernstand: Lernstand | None = None
        self._aufgaben: list[Aufgabe] = []
        self._wiederholungen: list[Aufgabe] = []
        self._falsch_beantwortet: list[Aufgabe] = []
        self._position = 0
        self._richtige = 0

    def themen(self, richtung: Lernrichtung) -> list[str]:
        """Liefert die Themen der gewählten Lernrichtung (REQ-11)."""
        return self._wortschatz.themen(richtung.sprachpaar())

    def starten(self, profil: Profil, richtung: Lernrichtung, thema: str) -> None:
        """Stellt eine neue Lerneinheit mit 10 Aufgaben zusammen (REQ-12, REQ-14)."""
        woerter = self._wortschatz.woerter(richtung.sprachpaar(), thema)
        self._lernstand = self._speicher.lade_lernstand(profil, richtung)
        auswahl = self._woerter_auswaehlen(woerter)
        self._aufgaben = self._aufgaben_erzeugen(auswahl, woerter, richtung)
        self._wiederholungen = []
        self._falsch_beantwortet = []
        self._position = 0
        self._richtige = 0

    def naechste_aufgabe(self) -> Aufgabe | None:
        """Liefert die nächste Aufgabe, danach die Wiederholungen; am Ende ``None`` (REQ-25)."""
        if self._position < len(self._aufgaben):
            aufgabe = self._aufgaben[self._position]
            self._position += 1
            return aufgabe
        if self._wiederholungen:
            return self._wiederholungen.pop(0)
        return None

    def beantworten(self, aufgabe: Aufgabe, antwort: str) -> bool:
        """Prüft eine Antwort und verbucht sie im Lernstand (REQ-16 bis REQ-19, REQ-27)."""
        if self._lernstand is None:
            raise RuntimeError("Die Lerneinheit wurde nicht gestartet.")
        richtig = aufgabe.pruefen(antwort)
        self._lernstand.verbuchen(aufgabe.wort.id, richtig)
        ist_wiederholung = aufgabe in self._falsch_beantwortet
        if not ist_wiederholung:
            if richtig:
                self._richtige += 1
            else:
                self._falsch_beantwortet.append(aufgabe)
                self._wiederholungen.append(aufgabe)
        return richtig

    def ergebnis(self) -> int:
        """Speichert den Lernstand und liefert die Anzahl richtiger Aufgaben (REQ-08, REQ-33).

        Wiederholungen zählen nicht zum Ergebnis.
        """
        if self._lernstand is not None:
            self._speicher.speichere_lernstand(self._lernstand)
        return self._richtige

    def anzahl_aufgaben(self) -> int:
        """Liefert die Anzahl der Aufgaben ohne Wiederholungen."""
        return len(self._aufgaben)

    def _woerter_auswaehlen(self, woerter: list[Wort]) -> list[Wort]:
        """Wählt bis zu 10 Wörter: zuerst zuletzt falsche, dann nicht gelernte, dann gelernte.

        Umsetzung von REQ-26 und REQ-29.
        """
        assert self._lernstand is not None
        falsch, offen, gelernt = [], [], []
        for wort in woerter:
            status = self._lernstand.status_von(wort.id)
            if status.zuletzt_falsch:
                falsch.append(wort)
            elif status.ist_gelernt():
                gelernt.append(wort)
            else:
                offen.append(wort)
        for gruppe in (falsch, offen, gelernt):
            self._zufall.shuffle(gruppe)
        return (falsch + offen + gelernt)[:ANZAHL_AUFGABEN]

    def _aufgabentypen(self, anzahl: int) -> list[Aufgabentyp]:
        """Verteilt die Aufgabentypen so, dass jeder mindestens einmal vorkommt (REQ-15)."""
        typen = list(Aufgabentyp)[:anzahl]
        typen += [self._zufall.choice(list(Aufgabentyp)) for _ in range(anzahl - len(typen))]
        self._zufall.shuffle(typen)
        return typen

    def _aufgaben_erzeugen(
        self, auswahl: list[Wort], alle: list[Wort], richtung: Lernrichtung
    ) -> list[Aufgabe]:
        """Erzeugt zu jedem ausgewählten Wort eine Aufgabe (REQ-10, REQ-20, REQ-22)."""
        aufgaben: list[Aufgabe] = []
        for wort, typ in zip(auswahl, self._aufgabentypen(len(auswahl)), strict=True):
            quelle, ziel = self._seiten(wort, richtung)
            if typ is Aufgabentyp.GEGENRICHTUNG:
                aufgaben.append(Eintippaufgabe(typ, wort, frage=ziel, loesung=quelle))
            elif typ is Aufgabentyp.AUSWAHL:
                vorschlaege = self._vorschlaege(wort, alle, richtung)
                aufgaben.append(Auswahlaufgabe(wort, quelle, ziel, vorschlaege))
            else:
                aufgaben.append(Eintippaufgabe(typ, wort, frage=quelle, loesung=ziel))
        return aufgaben

    def _vorschlaege(self, wort: Wort, alle: list[Wort], richtung: Lernrichtung) -> list[str]:
        """Liefert die Lösung und drei Übersetzungen anderer Wörter des Themas (REQ-20)."""
        loesung = self._seiten(wort, richtung)[1]
        # sorted: eine Menge hat keine feste Reihenfolge, mit gleicher Saat sollen die
        # Vorschläge in jedem Programmlauf gleich sein (Fehler #22).
        andere = sorted(
            {self._seiten(w, richtung)[1] for w in alle if w.id != wort.id} - {loesung}
        )
        self._zufall.shuffle(andere)
        vorschlaege = [loesung] + andere[: ANZAHL_VORSCHLAEGE - 1]
        self._zufall.shuffle(vorschlaege)
        return vorschlaege

    @staticmethod
    def _seiten(wort: Wort, richtung: Lernrichtung) -> tuple[str, str]:
        """Liefert (Frage, Lösung) für die Lernrichtung (REQ-10)."""
        if richtung.deutsch_ist_ziel():
            return wort.fremd, wort.deutsch
        return wort.deutsch, wort.fremd
