# Detailentwurf

Der Detailentwurf verfeinert die Komponenten der Architektur (`docs/architecture/architektur.md`) zu Klassen. Die Diagramme sind als Mermaid-Quelltext (`*.mmd`) und als Bild (`*.png`) abgelegt.

## 1. Klassendiagramm

Das Klassendiagramm ist zur besseren Lesbarkeit in zwei Teile aufgeteilt.

### 1.1 Schichten und Schnittstellen

Klassen der drei Schichten mit ihren Abhängigkeiten über die Schnittstellen.

![Klassendiagramm Schichten](klassendiagramm-schichten.png)

### 1.2 Fachklassen

Aufgaben, Lernstand und fachliche Datenklassen, die von Lerneinheit und Lernfortschritt verwendet werden.

![Klassendiagramm Fachklassen](klassendiagramm-fachklassen.png)

### 1.3 Pakete und Zuordnung zur Architektur

| Paket | Schicht (ADR-01) | Klassen |
|---|---|---|
| `praesentation` | Präsentation | KonsolenUI |
| `logik` | Geschäftslogik | Profilverwaltung, Lerneinheit, Lernfortschritt, Fortschritt, Aufgabe, Eintippaufgabe, Auswahlaufgabe, Aufgabentyp, Lernrichtung, Lernstand, WortStatus, Profil, Wort, IProfilSpeicher, ILernstandSpeicher, IWortschatz |
| `daten` | Datenzugriff | JsonProfilSpeicher, JsonWortschatz |

Die Schnittstellen IProfilSpeicher, ILernstandSpeicher und IWortschatz liegen im Paket `logik`, weil die Geschäftslogik sie vorgibt und die Datenzugriffsschicht sie umsetzt (Dependency Inversion, ADR-04). Die Schnittstellen IProfile, ILernen und IFortschritt aus dem Komponentendiagramm sind die öffentlichen Methoden der Klassen Profilverwaltung, Lerneinheit und Lernfortschritt.

### 1.4 Klassen

| Klasse | Komponente | Verantwortung | Anforderungen |
|---|---|---|---|
| KonsolenUI | Konsolen-UI | Menüs, Eingaben, Ausgaben; einzige Klasse mit print und input | REQ-04, REQ-05, REQ-09, REQ-11, REQ-13, REQ-18, REQ-19, REQ-24, NFR-03, NFR-07, NFR-09 |
| Profilverwaltung, ProfilError | Profilverwaltung | Profile auflisten und anlegen, Namen prüfen; ProfilError meldet ungültige Namen | REQ-01 – REQ-03, REQ-06 |
| Lerneinheit | Lerneinheit | Wörter auswählen, Aufgaben erzeugen, Antworten auswerten, Fehler wiederholen, Ergebnis liefern | REQ-10, REQ-12, REQ-14, REQ-15, REQ-20, REQ-22, REQ-25, REQ-26, REQ-29, REQ-33 |
| Aufgabe (abstrakt) | Lerneinheit | gemeinsame Daten einer Aufgabe (Frage, Lösung, Wort, Typ) | REQ-14, REQ-15 |
| Eintippaufgabe | Lerneinheit | Prüfung einer eingetippten Antwort (normalisiert, mit Artikel); auch für Gegenrichtungsaufgaben | REQ-16, REQ-17, REQ-22 |
| Auswahlaufgabe | Lerneinheit | vier Vorschläge, Prüfung der gewählten Nummer | REQ-20, REQ-21 |
| Lernfortschritt, Fortschritt | Lernfortschritt | gelernte Wörter und Anteil richtiger Antworten je Thema | REQ-30 – REQ-32 |
| Lernstand, WortStatus | Lerneinheit, Lernfortschritt | Lernstand je Profil und Lernrichtung; "gelernt" nach 3 richtigen Antworten in Folge | REQ-07, REQ-27, REQ-28 |
| Profil, Wort, Lernrichtung, Aufgabentyp | – | fachliche Datenklassen und Aufzählungen | REQ-09, REQ-23 |
| JsonProfilSpeicher | Profilspeicher | Profile und Lernstand als JSON speichern, atomares Schreiben | REQ-08, NFR-04, NFR-05 (ADR-02) |
| JsonWortschatz | Wortschatz | Themen und Wörter aus den mitgelieferten JSON-Dateien laden | REQ-11, REQ-23 (ADR-03) |

## 2. Sequenzdiagramme

### UC-04 Lerneinheit durchführen

![Sequenzdiagramm UC-04](sequenz-uc04.png)

