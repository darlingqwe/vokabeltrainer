"""Lernfortschritt eines Themas berechnen (UC-06)."""

from dataclasses import dataclass

from vokabeltrainer.logik.modelle import Lernrichtung, Profil
from vokabeltrainer.logik.schnittstellen import ILernstandSpeicher, IWortschatz


@dataclass(frozen=True)
class Fortschritt:
    """Ergebnis der Auswertung; ``prozent_richtig`` ist ``None`` ohne Antworten (REQ-32)."""

    gelernt: int
    gesamt: int
    prozent_richtig: int | None


class Lernfortschritt:
    """Facade der Logik für die Anzeige des Lernfortschritts."""

    def __init__(self, wortschatz: IWortschatz, speicher: ILernstandSpeicher) -> None:
        """Erhält Wortschatz und Lernstandspeicher von außen (ADR-04)."""
        self._wortschatz = wortschatz
        self._speicher = speicher

    def berechnen(self, profil: Profil, richtung: Lernrichtung, thema: str) -> Fortschritt:
        """Zählt gelernte Wörter und den Anteil richtiger Antworten (REQ-30, REQ-31)."""
        woerter = self._wortschatz.woerter(richtung.sprachpaar(), thema)
        lernstand = self._speicher.lade_lernstand(profil, richtung)
        status = [lernstand.status_von(w.id) for w in woerter]
        gelernt = sum(1 for s in status if s.ist_gelernt())
        antworten = sum(s.antworten for s in status)
        richtige = sum(s.richtige for s in status)
        prozent = round(richtige * 100 / antworten) if antworten else None
        return Fortschritt(gelernt=gelernt, gesamt=len(woerter), prozent_richtig=prozent)
