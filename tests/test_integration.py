"""Integrationstests: Logik zusammen mit den echten JSON-Klassen und dem mitgelieferten Wortschatz.

Geprüft werden die Schnittstellen zwischen Geschäftslogik und Datenzugriff (ADR-04),
ohne Konsolen-UI und ohne Testimplementierungen aus ``fakes.py``.
"""

import json
import random
import tempfile
import unittest
from pathlib import Path

from vokabeltrainer.__main__ import WORTSCHATZ_ORDNER
from vokabeltrainer.daten.json_profilspeicher import JsonProfilSpeicher
from vokabeltrainer.daten.json_wortschatz import JsonWortschatz
from vokabeltrainer.logik.aufgaben import Auswahlaufgabe
from vokabeltrainer.logik.lerneinheit import Lerneinheit
from vokabeltrainer.logik.lernfortschritt import Lernfortschritt
from vokabeltrainer.logik.modelle import Lernrichtung
from vokabeltrainer.logik.profilverwaltung import Profilverwaltung


def antwort(aufgabe, richtig):
    """Liefert eine richtige oder falsche Eingabe; bei Auswahlaufgaben ist das eine Nummer."""
    if isinstance(aufgabe, Auswahlaufgabe):
        richtige_nummer = aufgabe.vorschlaege.index(aufgabe.loesung) + 1
        return str(richtige_nummer if richtig else richtige_nummer % 4 + 1)
    return aufgabe.loesung if richtig else "?"


def lerneinheit_bearbeiten(einheit, richtig):
    """Beantwortet alle Aufgaben der Lerneinheit richtig oder falsch und liefert das Ergebnis."""
    while (aufgabe := einheit.naechste_aufgabe()) is not None:
        einheit.beantworten(aufgabe, antwort(aufgabe, richtig))
    return einheit.ergebnis()


class TestLogikMitJsonDateien(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.ordner = Path(self._tmp.name)
        self.wortschatz = JsonWortschatz(WORTSCHATZ_ORDNER)

    def neu_starten(self):
        """Erzeugt alle Objekte neu, wie bei einem Neustart des Programms."""
        speicher = JsonProfilSpeicher(self.ordner)
        return (
            Profilverwaltung(speicher),
            Lerneinheit(self.wortschatz, speicher, zufall=random.Random(7)),
            Lernfortschritt(self.wortschatz, speicher),
        )

    def test_lernstand_wird_gespeichert_und_wieder_geladen(self):
        """REQ-08 / AK-02.3."""
        profile, einheit, _ = self.neu_starten()
        anna = profile.anlegen("Anna")
        einheit.starten(anna, Lernrichtung.EN_DE, "Sport")
        self.assertEqual(lerneinheit_bearbeiten(einheit, richtig=True), 10)

        profile, _, fortschritt = self.neu_starten()
        self.assertEqual([p.name for p in profile.profile()], ["Anna"])
        ergebnis = fortschritt.berechnen(profile.profile()[0], Lernrichtung.EN_DE, "Sport")
        self.assertEqual(ergebnis.prozent_richtig, 100)
        self.assertEqual(ergebnis.gesamt, 14)

    def test_lernstand_getrennt_nach_profil_und_richtung(self):
        """REQ-07 / AK-02.2."""
        profile, einheit, fortschritt = self.neu_starten()
        anna, ben = profile.anlegen("Anna"), profile.anlegen("Ben")
        einheit.starten(anna, Lernrichtung.EN_DE, "Schule")
        lerneinheit_bearbeiten(einheit, richtig=True)
        einheit.starten(ben, Lernrichtung.EN_DE, "Schule")
        lerneinheit_bearbeiten(einheit, richtig=False)

        self.assertEqual(
            fortschritt.berechnen(anna, Lernrichtung.EN_DE, "Schule").prozent_richtig, 100
        )
        self.assertEqual(
            fortschritt.berechnen(ben, Lernrichtung.EN_DE, "Schule").prozent_richtig, 0
        )
        self.assertIsNone(
            fortschritt.berechnen(anna, Lernrichtung.DE_EN, "Schule").prozent_richtig
        )

    def test_falsche_woerter_kommen_nach_neustart_zuerst(self):
        """REQ-26 / AK-11.1: über die JSON-Datei hinweg."""
        profile, einheit, _ = self.neu_starten()
        anna = profile.anlegen("Anna")
        einheit.starten(anna, Lernrichtung.RU_DE, "Restaurant")
        falsch_ids = []
        while (aufgabe := einheit.naechste_aufgabe()) is not None:
            if len(falsch_ids) < 3 and aufgabe.wort.id not in falsch_ids:
                falsch_ids.append(aufgabe.wort.id)
            einheit.beantworten(aufgabe, antwort(aufgabe, aufgabe.wort.id not in falsch_ids))
        einheit.ergebnis()

        _, einheit, _ = self.neu_starten()
        einheit.starten(anna, Lernrichtung.RU_DE, "Restaurant")
        erste_drei = [einheit.naechste_aufgabe().wort.id for _ in range(3)]
        self.assertCountEqual(erste_drei, falsch_ids)

    def test_profildatei_mit_umlauten_und_kyrillisch(self):
        """NFR-07, ADR-02: UTF-8 in den gespeicherten Dateien."""
        profile, einheit, _ = self.neu_starten()
        profil = profile.anlegen("Jürgen Дмитрий")
        einheit.starten(profil, Lernrichtung.DE_RU, "Lebensmittel")
        lerneinheit_bearbeiten(einheit, richtig=True)

        dateien = list(self.ordner.glob("*.json"))
        self.assertEqual(len(dateien), 1)
        inhalt = json.loads(dateien[0].read_text(encoding="utf-8"))
        self.assertEqual(inhalt["name"], "Jürgen Дмитрий")
        self.assertIn("DE_RU", inhalt["lernstand"])
        self.assertEqual(self.neu_starten()[0].profile()[0].name, "Jürgen Дмитрий")


if __name__ == "__main__":
    unittest.main()
