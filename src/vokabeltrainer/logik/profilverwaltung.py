"""Profilverwaltung: Profile auflisten und anlegen (UC-01, UC-02)."""

from vokabeltrainer.logik.modelle import Profil
from vokabeltrainer.logik.schnittstellen import IProfilSpeicher


class ProfilError(Exception):
    """Ein Profil kann nicht angelegt werden; die Meldung nennt den Grund."""


class Profilverwaltung:
    """Facade der Logik für alles rund um Profile."""

    def __init__(self, speicher: IProfilSpeicher) -> None:
        """Erhält den Profilspeicher von außen (ADR-04)."""
        self._speicher = speicher

    def profile(self) -> list[Profil]:
        """Liefert alle Profile (REQ-04)."""
        return self._speicher.lade_profile()

    def anlegen(self, name: str) -> Profil:
        """Legt ein Profil an und lehnt leere oder doppelte Namen ab (REQ-01 bis REQ-03).

        Raises:
            ProfilError: wenn der Name leer ist oder bereits existiert.

        """
        name = name.strip()
        if not name:
            raise ProfilError("Der Name darf nicht leer sein.")
        vorhandene = {p.name.casefold() for p in self._speicher.lade_profile()}
        if name.casefold() in vorhandene:
            raise ProfilError(f'Ein Profil "{name}" existiert bereits.')
        profil = Profil(name)
        self._speicher.speichere_profil(profil)
        return profil
