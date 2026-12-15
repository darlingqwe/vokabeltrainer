"""Systemtests: das ganze Programm über die Konsole mit simulierten Eingaben.

Alle drei Schichten laufen echt zusammen (Konsolen-UI, Logik, JSON-Dateien,
mitgelieferter Wortschatz). Nur ``input`` wird ersetzt und die Ausgabe mitgeschrieben.
Jeder Aufruf von ``Programm.ausfuehren`` entspricht einem Programmstart.
"""

import io
import random
import tempfile
import time
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from vokabeltrainer.__main__ import WORTSCHATZ_ORDNER
from vokabeltrainer.daten.json_profilspeicher import JsonProfilSpeicher
from vokabeltrainer.daten.json_wortschatz import JsonWortschatz
from vokabeltrainer.logik.aufgaben import Auswahlaufgabe
from vokabeltrainer.logik.lerneinheit import Lerneinheit
from vokabeltrainer.logik.lernfortschritt import Lernfortschritt
from vokabeltrainer.logik.modelle import Aufgabentyp, Lernrichtung
from vokabeltrainer.logik.profilverwaltung import Profilverwaltung
from vokabeltrainer.praesentation.konsole import KonsolenUI

RICHTIG = object()
"""Platzhalter: die richtige Antwort auf die aktuelle Aufgabe eingeben."""

FALSCH = object()
"""Platzhalter: eine falsche Antwort auf die aktuelle Aufgabe eingeben."""

ABBRUCH = object()
"""Platzhalter: Eingabe schließen (Strg+D / Strg+Z), wie beim Beenden des Terminals."""

# Menüeingaben: Hauptmenü 1 Lernen, 2 Lernfortschritt, 3 Profil wechseln, 4 Beenden.
# Die Themen sind alphabetisch sortiert, Thema 1 ist "Alltag".
LERNEN_EN_DE_ALLTAG = ["1", "1", "1"]
FORTSCHRITT_EN_DE_ALLTAG = ["2", "1", "1"]
BEENDEN = ["4"]


