import unittest

from tests.fakes import PROFIL, RICHTUNG, FakeLernstandSpeicher, FakeWortschatz, beispielwoerter
from vokabeltrainer.logik.lernfortschritt import Fortschritt, Lernfortschritt


class TestLernfortschritt(unittest.TestCase):
    def setUp(self):
        self.speicher = FakeLernstandSpeicher()
        self.fortschritt = Lernfortschritt(FakeWortschatz(beispielwoerter(15)), self.speicher)

    def test_ohne_antworten(self):
        """REQ-32 / UC-06 3a."""
        ergebnis = self.fortschritt.berechnen(PROFIL, RICHTUNG, "Reisen")
        self.assertEqual(ergebnis, Fortschritt(gelernt=0, gesamt=15, prozent_richtig=None))

    def test_gelernte_und_prozent(self):
        """REQ-30, REQ-31 / AK-13.1, AK-13.2: 6 von 15 gelernt, 15 von 20 richtig = 75 %."""
        for i in range(1, 7):
            self.speicher.setze(PROFIL, RICHTUNG, f"w-{i:02d}", richtig_in_folge=3)
        self.speicher.setze(PROFIL, RICHTUNG, "w-10", antworten=20, richtige=15)
        ergebnis = self.fortschritt.berechnen(PROFIL, RICHTUNG, "Reisen")
        self.assertEqual(ergebnis, Fortschritt(gelernt=6, gesamt=15, prozent_richtig=75))


if __name__ == "__main__":
    unittest.main()
