import unittest

from vokabeltrainer.logik.modelle import Lernrichtung, Lernstand, Profil, WortStatus


class TestLernrichtung(unittest.TestCase):
    def test_vier_lernrichtungen(self):
        """REQ-09 / AK-03.1: genau vier Lernrichtungen."""
        self.assertEqual(len(list(Lernrichtung)), 4)

    def test_sprachpaar_und_ziel(self):
        """REQ-10: Sprachpaar und Zielsprache je Lernrichtung."""
        self.assertEqual(Lernrichtung.DE_EN.sprachpaar(), "englisch-deutsch")
        self.assertEqual(Lernrichtung.RU_DE.sprachpaar(), "russisch-deutsch")
        self.assertTrue(Lernrichtung.EN_DE.deutsch_ist_ziel())
        self.assertFalse(Lernrichtung.DE_RU.deutsch_ist_ziel())


class TestLernstand(unittest.TestCase):
    def setUp(self):
        self.lernstand = Lernstand(Profil("Max"), Lernrichtung.EN_DE)

    def test_unbekanntes_wort_hat_leeren_status(self):
        self.assertEqual(self.lernstand.status_von("x"), WortStatus())

    def test_nach_drei_richtigen_gelernt(self):
        """REQ-27 / AK-12.1: dreimal hintereinander richtig -> gelernt."""
        for _ in range(3):
            self.lernstand.verbuchen("w", True)
        self.assertTrue(self.lernstand.status_von("w").ist_gelernt())

    def test_zwei_richtige_noch_nicht_gelernt(self):
        for _ in range(2):
            self.lernstand.verbuchen("w", True)
        self.assertFalse(self.lernstand.status_von("w").ist_gelernt())

    def test_falsche_antwort_entfernt_gelernt(self):
        """REQ-28 / AK-12.2: falsche Antwort -> nicht mehr gelernt, zuletzt falsch."""
        for _ in range(3):
            self.lernstand.verbuchen("w", True)
        self.lernstand.verbuchen("w", False)
        status = self.lernstand.status_von("w")
        self.assertFalse(status.ist_gelernt())
        self.assertTrue(status.zuletzt_falsch)
        self.assertEqual((status.antworten, status.richtige), (4, 3))


if __name__ == "__main__":
    unittest.main()
