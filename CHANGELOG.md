# Changelog

Alle wesentlichen Änderungen am Projekt werden in dieser Datei dokumentiert. Jede Version entspricht einem Meilenstein.

## [v0.9] - 2026-12-13 - Implementierung

### Hinzugefügt
- Projektgerüst mit Paketen nach den drei Schichten und `pyproject.toml` (#13)
- Coding-Standard nach PEP 8 und PEP 257, geprüft mit Ruff (`docs/coding-standard.md`) (#13)
- README mit Installation, Start und Bedienung (#13)
- Fachklassen, Schnittstellen, JSON-Speicher und Wortschatz Englisch-Deutsch und Russisch-Deutsch mit je 5 Themen (#14)
- Profilverwaltung, Lerneinheit mit zwei Aufgabentypen und Wiederholung, Lernfortschritt (#15)
- Konsolen-UI und Programmstart (#16)
- 41 Unit-Tests für Kernlogik und Datenzugriff (`tests/`)

### Geändert
- Klassendiagramme und `entwurf.md` an die Implementierung angepasst (#16)


## [v0.3] – 2026-12-10 – Detailentwurf

### Hinzugefügt
- Klassendiagramm in zwei Teilen: Schichten und Schnittstellen, Fachklassen (`docs/design/entwurf.md`)
- Sequenzdiagramme zu UC-04 "Lerneinheit durchführen" und UC-01 "Profil anlegen"
- Datenmodell als ER-Diagramm mit JSON-Beispielen
- Entwurfsprinzipien (SoC, Information Hiding, lose Kopplung, hohe Kohäsion, SOLID) und Entwurfsmuster (Facade, Strategy)


## [v0.2] – 2026-12-08 – Architektur

### Hinzugefügt
- Architekturstil (Schichtenarchitektur) mit Begründung und betrachteten Alternativen (`docs/architecture/architektur.md`)
- Komponentendiagramm mit Schnittstellen
- Architecture Decision Records ADR-01 bis ADR-04 (`docs/architecture/adr/`)
- Zuordnung der Architekturentscheidungen zu den nicht-funktionalen Anforderungen


## [v0.1] - 2026-12-04 - Anforderungen

### Hinzugefügt
- Produktvision, Ziele und Zielbaum (`docs/requirements/vision.md`)
- Stakeholder, Nutzerrolle, Kontextfacetten und Erhebung (`stakeholder.md`)
- Epics EP-01–EP-06 und User Stories US-01–US-14 mit Akzeptanzkriterien (`user-stories.md`)
- Use-Case-Diagramm, Use-Case-Vorlagen UC-01–UC-06 und Aktivitätsdiagramm zu UC-04 (`use-cases.md`)
- Detaillierte funktionale Anforderungen REQ-01–REQ-33 nach Satzschablone (`funktionale-anforderungen.md`)
- Nicht-funktionale Anforderungen NFR-01–NFR-09, Randbedingungen und Annahmen (`nfr.md`)
- Priorisierung mit 100-Dollar-Methode und MoSCoW, Konfliktlösung (`priorisierung.md`)
- Projektstruktur gemäß Aufgabenstellung