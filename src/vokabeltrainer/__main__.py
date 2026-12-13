"""Programmstart: setzt die Objekte der drei Schichten zusammen (ADR-04).

Aufruf: ``python -m vokabeltrainer`` im Ordner ``src``.
"""

from pathlib import Path

from vokabeltrainer.daten.json_profilspeicher import JsonProfilSpeicher
from vokabeltrainer.daten.json_wortschatz import JsonWortschatz
from vokabeltrainer.logik.lerneinheit import Lerneinheit
from vokabeltrainer.logik.lernfortschritt import Lernfortschritt
from vokabeltrainer.logik.profilverwaltung import Profilverwaltung
from vokabeltrainer.praesentation.konsole import KonsolenUI

WORTSCHATZ_ORDNER = Path(__file__).parent / "wortschatz"
"""Mitgelieferter Wortschatz (ADR-03)."""

DATEN_ORDNER = Path.home() / ".vokabeltrainer" / "profile"
"""Lokaler Ordner für Profile und Lernstand (NFR-05)."""


def main() -> None:
    """Erzeugt Speicher, Logik und Konsolen-UI und startet das Programm."""
    profilspeicher = JsonProfilSpeicher(DATEN_ORDNER)
    wortschatz = JsonWortschatz(WORTSCHATZ_ORDNER)
    ui = KonsolenUI(
        Profilverwaltung(profilspeicher),
        Lerneinheit(wortschatz, profilspeicher),
        Lernfortschritt(wortschatz, profilspeicher),
    )
    ui.starten()


if __name__ == "__main__":
    main()
