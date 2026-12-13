"""Fachliche Datenklassen und Aufzählungen des Vokabeltrainers."""

from dataclasses import dataclass, field
from enum import Enum

GELERNT_AB = 3
"""Anzahl richtiger Antworten in Folge, ab der ein Wort als gelernt gilt (REQ-27)."""


class Lernrichtung(Enum):
    """Die vier wählbaren Lernrichtungen (REQ-09)."""

    EN_DE = "Englisch -> Deutsch"
    DE_EN = "Deutsch -> Englisch"
    RU_DE = "Russisch -> Deutsch"
    DE_RU = "Deutsch -> Russisch"

    def sprachpaar(self) -> str:
        """Liefert das Sprachpaar, dessen Wortschatz verwendet wird (ADR-03)."""
        if self in (Lernrichtung.EN_DE, Lernrichtung.DE_EN):
            return "englisch-deutsch"
        return "russisch-deutsch"

    def deutsch_ist_ziel(self) -> bool:
        """Gibt an, ob in dieser Lernrichtung ins Deutsche übersetzt wird (REQ-10)."""
        return self in (Lernrichtung.EN_DE, Lernrichtung.RU_DE)


class Aufgabentyp(Enum):
    """Die drei Aufgabentypen einer Lerneinheit (Z1, REQ-15)."""

    EINTIPPEN = "Übersetzung eintippen"
    AUSWAHL = "Aus vier Vorschlägen wählen"
    GEGENRICHTUNG = "In die Gegenrichtung übersetzen"


@dataclass(frozen=True)
class Profil:
    """Lokales Nutzerprofil ohne Passwort (REQ-01)."""

    name: str


@dataclass(frozen=True)
class Wort:
    """Ein Eintrag des vorbereiteten Wortschatzes (ADR-03).

    ``fremd`` ist das englische bzw. russische Wort, ``deutsch`` die deutsche
    Übersetzung (Nomen mit Artikel, REQ-17).
    """

    id: str
    fremd: str
    deutsch: str
    slang: bool = False


@dataclass
class WortStatus:
    """Lernstand eines einzelnen Wortes."""

    richtig_in_folge: int = 0
    zuletzt_falsch: bool = False
    antworten: int = 0
    richtige: int = 0

    def ist_gelernt(self) -> bool:
        """Gibt an, ob das Wort dreimal hintereinander richtig beantwortet wurde (REQ-27)."""
        return self.richtig_in_folge >= GELERNT_AB


@dataclass
class Lernstand:
    """Lernstand eines Profils in einer Lernrichtung (REQ-07)."""

    profil: Profil
    richtung: Lernrichtung
    _status: dict[str, WortStatus] = field(default_factory=dict)

    def status_von(self, wort_id: str) -> WortStatus:
        """Liefert den Status eines Wortes; unbekannte Wörter haben einen leeren Status."""
        return self._status.get(wort_id, WortStatus())

    def verbuchen(self, wort_id: str, richtig: bool) -> None:
        """Verbucht eine Antwort zu einem Wort (REQ-26 bis REQ-28)."""
        status = self._status.setdefault(wort_id, WortStatus())
        status.antworten += 1
        if richtig:
            status.richtige += 1
            status.richtig_in_folge += 1
            status.zuletzt_falsch = False
        else:
            status.richtig_in_folge = 0
            status.zuletzt_falsch = True

    def alle_status(self) -> dict[str, WortStatus]:
        """Liefert eine Kopie aller gespeicherten Wortstatus (für die Speicherung)."""
        return dict(self._status)
