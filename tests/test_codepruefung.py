"""Automatisierte Code-Prüfungen für Architektur- und Qualitätsanforderungen.

Die Prüfungen lesen den Quellcode mit ``ast``, ohne ihn auszuführen.
"""

import ast
import sys
import unittest
from pathlib import Path

PAKET = Path(__file__).resolve().parent.parent / "src" / "vokabeltrainer"

NETZWERK_MODULE = {"socket", "urllib", "http", "ftplib", "smtplib", "ssl", "requests"}


def python_dateien(*schichten):
    """Liefert alle Python-Dateien der angegebenen Unterordner des Pakets."""
    for schicht in schichten:
        yield from sorted((PAKET / schicht).rglob("*.py"))


def importierte_module(pfad):
    """Liefert die Namen aller importierten Module einer Datei."""
    baum = ast.parse(pfad.read_text(encoding="utf-8"))
    for knoten in ast.walk(baum):
        if isinstance(knoten, ast.Import):
            yield from (alias.name for alias in knoten.names)
        elif isinstance(knoten, ast.ImportFrom) and knoten.module:
            yield knoten.module


def aufgerufene_funktionen(pfad):
    """Liefert die Namen aller direkt aufgerufenen Funktionen einer Datei."""
    baum = ast.parse(pfad.read_text(encoding="utf-8"))
    for knoten in ast.walk(baum):
        if isinstance(knoten, ast.Call) and isinstance(knoten.func, ast.Name):
            yield knoten.func.id


class TestArchitektur(unittest.TestCase):
    def test_kein_print_und_input_ausserhalb_der_ui(self):
        """NFR-09: Ein- und Ausgaben nur in der Präsentationsschicht."""
        for pfad in python_dateien("logik", "daten"):
            with self.subTest(datei=pfad.name):
                aufrufe = set(aufgerufene_funktionen(pfad))
                self.assertFalse(aufrufe & {"print", "input"})

    def test_schichten_greifen_nur_nach_unten_zu(self):
        """ADR-01: Logik kennt weder UI noch Datenzugriff, Daten kennen die UI nicht."""
        verboten = {
            "logik": ("vokabeltrainer.praesentation", "vokabeltrainer.daten"),
            "daten": ("vokabeltrainer.praesentation",),
        }
        for schicht, praefixe in verboten.items():
            for pfad in python_dateien(schicht):
                with self.subTest(datei=pfad.name):
                    module = list(importierte_module(pfad))
                    self.assertFalse([m for m in module if m.startswith(praefixe)])


class TestRandbedingungen(unittest.TestCase):
    def test_keine_netzwerkzugriffe(self):
        """NFR-05: keine Module für Netzwerkverbindungen."""
        for pfad in python_dateien("."):
            with self.subTest(datei=pfad.name):
                module = {m.split(".")[0] for m in importierte_module(pfad)}
                self.assertFalse(module & NETZWERK_MODULE)

    def test_nur_standardbibliothek(self):
        """RB-02, NFR-06: zur Laufzeit nur die Standardbibliothek."""
        for pfad in python_dateien("."):
            with self.subTest(datei=pfad.name):
                module = {m.split(".")[0] for m in importierte_module(pfad)}
                fremd = module - set(sys.stdlib_module_names) - {"vokabeltrainer"}
                self.assertFalse(fremd)


if __name__ == "__main__":
    unittest.main()
