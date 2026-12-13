"""Testimplementierungen der Speicherschnittstellen mit Daten im Speicher (ADR-04)."""

from vokabeltrainer.logik.modelle import Lernrichtung, Lernstand, Profil, Wort, WortStatus
from vokabeltrainer.logik.schnittstellen import ILernstandSpeicher, IProfilSpeicher, IWortschatz


class FakeProfilSpeicher(IProfilSpeicher):
    def __init__(self, profile=None):
        self.profile = list(profile or [])

    def lade_profile(self):
        return list(self.profile)

    def speichere_profil(self, profil):
        self.profile.append(profil)


class FakeLernstandSpeicher(ILernstandSpeicher):
    def __init__(self):
        self.daten = {}
        self.gespeichert = 0

    def lade_lernstand(self, profil, richtung):
        status = self.daten.get((profil.name, richtung), {})
        kopie = {k: WortStatus(**vars(v)) for k, v in status.items()}
        return Lernstand(profil, richtung, kopie)

    def speichere_lernstand(self, lernstand):
        self.gespeichert += 1
        self.daten[(lernstand.profil.name, lernstand.richtung)] = lernstand.alle_status()

    def setze(self, profil, richtung, wort_id, **werte):
        self.daten.setdefault((profil.name, richtung), {})[wort_id] = WortStatus(**werte)


class FakeWortschatz(IWortschatz):
    def __init__(self, woerter):
        self._woerter = woerter

    def themen(self, sprachpaar):
        return ["Reisen"]

    def woerter(self, sprachpaar, thema):
        return list(self._woerter) if thema == "Reisen" else []


def beispielwoerter(anzahl=15):
    """Erzeugt Wörter w-01 … w-nn; w-01 ist house/das Haus, w-02 ein Slang-Ausdruck."""
    woerter = [Wort("w-01", "house", "das Haus"), Wort("w-02", "chill", "chillen", slang=True)]
    woerter += [Wort(f"w-{i:02d}", f"word{i}", f"das Wort{i}") for i in range(3, anzahl + 1)]
    return woerter[:anzahl]


PROFIL = Profil("Max")
RICHTUNG = Lernrichtung.EN_DE
