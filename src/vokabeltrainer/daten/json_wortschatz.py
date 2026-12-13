"""Laden des mitgelieferten Wortschatzes aus JSON-Dateien (ADR-03)."""

import json
from pathlib import Path

from vokabeltrainer.logik.modelle import Wort
from vokabeltrainer.logik.schnittstellen import IWortschatz


class JsonWortschatz(IWortschatz):
    """Liest ``<ordner>/<sprachpaar>/<thema>.json``; eine Datei je Sprachpaar und Thema."""

    def __init__(self, ordner: Path) -> None:
        """Merkt sich den Ordner mit den Wortschatzdateien."""
        self._ordner = ordner

    def themen(self, sprachpaar: str) -> list[str]:
        """Liefert die Namen aller Themen eines Sprachpaares, alphabetisch sortiert."""
        return sorted(daten["thema"] for daten in self._dateien(sprachpaar))

    def woerter(self, sprachpaar: str, thema: str) -> list[Wort]:
        """Liefert die Wörter eines Themas; unbekannte Themen liefern eine leere Liste."""
        for daten in self._dateien(sprachpaar):
            if daten["thema"] == thema:
                return [Wort(**eintrag) for eintrag in daten["woerter"]]
        return []

    def _dateien(self, sprachpaar: str) -> list[dict]:
        """Liest alle Themendateien eines Sprachpaares."""
        ordner = self._ordner / sprachpaar
        return [
            json.loads(pfad.read_text(encoding="utf-8")) for pfad in sorted(ordner.glob("*.json"))
        ]
