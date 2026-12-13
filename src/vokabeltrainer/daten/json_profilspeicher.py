"""Speicherung von Profilen und Lernstand in lokalen JSON-Dateien (ADR-02)."""

import json
import os
import tempfile
from pathlib import Path

from vokabeltrainer.logik.modelle import Lernrichtung, Lernstand, Profil, WortStatus
from vokabeltrainer.logik.schnittstellen import ILernstandSpeicher, IProfilSpeicher


class JsonProfilSpeicher(IProfilSpeicher, ILernstandSpeicher):
    """Eine JSON-Datei je Profil im Ordner ``ordner`` (``profil-1.json``, ``profil-2.json`` …)."""

    def __init__(self, ordner: Path) -> None:
        """Legt den Datenordner bei Bedarf an."""
        self._ordner = ordner
        self._ordner.mkdir(parents=True, exist_ok=True)

    def lade_profile(self) -> list[Profil]:
        """Liest alle Profildateien in der Reihenfolge ihrer Nummer."""
        return [Profil(daten["name"]) for _, daten in self._dateien()]

    def speichere_profil(self, profil: Profil) -> None:
        """Legt eine neue Profildatei mit leerem Lernstand an."""
        if self._datei_von(profil) is not None:
            return
        nummer = max((self._nummer(p) for p, _ in self._dateien()), default=0) + 1
        pfad = self._ordner / f"profil-{nummer}.json"
        self._schreibe_atomar(pfad, {"name": profil.name, "lernstand": {}})

    def lade_lernstand(self, profil: Profil, richtung: Lernrichtung) -> Lernstand:
        """Liest den Lernstand des Profils in der Lernrichtung (REQ-07)."""
        gefunden = self._datei_von(profil)
        roh = gefunden[1]["lernstand"].get(richtung.name, {}) if gefunden else {}
        status = {wort_id: WortStatus(**werte) for wort_id, werte in roh.items()}
        return Lernstand(profil, richtung, status)

    def speichere_lernstand(self, lernstand: Lernstand) -> None:
        """Schreibt den Lernstand der Lernrichtung in die Profildatei (REQ-08, NFR-04)."""
        gefunden = self._datei_von(lernstand.profil)
        if gefunden is None:
            self.speichere_profil(lernstand.profil)
            gefunden = self._datei_von(lernstand.profil)
            assert gefunden is not None
        pfad, daten = gefunden
        daten["lernstand"][lernstand.richtung.name] = {
            wort_id: vars(status) for wort_id, status in lernstand.alle_status().items()
        }
        self._schreibe_atomar(pfad, daten)

    def _dateien(self) -> list[tuple[Path, dict]]:
        """Liefert alle Profildateien mit ihrem Inhalt, sortiert nach Nummer."""
        pfade = sorted(self._ordner.glob("profil-*.json"), key=self._nummer)
        return [(p, json.loads(p.read_text(encoding="utf-8"))) for p in pfade]

    def _datei_von(self, profil: Profil) -> tuple[Path, dict] | None:
        """Sucht die Datei eines Profils (Name ohne Groß-/Kleinschreibung)."""
        for pfad, daten in self._dateien():
            if daten["name"].casefold() == profil.name.casefold():
                return pfad, daten
        return None

    @staticmethod
    def _nummer(pfad: Path) -> int:
        """Liefert die Nummer aus ``profil-<nummer>.json``."""
        return int(pfad.stem.split("-")[1])

    @staticmethod
    def _schreibe_atomar(pfad: Path, daten: dict) -> None:
        """Schreibt erst in eine temporäre Datei und ersetzt dann die alte (NFR-04)."""
        fd, temp = tempfile.mkstemp(dir=pfad.parent, suffix=".tmp")
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as datei:
                json.dump(daten, datei, ensure_ascii=False, indent=2)
            os.replace(temp, pfad)
        except BaseException:
            Path(temp).unlink(missing_ok=True)
            raise
