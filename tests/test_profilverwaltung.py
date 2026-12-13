import unittest

from tests.fakes import FakeProfilSpeicher
from vokabeltrainer.logik.modelle import Profil
from vokabeltrainer.logik.profilverwaltung import ProfilError, Profilverwaltung


class TestProfilverwaltung(unittest.TestCase):
    def setUp(self):
        self.speicher = FakeProfilSpeicher()
        self.verwaltung = Profilverwaltung(self.speicher)

    def test_profil_anlegen(self):
        """REQ-01 / AK-01.1."""
        self.verwaltung.anlegen("Anna")
        self.assertEqual(self.verwaltung.profile(), [Profil("Anna")])

    def test_name_wird_bereinigt(self):
        self.assertEqual(self.verwaltung.anlegen("  Anna ").name, "Anna")

    def test_leerer_name_abgelehnt(self):
        """REQ-02 / AK-01.3."""
        with self.assertRaises(ProfilError):
            self.verwaltung.anlegen("   ")
        self.assertEqual(self.speicher.profile, [])

    def test_doppelter_name_abgelehnt(self):
        """REQ-03 / AK-01.2."""
        self.verwaltung.anlegen("Anna")
        with self.assertRaises(ProfilError):
            self.verwaltung.anlegen("Anna")

    def test_doppelter_name_ohne_gross_klein(self):
        """REQ-03 / AK-01.4."""
        self.verwaltung.anlegen("Max")
        with self.assertRaises(ProfilError):
            self.verwaltung.anlegen("max")
        self.assertEqual(len(self.speicher.profile), 1)


if __name__ == "__main__":
    unittest.main()
