"""Schnittstellen zwischen Geschäftslogik und Datenzugriff (ADR-04, DIP)."""

from abc import ABC, abstractmethod

from vokabeltrainer.logik.modelle import Lernrichtung, Lernstand, Profil, Wort


class IProfilSpeicher(ABC):
    """Laden und Speichern von Profilen."""

    @abstractmethod
    def lade_profile(self) -> list[Profil]:
        """Liefert alle gespeicherten Profile."""

    @abstractmethod
    def speichere_profil(self, profil: Profil) -> None:
        """Speichert ein neues Profil dauerhaft (REQ-08)."""


class ILernstandSpeicher(ABC):
    """Laden und Speichern des Lernstands je Profil und Lernrichtung (REQ-07)."""

    @abstractmethod
    def lade_lernstand(self, profil: Profil, richtung: Lernrichtung) -> Lernstand:
        """Liefert den Lernstand; ohne gespeicherte Daten einen leeren Lernstand."""

    @abstractmethod
    def speichere_lernstand(self, lernstand: Lernstand) -> None:
        """Speichert den Lernstand dauerhaft (REQ-08, NFR-04)."""


class IWortschatz(ABC):
    """Zugriff auf den vorbereiteten Wortschatz (ADR-03)."""

    @abstractmethod
    def themen(self, sprachpaar: str) -> list[str]:
        """Liefert die Themen eines Sprachpaares."""

    @abstractmethod
    def woerter(self, sprachpaar: str, thema: str) -> list[Wort]:
        """Liefert die Wörter eines Themas."""
