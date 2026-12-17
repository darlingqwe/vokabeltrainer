# Änderungsanforderung (Change Request)

## 1. Ausgangslage

Laut Aufgabenstellung sollte am 13.11.2026 eine Änderung an den Anforderungen ausgegeben werden. Für dieses Projekt wurde keine Änderungsanforderung ausgegeben. Auf meine Nachfrage hat der Dozent geantwortet, dass ich mit meinen eigenen Anforderungen weiterarbeiten soll und dass die Umsetzung einer Änderung in der Bewertung keine Rolle spielt. Die Nachverfolgbarkeit (Traceability), die eine Analyse des Impacts ermöglicht, soll aber trotzdem möglich sein.

Deshalb wurde keine Änderung umgesetzt. Die Traceability-Matrix (`docs/traceability.md`) ist so aufgebaut, dass für jede Anforderung die betroffenen Artefakte gefunden werden können. Im Folgenden wird an einem Beispiel gezeigt, wie damit eine Impact-Analyse durchgeführt wird.

## 2. Beispiel: Lerneinheit vorzeitig beenden

Das Beispiel stammt aus dem Usability-Test (`docs/testing/testbericht.md`, Beobachtung B-02): Eine laufende Lerneinheit kann nur mit Strg+C verlassen werden, dabei wird das ganze Programm beendet.

**Mögliche neue Anforderung:**

| ID | Anforderung | User Story | Use Case | Abhängig von |
|---|---|---|---|---|
| REQ-34 | Das System muss dem Lernenden die Möglichkeit bieten, eine laufende Lerneinheit durch Eingabe von "0" abzubrechen und zum Hauptmenü zurückzukehren. | US-08 | UC-04 | REQ-14 |

- Änderungsart: neue Anforderung (Folien "Requirements Engineering", Folie 90)
- Kontextfacette: Nutzung (neue Regel für die Bedienung)
- Offene Frage an den Stakeholder: Werden die Antworten bis zum Abbruch gespeichert oder verworfen?

## 3. Impact-Analyse

Vorgehen: REQ-34 betrifft UC-04 und hängt von REQ-14 ab. In der Traceability-Matrix werden alle Zeilen mit UC-04 und den Komponenten Konsolen-UI und Lerneinheit betrachtet. Danach wird für jedes Artefakt geprüft, ob es geändert werden muss.

| Artefakt | Betroffen | Was muss geändert werden |
|---|---|---|
| `docs/requirements/user-stories.md` | ja | neues Akzeptanzkriterium zu US-08, z. B. "Gegeben eine laufende Lerneinheit, wenn ich 0 eingebe, dann erscheint das Hauptmenü" |
| `docs/requirements/funktionale-anforderungen.md` | ja | REQ-34 ergänzen |
| `docs/requirements/use-cases.md` | ja | UC-04: neuer alternativer Ablauf "Lernender bricht ab" |
| `docs/requirements/aktivitaetsdiagramm-uc04` | ja | Verzweigung "Abbruch?" nach jeder Eingabe |
| `docs/requirements/priorisierung.md` | ja | REQ-34 nach MoSCoW einordnen |
| `docs/requirements/nfr.md` | prüfen | NFR-04 bleibt gültig; je nach Antwort auf die offene Frage wird beim Abbruch gespeichert oder nicht |
| `docs/architecture/architektur.md` | ja | Schnittstelle ILernen bekommt die Operation "Lerneinheit abbrechen" |
| ADR-01 bis ADR-04 | nein | Schichten, Speicherung, Wortschatz und Schnittstellen bleiben gleich |
| `docs/design/klassendiagramm-schichten` | ja | neue Methode `Lerneinheit.abbrechen()` |
| `docs/design/sequenz-uc04` | ja | alternativer Ablauf mit Abbruch |
| `src/vokabeltrainer/praesentation/konsole.py` | ja | `_lernen`: Eingabe "0" erkennen; `_nummer_eingeben`: bei Auswahlaufgaben ist 0 dann keine ungültige Eingabe mehr |
| `src/vokabeltrainer/logik/lerneinheit.py` | ja | Methode `abbrechen()`, je nach Entscheidung mit oder ohne Speichern |
| `src/vokabeltrainer/logik/aufgaben.py` | nein | Prüfung der Antworten ändert sich nicht |
| `src/vokabeltrainer/daten/` | nein | Speicherformat bleibt gleich |
| `src/vokabeltrainer/logik/lernfortschritt.py` | nein | – |
| `tests/test_lerneinheit.py` | ja | Tests für `abbrechen()` |
| `tests/test_system.py` | ja | neuer Systemtest "Abbruch mit 0"; `test_ungueltige_nummer_bei_auswahlaufgabe` prüft 0 als ungültige Eingabe und muss angepasst werden |
| `docs/testing/testkonzept.md` | ja | Äquivalenzklassen der Auswahlaufgabe: 0 wird eine eigene gültige Klasse (Abbruch) |
| `docs/testing/akzeptanztests.md` | ja | Akzeptanztest für das neue Kriterium |
| `docs/traceability.md` | ja | Zeile für REQ-34 |
| `README.md` | ja | Bedienung: "0 bricht die Lerneinheit ab" |
| `CHANGELOG.md` | ja | Eintrag in der neuen Version |

**Ergebnis:** Betroffen sind 2 der 6 Komponenten (Konsolen-UI, Lerneinheit) und keine Architekturentscheidung. Die Datenzugriffsschicht und der Lernfortschritt bleiben unverändert. Die Änderung wäre damit lokal, was die Trennung der Schichten nach ADR-01 bestätigt.

Die Änderung wurde nicht umgesetzt, weil keine Änderungsanforderung ausgegeben wurde. Sie bleibt als mögliche Verbesserung in `docs/testing/testbericht.md` (B-02) und in `docs/reflexion.md` vermerkt.
