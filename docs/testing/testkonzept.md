# Testkonzept

## 1. Ziel

Mit den Tests wird geprüft, ob der Vokabeltrainer die Anforderungen REQ-01 bis REQ-33 und NFR-01 bis NFR-09 erfüllt. Jeder Test nennt im Docstring die Anforderung bzw. das Akzeptanzkriterium, das er prüft. So ist die Zuordnung in der Traceability-Matrix möglich.

## 2. Teststufen

Die Teststufen richten sich nach den Folien "Qualitätssicherung I" (Folie 55).

| Teststufe | Was wird getestet | Datei | Testdaten |
|---|---|---|---|
| Unit / Komponente | einzelne Klassen und Module der Logik und des Datenzugriffs isoliert | `test_modelle.py`, `test_aufgaben.py`, `test_profilverwaltung.py`, `test_lerneinheit.py`, `test_lernfortschritt.py`, `test_daten.py` | Testimplementierungen der Schnittstellen aus `fakes.py` (ADR-04), temporäre Ordner |
| Integration | Logik zusammen mit den echten JSON-Klassen und dem mitgelieferten Wortschatz | `test_integration.py` | temporärer Datenordner, echter Wortschatz |
| System | das ganze Programm über die Konsole: Eingaben werden simuliert, die Ausgabe wird geprüft | `test_system.py` | temporärer Datenordner, echter Wortschatz |
| Abnahme | Akzeptanzkriterien der User Stories | `akzeptanztests.md` | automatisiert über Unit- und Systemtests und zusätzlich manuell |

Dazu kommen automatisierte Code-Prüfungen in `test_codepruefung.py` (NFR-05, NFR-09, RB-02, ADR-01) und der Linter Ruff (NFR-08).

## 3. Testentwurf

- **Akzeptanzkriterien:** Aus jedem Akzeptanzkriterium (Gegeben/Wenn/Dann) wird mindestens ein Testfall abgeleitet.
- **Äquivalenzklassen und Grenzwerte** (Folien "Qualitätssicherung II") für die Eingaben:

| Eingabe | Gültige Klassen | Ungültige Klassen | Grenzwerte |
|---|---|---|---|
| Menünummer (1 bis n) | 1 ≤ x ≤ n | x < 1, x > n, keine Zahl, leer, Kommazahl | 0, 1, n, n+1 |
| Nummer bei Auswahlaufgabe (1 bis 4) | 1 ≤ x ≤ 4 | x < 1, x > 4, keine Zahl | 0, 1, 4, 5 |
| Profilname | nicht leer und noch nicht vorhanden | leer, nur Leerzeichen, schon vorhanden (auch in anderer Groß-/Kleinschreibung) | – |
| Eingetippte Antwort | Lösung (Groß-/Kleinschreibung und äußere Leerzeichen egal) | andere Wörter, fehlender oder falscher Artikel | – |

- **Zufall:** Die Lerneinheit wählt Wörter und Aufgabentypen zufällig. In den Tests wird ein fester Zufallswert (Saat) übergeben, damit ein Testlauf reproduzierbar ist.

## 4. Werkzeuge

- `unittest` aus der Standardbibliothek
- `coverage` für die Anweisungs- und Zweigüberdeckung
- `ruff` für den Coding-Standard

Alle Tests laufen mit einem Befehl im Projektordner:

```
python -m unittest discover -s tests -t .
```

Überdeckung messen:

```
python -m coverage run --branch --source=src -m unittest discover -s tests -t .
python -m coverage report -m
```

## 5. Manuelle Tests

Nicht alles lässt sich sinnvoll automatisieren:

- Akzeptanztests im echten Terminal (`akzeptanztests.md`, Spalte "Manuell")
- NFR-02: Usability-Test mit 2 Testpersonen und Zeitmessung
- NFR-06: Installation laut README auf Windows und macOS
- NFR-07: Eingabe von Umlauten und kyrillischen Zeichen im echten Terminal

## 6. Endkriterien

- Alle automatisierten Tests laufen durch.
- Anweisungsüberdeckung der Kernlogik mindestens 80 % (NFR-08).
- Ruff meldet 0 Verstöße (NFR-08).
- Jedes Akzeptanzkriterium ist mindestens einmal geprüft.
- Gefundene Fehler sind als GitHub Issues erfasst.
