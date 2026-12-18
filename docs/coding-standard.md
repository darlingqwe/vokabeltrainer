# Coding-Standard

## Regeln

| Bereich | Regel | Prüfung |
|---|---|---|
| Stil | PEP 8 (Einrückung, Leerzeichen, Namen); maximale Zeilenlänge 99 Zeichen | Ruff (Regeln E, W) |
| Namen | Module, Funktionen, Variablen `klein_mit_unterstrich`; Klassen `GrossGeschrieben`; Konstanten `GROSS`; Ausnahmen enden auf `Error` | Ruff (Regel N) |
| Sprache | Fachbegriffe und Bezeichner auf Deutsch, passend zu den Anforderungen (z. B. `Lerneinheit`, `Lernstand`); Umlaute in Bezeichnern werden umschrieben (`pruefen`) | Code-Review |
| Docstrings | Jedes Modul, jede Klasse und jede öffentliche Methode hat einen Docstring nach PEP 257; Bezug auf Anforderungen in Klammern (z. B. `(REQ-16)`) | Ruff (Regel D, Konvention pep257) |
| Importe | sortiert: Standardbibliothek, dann eigene Module | Ruff (Regel I) |
| Typen | Typangaben bei allen Parametern und Rückgabewerten öffentlicher Methoden | Code-Review |
| Schichten | `print` und `input` nur im Paket `praesentation` (NFR-09); `logik` importiert nichts aus `daten` oder `praesentation` | Code-Review, automatisiert in `tests/test_codepruefung.py` |
| Fehler | keine leeren `except`-Blöcke; erwartete Fehler als eigene Ausnahme (z. B. `ProfilError`) | Code-Review |
| Tests | Unit-, Integrations- und Systemtests mit `unittest` im Ordner `tests/`; Docstring nennt die geprüfte Anforderung | Ausführen der Tests, coverage |

## Werkzeuge

Die Ruff-Konfiguration steht in `pyproject.toml`. Prüfen und formatieren:

```bash
ruff check .
ruff format .
```

Ziel (NFR-08): `ruff check .` meldet 0 Verstöße.
