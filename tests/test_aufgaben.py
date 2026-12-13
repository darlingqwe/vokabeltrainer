import unittest

from vokabeltrainer.logik.aufgaben import Auswahlaufgabe, Eintippaufgabe
from vokabeltrainer.logik.modelle import Aufgabentyp, Wort

HAUS = Wort("w-01", "house", "das Haus")


class TestEintippaufgabe(unittest.TestCase):
    def setUp(self):
        self.aufgabe = Eintippaufgabe(Aufgabentyp.EINTIPPEN, HAUS, "house", "das Haus")

    def test_richtige_antwort(self):
        """REQ-16 / AK-05.1."""
        self.assertTrue(self.aufgabe.pruefen("das Haus"))

    def test_gross_klein_und_leerzeichen_ignoriert(self):
        """REQ-16 / AK-05.2."""
        self.assertTrue(self.aufgabe.pruefen("  das haus  "))

    def test_falsche_antwort(self):
        """REQ-19 / AK-05.3."""
        self.assertFalse(self.aufgabe.pruefen("die Maus"))

    def test_ohne_oder_mit_falschem_artikel_falsch(self):
        """REQ-17 / AK-05.4."""
        self.assertFalse(self.aufgabe.pruefen("Haus"))
        self.assertFalse(self.aufgabe.pruefen("der Haus"))

    def test_gegenrichtung(self):
        """REQ-22 / AK-07.1: Frage "das Haus", erwartet "house"."""
        aufgabe = Eintippaufgabe(Aufgabentyp.GEGENRICHTUNG, HAUS, "das Haus", "house")
        self.assertTrue(aufgabe.pruefen("house"))


class TestAuswahlaufgabe(unittest.TestCase):
    def setUp(self):
        vorschlaege = ["der Baum", "das Haus", "die Maus", "das Auto"]
        self.aufgabe = Auswahlaufgabe(HAUS, "house", "das Haus", vorschlaege)

    def test_typ(self):
        self.assertIs(self.aufgabe.typ, Aufgabentyp.AUSWAHL)

    def test_richtige_nummer(self):
        """REQ-21 / AK-06.2."""
        self.assertTrue(self.aufgabe.pruefen("2"))

    def test_falsche_nummer(self):
        """REQ-19 / AK-06.3."""
        self.assertFalse(self.aufgabe.pruefen("1"))

    def test_ungueltige_eingabe(self):
        self.assertFalse(self.aufgabe.pruefen("x"))
        self.assertFalse(self.aufgabe.pruefen("5"))


if __name__ == "__main__":
    unittest.main()
