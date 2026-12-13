import json
import tempfile
import unittest
from pathlib import Path

from vokabeltrainer.daten.json_profilspeicher import JsonProfilSpeicher
from vokabeltrainer.daten.json_wortschatz import JsonWortschatz
from vokabeltrainer.logik.modelle import Lernrichtung, Lernstand, Profil

WORTSCHATZ = Path(__file__).resolve().parent.parent / "src" / "vokabeltrainer" / "wortschatz"


class TestJsonProfilSpeicher(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.ordner = Path(self._tmp.name) / "profile"
        self.speicher = JsonProfilSpeicher(self.ordner)

    def tearDown(self):
        self._tmp.cleanup()

    def test_profile_speichern_und_laden(self):
        """REQ-01, REQ-04, REQ-08."""
        self.speicher.speichere_profil(Profil("Anna"))
        self.speicher.speichere_profil(Profil("Ben"))
        neu = JsonProfilSpeicher(self.ordner)
        self.assertEqual(neu.lade_profile(), [Profil("Anna"), Profil("Ben")])

    def test_lernstand_nach_neustart_vorhanden(self):
        """REQ-08 / AK-02.3."""
        anna = Profil("Anna")
        self.speicher.speichere_profil(anna)
        lernstand = Lernstand(anna, Lernrichtung.EN_DE)
        lernstand.verbuchen("schule-01", True)
        self.speicher.speichere_lernstand(lernstand)
        geladen = JsonProfilSpeicher(self.ordner).lade_lernstand(anna, Lernrichtung.EN_DE)
        self.assertEqual(geladen.status_von("schule-01").richtige, 1)

    def test_lernstand_je_profil_und_richtung_getrennt(self):
        """REQ-07 / AK-02.2."""
        anna, ben = Profil("Anna"), Profil("Ben")
        for profil in (anna, ben):
            self.speicher.speichere_profil(profil)
        lernstand = Lernstand(anna, Lernrichtung.EN_DE)
        lernstand.verbuchen("schule-01", True)
        self.speicher.speichere_lernstand(lernstand)
        self.assertEqual(
            self.speicher.lade_lernstand(ben, Lernrichtung.EN_DE)
            .status_von("schule-01")
            .antworten,
            0,
        )
        self.assertEqual(
            self.speicher.lade_lernstand(anna, Lernrichtung.DE_EN)
            .status_von("schule-01")
            .antworten,
            0,
        )

    def test_keine_temporaeren_dateien_und_gueltiges_json(self):
        """NFR-04: atomares Schreiben hinterlässt nur gültige Profildateien."""
        self.speicher.speichere_profil(Profil("Anna"))
        dateien = list(self.ordner.iterdir())
        self.assertEqual([d.name for d in dateien], ["profil-1.json"])
        self.assertEqual(json.loads(dateien[0].read_text(encoding="utf-8"))["name"], "Anna")


class TestWortschatzDateien(unittest.TestCase):
    def setUp(self):
        self.wortschatz = JsonWortschatz(WORTSCHATZ)

    def test_fuenf_themen_je_sprachpaar(self):
        """REQ-11."""
        for paar in ("englisch-deutsch", "russisch-deutsch"):
            self.assertEqual(
                self.wortschatz.themen(paar),
                ["Alltag", "Lebensmittel", "Restaurant", "Schule", "Sport"],
            )

    def test_inhalt_jedes_themas(self):
        """A-02, REQ-23, A-03: mind. 10 Wörter, mind. ein Slang, eindeutige IDs und Lösungen."""
        for paar in ("englisch-deutsch", "russisch-deutsch"):
            for thema in self.wortschatz.themen(paar):
                woerter = self.wortschatz.woerter(paar, thema)
                with self.subTest(paar=paar, thema=thema):
                    self.assertGreaterEqual(len(woerter), 10)
                    self.assertTrue(any(w.slang for w in woerter))
                    self.assertEqual(len({w.id for w in woerter}), len(woerter))
                    self.assertEqual(len({w.deutsch for w in woerter}), len(woerter))
                    self.assertEqual(len({w.fremd for w in woerter}), len(woerter))

    def test_unbekanntes_thema(self):
        self.assertEqual(self.wortschatz.woerter("englisch-deutsch", "Gibt es nicht"), [])


if __name__ == "__main__":
    unittest.main()
