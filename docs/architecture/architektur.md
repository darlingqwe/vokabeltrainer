# Softwarearchitektur

## 1. Architekturstil

**Gewählt: Schichtenarchitektur mit drei Schichten (strikte Schichtung), ausgeliefert als ein Programm.**

| Schicht | Aufgabe | Komponenten |
|---|---|---|
| Präsentation | Ein- und Ausgaben über die Konsole, Menüs, Anzeige von Aufgaben, Ergebnissen und Lernfortschritt | Konsolen-UI |
| Geschäftslogik | Regeln des Vokabeltrainers: Profile, Zusammenstellen der Lerneinheit, Aufgabentypen, Antwortprüfung, Lernstand, Lernfortschritt | Profilverwaltung, Lerneinheit, Lernfortschritt |
| Datenzugriff | Lesen und Schreiben der lokalen Dateien | Profilspeicher, Wortschatz |

Jede Schicht spricht nur mit der direkt darunterliegenden Schicht über definierte Schnittstellen. Die Begründung steht in ADR-01.

### Betrachtete Alternativen

| Alternative | Bewertung (Folie 46, Tabelle 18) | Entscheidung |
|---|---|---|
| Monolith ohne innere Struktur | Einfach zu betreiben, aber enge Kopplung: Konsolenausgaben und Lernregeln wären vermischt. Widerspricht NFR-09 und erschwert Unit-Tests (NFR-08). | verworfen |
| Client-Server / Microservices | Gezielte Skalierung und Teamautonomie werden nicht benötigt (ein Nutzer, ein Entwickler). Netzwerkkommunikation widerspricht NFR-05 und RB-04. | verworfen |
| Ereignisgesteuert | Für asynchrone, unvorhersehbare Ereignisse gedacht. Der Ablauf des Vokabeltrainers ist streng sequenziell (Aufgabe -> Antwort -> Prüfung). Schwer nachvollziehbar. | verworfen |
| **Schichten** | Klare Trennung von Konsole, Lernregeln und Dateien, passt zu "klare fachliche Trennung von UI, Logik und Daten". Nachteil (Overhead durch Schichtwechsel) ist bei einem lokalen Programm vernachlässigbar (NFR-01). | **gewählt** |

## 2. Komponentendiagramm

![Komponentendiagramm](komponentendiagramm.png)

### Komponenten und Schnittstellen

| Komponente | Schicht | Stellt bereit | Benötigt | Anforderungen |
|---|---|---|---|---|
| Konsolen-UI | Präsentation | – | IProfile, ILernen, IFortschritt | REQ-04, REQ-09, REQ-11, REQ-13, REQ-18, REQ-19, REQ-24, NFR-03, NFR-07 |
| Profilverwaltung | Geschäftslogik | IProfile | IProfilSpeicher | REQ-01 – REQ-06 |
| Lerneinheit | Geschäftslogik | ILernen | ILernstandSpeicher, IWortschatz | REQ-10, REQ-12, REQ-14 – REQ-17, REQ-20 – REQ-23, REQ-25 – REQ-29, REQ-33 |
| Lernfortschritt | Geschäftslogik | IFortschritt | ILernstandSpeicher, IWortschatz | REQ-30 – REQ-32 |
| Profilspeicher | Datenzugriff | IProfilSpeicher, ILernstandSpeicher | lokale JSON-Dateien | REQ-07, REQ-08, NFR-04, NFR-05 |
| Wortschatz | Datenzugriff | IWortschatz | mitgelieferte JSON-Dateien | REQ-09, REQ-11, REQ-23, A-02 |

| Schnittstelle | Wichtigste Operationen |
|---|---|
| IProfile | Profile auflisten, Profil anlegen, Profil auswählen |
| ILernen | Lernrichtungen und Themen liefern, Lerneinheit starten, nächste Aufgabe liefern, Antwort prüfen, Ergebnis liefern |
| IFortschritt | Lernfortschritt eines Themas liefern (gelernte Wörter, Anteil richtiger Antworten) |
| IProfilSpeicher | Profile laden, Profil speichern |
| ILernstandSpeicher | Lernstand eines Profils je Lernrichtung laden und speichern |
| IWortschatz | Lernrichtungen, Themen und Wörter eines Themas liefern |

### Verteilungsdiagramm

Ein Verteilungsdiagramm ist nicht nötig: Das Programm läuft vollständig auf einem Rechner (Windows 11 oder macOS) ohne Netzwerkverbindung (NFR-05, NFR-06). Es gibt nur einen Knoten (Rechner des Nutzers mit Python ≥ 3.12) und keine Kommunikationspfade.

## 3. Architekturentscheidungen

| ADR | Titel | Status |
|---|---|---|
| [ADR-01](adr/ADR-01-schichtenarchitektur.md) | Schichtenarchitektur mit drei Schichten | akzeptiert |
| [ADR-02](adr/ADR-02-json-dateien.md) | Speicherung in lokalen JSON-Dateien mit atomarem Schreiben | akzeptiert |
| [ADR-03](adr/ADR-03-wortschatz-als-dateien.md) | Wortschatz als mitgelieferte Dateien je Lernrichtung und Thema | akzeptiert |
| [ADR-04](adr/ADR-04-schnittstellen-als-abstrakte-klassen.md) | Schnittstellen zwischen den Schichten als abstrakte Klassen | akzeptiert |

## 4. Welche Architekturentscheidung unterstützt welche nicht-funktionale Anforderung?

| NFR | Qualitätsmerkmal | Unterstützt durch | Wie |
|---|---|---|---|
| NFR-01 | Performance | ADR-03 | Wortschatz eines Themas wird einmal geladen und im Speicher gehalten. Keine Netzwerk- oder Datenbankzugriffe pro Aufgabe. |
| NFR-02 | Usability | ADR-01 | Alle Menüs und Texte liegen in einer Komponente (Konsolen-UI) und sind dadurch einheitlich. |
| NFR-03 | Usability | ADR-01 | Eingaben werden in der Präsentationsschicht geprüft, bevor sie die Geschäftslogik erreichen. |
| NFR-04 | Zuverlässigkeit | ADR-02 | Atomares Schreiben: erst in eine temporäre Datei, dann ersetzen. Ein Abbruch hinterlässt keine beschädigte Datei. |
| NFR-05 | Sicherheit | ADR-02, ADR-03 | Alle Daten liegen in lokalen Dateien. Keine Komponente nutzt das Netzwerk. |
| NFR-06 | Portabilität | ADR-02, ADR-03 | JSON-Verarbeitung mit der Standardbibliothek (json, pathlib), keine zusätzlichen Pakete. |
| NFR-07 | Portabilität | ADR-01, ADR-02 | Zeichenkodierung UTF-8 wird zentral in der Konsolen-UI und beim Dateizugriff festgelegt. |
| NFR-08 | Wartbarkeit | ADR-01, ADR-04 | Geschäftslogik ist ohne Konsole testbar, über die Schnittstellen werden in Unit-Tests Testdaten statt echter Dateien verwendet. |
| NFR-09 | Wartbarkeit | ADR-01 | print und input existieren nur in der Präsentationsschicht. Eine grafische Oberfläche kann die Konsolen-UI ersetzen, ohne die Logik zu ändern. |