class BeobachteteLerneinheit(Lerneinheit):
    """Lerneinheit, die sich die gestellten Aufgaben merkt (nur für die Tests)."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.aktuell = None
        self.gestellt = []

    def naechste_aufgabe(self):
        self.aktuell = super().naechste_aufgabe()
        if self.aktuell is not None:
            self.gestellt.append(self.aktuell)
        return self.aktuell


class Programm:
    """Startet den Vokabeltrainer mit einem festen Datenordner und simulierten Eingaben."""

    def __init__(self, datenordner, saat=1):
        self.datenordner = Path(datenordner)
        self.saat = saat
        self.einheit = None
        self.wartezeiten = []
        self.ungueltig_bei_auswahl = []
        """Eingaben, die bei der ersten Auswahlaufgabe vor der Antwort eingegeben werden."""

    def ausfuehren(self, eingaben):
        """Führt einen Programmstart aus und liefert die gesamte Ausgabe."""
        speicher = JsonProfilSpeicher(self.datenordner)
        wortschatz = JsonWortschatz(WORTSCHATZ_ORDNER)
        self.einheit = BeobachteteLerneinheit(
            wortschatz, speicher, zufall=random.Random(self.saat)
        )
        ui = KonsolenUI(
            Profilverwaltung(speicher), self.einheit, Lernfortschritt(wortschatz, speicher)
        )
        offen = list(eingaben)
        letzte_eingabe = [None]

        def eingabe(_text=""):
            jetzt = time.perf_counter()
            if letzte_eingabe[0] is not None:
                self.wartezeiten.append(jetzt - letzte_eingabe[0])
            if not offen:
                raise AssertionError("Das Programm erwartet mehr Eingaben als vorgesehen.")
            wert = offen.pop(0)
            if wert is ABBRUCH:
                raise EOFError
            if wert is RICHTIG or wert is FALSCH:
                if self.ungueltig_bei_auswahl and isinstance(self.einheit.aktuell, Auswahlaufgabe):
                    offen.insert(0, wert)
                    wert = self.ungueltig_bei_auswahl.pop(0)
                else:
                    wert = self._antwort(wert is RICHTIG)
            letzte_eingabe[0] = time.perf_counter()
            return wert

        ausgabe = io.StringIO()
        with patch("builtins.input", eingabe), redirect_stdout(ausgabe):
            ui.starten()
        if offen:
            raise AssertionError(f"Nicht verbrauchte Eingaben: {offen}")
        return ausgabe.getvalue()

    def _antwort(self, richtig):
        aufgabe = self.einheit.aktuell
        if isinstance(aufgabe, Auswahlaufgabe):
            nummern = range(1, len(aufgabe.vorschlaege) + 1)
            passend = [
                n for n in nummern if (aufgabe.vorschlaege[n - 1] == aufgabe.loesung) == richtig
            ]
            return str(passend[0])
        return aufgabe.loesung if richtig else "falsche antwort"


class SystemtestBasis(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.programm = Programm(self._tmp.name)


class TestProfile(SystemtestBasis):
    def test_erster_start_legt_profil_an(self):
        """REQ-06, REQ-01 / AK-01.1."""
        ausgabe = self.programm.ausfuehren(["Anna", *BEENDEN])
        self.assertIn("Es gibt noch kein Profil", ausgabe)
        self.assertIn('Profil "Anna" wurde angelegt.', ausgabe)
        self.assertIn("Hauptmenü (Anna)", ausgabe)
        self.assertIn("Auf Wiedersehen!", ausgabe)

    def test_leere_und_doppelte_namen_werden_abgelehnt(self):
        """REQ-02, REQ-03, NFR-03 / AK-01.2, AK-01.3, AK-01.4."""
        self.programm.ausfuehren(["Max", *BEENDEN])
        ausgabe = self.programm.ausfuehren(["2", "", "   ", "Max", "max", "Anna", *BEENDEN])
        self.assertEqual(ausgabe.count("Der Name darf nicht leer sein."), 2)
        self.assertEqual(ausgabe.count("existiert bereits"), 2)
        self.assertIn('Profil "Anna" wurde angelegt.', ausgabe)

    def test_profil_auswaehlen_nach_neustart(self):
        """REQ-04, REQ-05 / AK-02.1."""
        self.programm.ausfuehren(["Anna", "3", "2", "Ben", *BEENDEN])
        ausgabe = self.programm.ausfuehren(["2", *BEENDEN])
        self.assertIn("1) Anna\n  2) Ben\n  3) Neues Profil", ausgabe)
        self.assertIn("Hauptmenü (Ben)", ausgabe)


class TestEingabepruefung(SystemtestBasis):
    def test_ungueltige_menuenummern_brechen_nicht_ab(self):
        """REQ-13, NFR-03: Äquivalenzklassen und Grenzwerte der Menüauswahl (1 bis 4).

        Ungültig: 0 und 5 (Grenzwerte), -1, keine Zahl, leere Eingabe, Kommazahl.
        Gültig: 4 (obere Grenze).
        """
        ungueltig = ["0", "5", "-1", "abc", "", "1.5"]
        ausgabe = self.programm.ausfuehren(["Anna", *ungueltig, *BEENDEN])
        self.assertEqual(ausgabe.count("Ungültige Eingabe"), len(ungueltig))
        self.assertIn("Auf Wiedersehen!", ausgabe)

    def test_ungueltige_nummer_bei_auswahlaufgabe(self):
        """REQ-13, REQ-21, NFR-03: Auswahlaufgabe nimmt nur 1 bis 4 an (Grenzwerte 0 und 5)."""
        self.programm.ungueltig_bei_auswahl = ["0", "5", "x"]
        ausgabe = self.programm.ausfuehren(
            ["Anna", *LERNEN_EN_DE_ALLTAG, *[RICHTIG] * 10, *BEENDEN]
        )
        self.assertEqual(
            ausgabe.count("Ungültige Eingabe, bitte eine Zahl von 1 bis 4 eingeben."), 3
        )
        self.assertIn("Ergebnis: 10 von 10 richtig", ausgabe)


class TestLerneinheit(SystemtestBasis):
    def test_alles_richtig_ohne_wiederholung(self):
        """REQ-14, REQ-15, REQ-18, REQ-33 / AK-08.1, AK-10.2, AK-14.1."""
        ausgabe = self.programm.ausfuehren(
            ["Anna", *LERNEN_EN_DE_ALLTAG, *[RICHTIG] * 10, *BEENDEN]
        )
        self.assertEqual(ausgabe.count("\nrichtig\n"), 10)
        self.assertIn("Ergebnis: 10 von 10 richtig", ausgabe)
        self.assertNotIn("Wiederholung", ausgabe)
        for typ in Aufgabentyp:
            self.assertIn(typ.value, ausgabe)

    def test_fehler_werden_am_ende_wiederholt(self):
        """REQ-19, REQ-25, REQ-33 / AK-05.3, AK-06.3, AK-10.1, AK-14.2."""
        antworten = [*[FALSCH] * 3, *[RICHTIG] * 7, *[RICHTIG] * 3]
        ausgabe = self.programm.ausfuehren(["Anna", *LERNEN_EN_DE_ALLTAG, *antworten, *BEENDEN])
        self.assertEqual(ausgabe.count("falsch – richtig ist:"), 3)
        self.assertEqual(ausgabe.count("Wiederholung –"), 3)
        self.assertIn("Ergebnis: 7 von 10 richtig", ausgabe)
        gestellt = self.programm.einheit.gestellt
        self.assertEqual([a.wort.id for a in gestellt[10:]], [a.wort.id for a in gestellt[:3]])

    def test_alle_woerter_aus_dem_gewaehlten_thema(self):
        """REQ-12 / AK-04.2."""
        self.programm.ausfuehren(["Anna", *LERNEN_EN_DE_ALLTAG, *[RICHTIG] * 10, *BEENDEN])
        woerter = JsonWortschatz(WORTSCHATZ_ORDNER).woerter("englisch-deutsch", "Alltag")
        ids = {w.id for w in woerter}
        self.assertTrue(all(a.wort.id in ids for a in self.programm.einheit.gestellt))

    def test_slang_wird_gekennzeichnet(self):
        """REQ-24 / AK-09.2, AK-09.3 (mehrere Zufallswerte, damit Slang vorkommt)."""
        slang_gesehen = 0
        for saat in range(1, 6):
            with self.subTest(saat=saat), tempfile.TemporaryDirectory() as ordner:
                programm = Programm(ordner, saat)
                ausgabe = programm.ausfuehren(
                    ["Anna", *LERNEN_EN_DE_ALLTAG, *[RICHTIG] * 10, *BEENDEN]
                )
                for aufgabe in programm.einheit.gestellt:
                    if aufgabe.wort.slang:
                        slang_gesehen += 1
                        self.assertIn(f"  {aufgabe.frage} [Slang]\n", ausgabe)
                    else:
                        self.assertIn(f"  {aufgabe.frage}\n", ausgabe)
                        self.assertNotIn(f"  {aufgabe.frage} [Slang]", ausgabe)
        self.assertGreater(slang_gesehen, 0)

    def test_russisch_mit_kyrillischen_zeichen(self):
        """REQ-09, REQ-10, NFR-07 / AK-03.1: vier Lernrichtungen, Kyrillisch in den Aufgaben."""
        ausgabe = self.programm.ausfuehren(["Anna", "1", "3", "1", *[RICHTIG] * 10, *BEENDEN])
        for richtung in Lernrichtung:
            self.assertIn(richtung.value, ausgabe)
        self.assertIn("Ergebnis: 10 von 10 richtig", ausgabe)
        kyrillisch = [
            a for a in self.programm.einheit.gestellt if any("а" <= z <= "я" for z in a.frage)
        ]
        self.assertTrue(kyrillisch)

    def test_antwortzeit_unter_einer_sekunde(self):
        """NFR-01: Ergebnis und nächste Aufgabe in höchstens 1 Sekunde."""
        self.programm.ausfuehren(["Anna", *LERNEN_EN_DE_ALLTAG, *[RICHTIG] * 10, *BEENDEN])
        self.assertLess(max(self.programm.wartezeiten), 1.0)


class TestLernfortschrittUndSpeicherung(SystemtestBasis):
    def test_fortschritt_vor_und_nach_einer_lerneinheit(self):
        """REQ-30, REQ-31, REQ-32 / AK-13.1, AK-13.2."""
        ausgabe = self.programm.ausfuehren(
            [
                "Anna",
                *FORTSCHRITT_EN_DE_ALLTAG,
                *LERNEN_EN_DE_ALLTAG,
                *[RICHTIG] * 10,
                *FORTSCHRITT_EN_DE_ALLTAG,
                *BEENDEN,
            ]
        )
        vorher, nachher = ausgabe.split("Ergebnis: 10 von 10 richtig")
        self.assertIn("0 von 14 Wörtern gelernt", vorher)
        self.assertIn("noch keine Antworten", vorher)
        self.assertIn("0 von 14 Wörtern gelernt", nachher)
        self.assertIn("100 % richtig", nachher)

    def test_lernstand_bleibt_nach_neustart_erhalten(self):
        """REQ-08 / AK-02.3."""
        self.programm.ausfuehren(["Anna", *LERNEN_EN_DE_ALLTAG, *[RICHTIG] * 10, *BEENDEN])
        ausgabe = self.programm.ausfuehren(["1", *FORTSCHRITT_EN_DE_ALLTAG, *BEENDEN])
        self.assertIn("100 % richtig", ausgabe)

    def test_profile_sind_getrennt(self):
        """REQ-07 / AK-02.2."""
        self.programm.ausfuehren(["Anna", *LERNEN_EN_DE_ALLTAG, *[RICHTIG] * 10, *BEENDEN])
        ausgabe = self.programm.ausfuehren(
            ["2", "Ben", *LERNEN_EN_DE_ALLTAG, *[FALSCH] * 10, *[FALSCH] * 10, *BEENDEN]
        )
        self.assertIn("Ergebnis: 0 von 10 richtig", ausgabe)
        ausgabe = self.programm.ausfuehren(["1", *FORTSCHRITT_EN_DE_ALLTAG, *BEENDEN])
        self.assertIn("Hauptmenü (Anna)", ausgabe)
        self.assertIn("100 % richtig", ausgabe)

    def test_abbruch_waehrend_lerneinheit(self):
        """NFR-04: Abbruch mitten in der Lerneinheit, gespeicherter Lernstand bleibt lesbar."""
        self.programm.ausfuehren(["Anna", *LERNEN_EN_DE_ALLTAG, *[RICHTIG] * 10, *BEENDEN])
        ausgabe = self.programm.ausfuehren(["1", *LERNEN_EN_DE_ALLTAG, *[FALSCH] * 3, ABBRUCH])
        self.assertIn("Auf Wiedersehen!", ausgabe)
        ausgabe = self.programm.ausfuehren(["1", *FORTSCHRITT_EN_DE_ALLTAG, *BEENDEN])
        self.assertIn("100 % richtig", ausgabe)


if __name__ == "__main__":
    unittest.main()
