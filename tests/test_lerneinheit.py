import os
import random
import subprocess
import sys
import unittest
from collections import Counter
from pathlib import Path

from tests.fakes import PROFIL, RICHTUNG, FakeLernstandSpeicher, FakeWortschatz, beispielwoerter
from vokabeltrainer.logik.aufgaben import Auswahlaufgabe
from vokabeltrainer.logik.lerneinheit import Lerneinheit
from vokabeltrainer.logik.modelle import Aufgabentyp, Lernrichtung


def alle_aufgaben(einheit):
    aufgaben = []
    while (aufgabe := einheit.naechste_aufgabe()) is not None:
        aufgaben.append(aufgabe)
    return aufgaben


class TestLerneinheit(unittest.TestCase):
    def setUp(self):
        self.woerter = beispielwoerter(15)
        self.speicher = FakeLernstandSpeicher()
        self.einheit = Lerneinheit(
            FakeWortschatz(self.woerter), self.speicher, zufall=random.Random(1)
        )

    def starten(self, richtung=RICHTUNG):
        self.einheit.starten(PROFIL, richtung, "Reisen")

    def test_zehn_aufgaben_aus_dem_thema(self):
        """REQ-12, REQ-14 / AK-04.2."""
        self.starten()
        aufgaben = alle_aufgaben(self.einheit)
        self.assertEqual(len(aufgaben), 10)
        ids = {w.id for w in self.woerter}
        self.assertTrue(all(a.wort.id in ids for a in aufgaben))
        self.assertEqual(len({a.wort.id for a in aufgaben}), 10)

    def test_jeder_aufgabentyp_mindestens_einmal(self):
        """REQ-15 / AK-08.1 (mit mehreren Zufallswerten)."""
        for saat in range(20):
            einheit = Lerneinheit(
                FakeWortschatz(self.woerter), self.speicher, zufall=random.Random(saat)
            )
            einheit.starten(PROFIL, RICHTUNG, "Reisen")
            typen = Counter(a.typ for a in alle_aufgaben(einheit))
            self.assertEqual(set(typen), set(Aufgabentyp))

    def test_frage_und_loesung_je_lernrichtung(self):
        """REQ-10, REQ-22 / AK-03.2, AK-07.1."""
        for richtung in (Lernrichtung.EN_DE, Lernrichtung.DE_EN):
            self.starten(richtung)
            for aufgabe in alle_aufgaben(self.einheit):
                wort = aufgabe.wort
                deutsch_gefragt = (aufgabe.typ is Aufgabentyp.GEGENRICHTUNG) == (
                    richtung.deutsch_ist_ziel()
                )
                erwartet = (
                    (wort.deutsch, wort.fremd) if deutsch_gefragt else (wort.fremd, wort.deutsch)
                )
                self.assertEqual((aufgabe.frage, aufgabe.loesung), erwartet)

    def test_auswahl_hat_vier_vorschlaege(self):
        """REQ-20 / AK-06.1."""
        self.starten()
        auswahl = [a for a in alle_aufgaben(self.einheit) if isinstance(a, Auswahlaufgabe)]
        self.assertTrue(auswahl)
        thema_deutsch = {w.deutsch for w in self.woerter}
        for aufgabe in auswahl:
            self.assertEqual(len(aufgabe.vorschlaege), 4)
            self.assertEqual(len(set(aufgabe.vorschlaege)), 4)
            self.assertEqual(aufgabe.vorschlaege.count(aufgabe.loesung), 1)
            self.assertTrue(set(aufgabe.vorschlaege) <= thema_deutsch)

    def test_fehler_am_ende_wiederholen(self):
        """REQ-25 / AK-10.1: falsche Wörter am Ende genau einmal erneut."""
        self.starten()
        falsch = []
        for _ in range(10):
            aufgabe = self.einheit.naechste_aufgabe()
            if len(falsch) < 2:
                self.einheit.beantworten(aufgabe, "falsch")
                falsch.append(aufgabe)
            else:
                self.einheit.beantworten(aufgabe, self.richtige_antwort(aufgabe))
        wiederholt = alle_aufgaben(self.einheit)
        self.assertEqual(wiederholt, falsch)

    def test_ohne_fehler_keine_wiederholung(self):
        """AK-10.2."""
        self.starten()
        for _ in range(10):
            aufgabe = self.einheit.naechste_aufgabe()
            self.einheit.beantworten(aufgabe, self.richtige_antwort(aufgabe))
        self.assertIsNone(self.einheit.naechste_aufgabe())

    def test_ergebnis_ohne_wiederholungen(self):
        """REQ-33 / AK-14.1, AK-14.2: 7 von 10, Wiederholungen zählen nicht."""
        self.starten()
        for i in range(10):
            aufgabe = self.einheit.naechste_aufgabe()
            antwort = "falsch" if i < 3 else self.richtige_antwort(aufgabe)
            self.einheit.beantworten(aufgabe, antwort)
        while (aufgabe := self.einheit.naechste_aufgabe()) is not None:
            self.einheit.beantworten(aufgabe, self.richtige_antwort(aufgabe))
        self.assertEqual(self.einheit.ergebnis(), 7)
        self.assertEqual(self.einheit.anzahl_aufgaben(), 10)

    def test_ergebnis_speichert_lernstand(self):
        """REQ-08: Lernstand wird am Ende gespeichert."""
        self.starten()
        aufgabe = self.einheit.naechste_aufgabe()
        self.einheit.beantworten(aufgabe, self.richtige_antwort(aufgabe))
        self.einheit.ergebnis()
        self.assertEqual(self.speicher.gespeichert, 1)
        gespeichert = self.speicher.lade_lernstand(PROFIL, RICHTUNG)
        self.assertEqual(gespeichert.status_von(aufgabe.wort.id).richtige, 1)

    def test_zuletzt_falsche_zuerst(self):
        """REQ-26 / AK-11.1."""
        for wort_id in ("w-14", "w-15"):
            self.speicher.setze(PROFIL, RICHTUNG, wort_id, zuletzt_falsch=True, antworten=1)
        self.starten()
        erste = {self.einheit.naechste_aufgabe().wort.id for _ in range(2)}
        self.assertEqual(erste, {"w-14", "w-15"})

    def test_gelernte_nicht_wenn_genug_offene(self):
        """REQ-29 / AK-12.3: 15 Wörter, 3 gelernt -> keine gelernten."""
        gelernt = {"w-01", "w-02", "w-03"}
        for wort_id in gelernt:
            self.speicher.setze(PROFIL, RICHTUNG, wort_id, richtig_in_folge=3)
        self.starten()
        ids = {a.wort.id for a in alle_aufgaben(self.einheit)}
        self.assertFalse(ids & gelernt)

    def test_gelernte_zum_auffuellen(self):
        """REQ-29 / AK-12.4: 15 Wörter, 8 gelernt -> 7 offene + 3 gelernte."""
        gelernt = {f"w-{i:02d}" for i in range(1, 9)}
        for wort_id in gelernt:
            self.speicher.setze(PROFIL, RICHTUNG, wort_id, richtig_in_folge=3)
        self.starten()
        ids = {a.wort.id for a in alle_aufgaben(self.einheit)}
        self.assertEqual(len(ids - gelernt), 7)
        self.assertEqual(len(ids & gelernt), 3)

    def test_beantworten_ohne_start(self):
        einheit = Lerneinheit(FakeWortschatz(self.woerter), self.speicher)
        aufgabe = None
        with self.assertRaises(RuntimeError):
            einheit.beantworten(aufgabe, "x")

    def test_vorschlaege_mit_fester_saat_reproduzierbar(self):
        """Fehler #22: gleiche Saat liefert in jedem Programmlauf die gleichen Vorschläge."""
        code = (
            "import random, tests\n"
            "from tests.fakes import PROFIL, RICHTUNG, FakeLernstandSpeicher, FakeWortschatz,"
            " beispielwoerter\n"
            "from vokabeltrainer.logik.lerneinheit import Lerneinheit\n"
            "e = Lerneinheit(FakeWortschatz(beispielwoerter()), FakeLernstandSpeicher(),"
            " zufall=random.Random(1))\n"
            "e.starten(PROFIL, RICHTUNG, 'Reisen')\n"
            "while (a := e.naechste_aufgabe()) is not None:\n"
            "    print(getattr(a, 'vorschlaege', None))\n"
        )
        projekt = Path(__file__).resolve().parent.parent
        ausgaben = set()
        for hash_saat in ("1", "2", "3"):
            lauf = subprocess.run(
                [sys.executable, "-c", code],
                cwd=projekt,
                env={**os.environ, "PYTHONHASHSEED": hash_saat},
                capture_output=True,
                text=True,
                check=True,
            )
            ausgaben.add(lauf.stdout)
        self.assertEqual(len(ausgaben), 1)

    @staticmethod
    def richtige_antwort(aufgabe):
        if isinstance(aufgabe, Auswahlaufgabe):
            return str(aufgabe.vorschlaege.index(aufgabe.loesung) + 1)
        return aufgabe.loesung


if __name__ == "__main__":
    unittest.main()
