# Vokabeltrainer

Konsolenprogramm zum Lernen von Wörtern, Phrasen und Slang in den Sprachpaaren Englisch–Deutsch und Russisch–Deutsch. Falsch beantwortete Wörter werden wiederholt, gelernte seltener abgefragt; der Lernfortschritt ist je Thema sichtbar.

Projekt im Modul Software Engineering, WS 2026/27, HS Flensburg.

## Voraussetzungen

- Python 3.12 oder neuer (Windows 11 oder macOS)
- keine zusätzlichen Pakete zur Laufzeit

## Installation und Start

1. Repository klonen: `git clone https://github.com/darlingqwe/vokabeltrainer.git`
2. In den Quellordner wechseln: `cd vokabeltrainer/src`
3. Programm starten: `python -m vokabeltrainer` (macOS ggf. `python3 -m vokabeltrainer`)

## Bedienung

Alle Menüs werden über die angezeigten Nummern bedient.

1. **Profil wählen oder anlegen.** Beim ersten Start wird direkt ein Profil angelegt.
2. **Hauptmenü:** `Lernen`, `Lernfortschritt`, `Profil wechseln`, `Beenden`.
3. **Lernen:** Lernrichtung und Thema wählen, dann 10 Aufgaben bearbeiten:
   - *Übersetzung eintippen* bzw. *In die Gegenrichtung übersetzen*: Antwort eintippen; deutsche Nomen immer mit Artikel (z. B. `das Haus`).
   - *Aus vier Vorschlägen wählen*: Nummer 1–4 eingeben.
   - Slang-Ausdrücke sind mit `[Slang]` gekennzeichnet.
   - Falsch beantwortete Wörter werden am Ende der Lerneinheit wiederholt; danach erscheint das Ergebnis "X von 10 richtig".
4. **Lernfortschritt:** Lernrichtung und Thema wählen; angezeigt werden die gelernten Wörter und der Anteil richtiger Antworten.
5. **Beenden:** über den Menüpunkt `Beenden` oder jederzeit mit `Strg+C`. Die Antworten einer abgebrochenen Lerneinheit werden nicht gespeichert, der vorher gespeicherte Lernstand bleibt erhalten.

## Datenablage

Profile und Lernstand werden nur lokal gespeichert, eine JSON-Datei je Profil:

- Windows: `C:\Users\<Name>\.vokabeltrainer\profile\`
- macOS: `/Users/<Name>/.vokabeltrainer/profile/`

Der Wortschatz liegt in `src/vokabeltrainer/wortschatz/<sprachpaar>/<thema>.json`.

## Tests und Linter (Entwicklung)

```bash
python -m unittest discover -s tests -t .
pip install ruff coverage
ruff check .
coverage run --branch --source=src/vokabeltrainer -m unittest discover -s tests -t .
coverage report -m
```

Alle Befehle im Hauptordner des Repositorys ausführen. Der Coding-Standard ist in [docs/coding-standard.md](docs/coding-standard.md) beschrieben.

## Projektstruktur

```
src/vokabeltrainer/
  praesentation/   Konsolen-UI
  logik/           Profilverwaltung, Lerneinheit, Lernfortschritt, Fachklassen, Schnittstellen
  daten/           JSON-Speicher für Profile und Wortschatz
  wortschatz/      mitgelieferte Wortlisten
tests/             Unit-, Integrations- und Systemtests (unittest)
docs/              Anforderungen, Architektur, Entwurf, Tests
```

## Dokumentation

- [Anforderungen](docs/requirements/)
- [Architektur](docs/architecture/architektur.md)
- [Detailentwurf](docs/design/entwurf.md)
- [Tests](docs/testing/) (Testkonzept, Akzeptanztests, Testbericht)
- [Traceability-Matrix](docs/traceability.md)
- [Change Request und Impact-Analyse](docs/change-request.md)
- [Reflexion](docs/reflexion.md)
- [KI-Nutzung](docs/ki-nutzung.md)
- [Changelog](CHANGELOG.md)