Die Konsolen-UI kennt nur die Lerneinheit. Die Lerneinheit lädt Wörter und Lernstand über die Schnittstellen, lässt jede Antwort von der Aufgabe prüfen und verbucht das Ergebnis im Lernstand. Gespeichert wird am Ende der Lerneinheit (NFR-04). Das Aktivitätsdiagramm zu UC-04 (`docs/requirements/use-cases.md`) zeigt denselben Ablauf aus fachlicher Sicht.

### UC-01 Profil anlegen

![Sequenzdiagramm UC-01](sequenz-uc01.png)

Die Profilverwaltung prüft den Namen (leer, bereits vorhanden ohne Berücksichtigung der Groß-/Kleinschreibung). Bei einem Fehler zeigt die Konsolen-UI die Meldung und fragt erneut (REQ-02, REQ-03, NFR-03).

## 3. Datenmodell

![Datenmodell](datenmodell.png)

### Ablage als JSON-Dateien (ADR-02, ADR-03)

```
~/.vokabeltrainer/profile/     ← Datenordner im Benutzerverzeichnis
  profil-1.json                ← ein Profil mit seinem Lernstand je Lernrichtung
src/vokabeltrainer/wortschatz/ ← wird mit dem Programm ausgeliefert
  englisch-deutsch/
    alltag.json                ← ein Thema eines Sprachpaares
  russisch-deutsch/
    alltag.json
```

**Wortschatzdatei** (`wortschatz/englisch-deutsch/alltag.json`, Ausschnitt):
```json
{
  "thema": "Alltag",
  "woerter": [
    { "id": "alltag-01", "fremd": "house", "deutsch": "das Haus", "slang": false },
    { "id": "alltag-13", "fremd": "chill", "deutsch": "chillen", "slang": true }
  ]
}
```

**Profildatei** (`~/.vokabeltrainer/profile/profil-1.json`):
```json
{
  "name": "Max",
  "lernstand": {
    "EN_DE": {
      "alltag-01": { "richtig_in_folge": 2, "zuletzt_falsch": false, "antworten": 5, "richtige": 4 }
    },
    "DE_EN": {}
  }
}
```

Die Lernrichtung bestimmt nur, welche Seite eines Wortes als Frage gezeigt wird: Bei EN_DE und RU_DE ist `fremd` die Frage und `deutsch` die Lösung, bei DE_EN und DE_RU umgekehrt. Die Gegenrichtungsaufgabe tauscht beide Seiten.

## 4. Entwurfsprinzipien

| Prinzip (Folien 5–8) | Umsetzung im Entwurf |
|---|---|
| Separation of Concerns | Drei Pakete für Präsentation, Logik und Daten; nur KonsolenUI enthält print und input (NFR-09). |
| Information Hiding | Interne Daten sind privat (z. B. `-aufgaben`, `-status`); die UI greift nur über öffentliche Methoden zu. Die Art der Speicherung ist hinter Schnittstellen verborgen. |
| Lose Kopplung | Logikklassen hängen von den Schnittstellen IProfilSpeicher, ILernstandSpeicher und IWortschatz ab, nicht von den JSON-Klassen. |
| Hohe Kohäsion | Jede Klasse hat einen Zweck: Profilverwaltung nur Profile, Lernfortschritt nur Auswertung, JsonWortschatz nur Laden des Wortschatzes. |
| SRP (SOLID) | Prüfen einer Antwort liegt in der Aufgabe, Verbuchen im Lernstand, Speichern im Speicher – jede Klasse hat einen Grund, sich zu ändern. |
| OCP (SOLID) | Ein neuer Aufgabentyp wird als weitere Unterklasse von Aufgabe mit eigener Methode `pruefen()` ergänzt. Die vorhandenen Aufgabenklassen und die Auswertung der Antworten in der Lerneinheit bleiben unverändert; nur beim Erzeugen der Aufgaben kommt ein Fall dazu. |
| ISP (SOLID) | Drei kleine Speicherschnittstellen statt einer großen; Profilverwaltung kennt nur IProfilSpeicher. |
| DIP (SOLID) | Logik und Datenzugriff hängen beide von Abstraktionen ab; die konkreten Speicher werden beim Programmstart übergeben (ADR-04). |

## 5. Entwurfsmuster

| Muster (Folien 47–49) | Einsatz | Begründung |
|---|---|---|
| Facade | Lerneinheit, Profilverwaltung und Lernfortschritt bieten der KonsolenUI eine einfache Schnittstelle zum Logik-Subsystem. | Die UI muss Aufgaben, Lernstand und Speicher nicht kennen. |
| Strategy | Die Prüfung einer Antwort ist je Aufgabentyp austauschbar (`pruefen()` in Eintippaufgabe und Auswahlaufgabe). | Die Lerneinheit ruft nur `pruefen()` auf, unabhängig vom Typ. |
