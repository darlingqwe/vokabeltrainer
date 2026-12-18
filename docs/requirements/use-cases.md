# Use Cases

> Use-Case-Diagramm und Use-Case-Vorlagen nach Folien 38–41 und Kursbuch Kapitel 2 (Tabelle 2.2).

## 1. Use-Case-Diagramm

![Use-Case-Diagramm](use-case-diagramm.png)

| Beziehung | Use Cases | Bedeutung |
|---|---|---|
| Assoziation | Lernender – UC-01, UC-02, UC-04, UC-06 | Der Lernende startet diese Use Cases selbst. |
| «include» | UC-04 → UC-03 | Jede Lerneinheit setzt voraus, dass Lernrichtung und Thema gewählt sind. |
| «include» | UC-06 → UC-03 | Der Lernfortschritt wird je Thema angezeigt; das Thema muss gewählt sein. |
| «extend» | UC-05 → UC-04 | Nur wenn in der Lerneinheit mindestens ein Wort falsch beantwortet wurde, werden die Fehler am Ende wiederholt. |

## 2. Use-Case-Vorlagen

### UC-01 Profil anlegen

| Feld | Inhalt |
|---|---|
| **Name / ID** | Profil anlegen / UC-01 |
| **Beschreibung** | Der Lernende legt ein neues lokales Profil an. |
| **Akteure** | Lernender |
| **Auslöser** | Der Lernende wählt im Startmenü "Neues Profil". |
| **Vorbedingungen** | Das Programm ist gestartet. |
| **Nachbedingungen** | Das neue Profil ist gespeichert, aktiv und erscheint in der Profilliste. |
| **Szenario** | 1. Der Lernende wählt "Neues Profil". 2. Das System fragt nach einem Namen. 3. Der Lernende gibt einen Namen ein. 4. Das System prüft den Namen. 5. Das System speichert das Profil, meldet, dass es angelegt wurde, und zeigt das Hauptmenü mit dem neuen Profil als aktivem Profil. |
| **Alternativen** | 4a. Der Name ist leer oder existiert bereits: Das System zeigt eine Meldung und kehrt zu Schritt 2 zurück. |
| **Priorität / Häufigkeit** | siehe Priorisierung / niedrig (einmal je Nutzer) |
| **User Stories** | US-01 |

### UC-02 Profil auswählen

| Feld | Inhalt |
|---|---|
| **Name / ID** | Profil auswählen / UC-02 |
| **Beschreibung** | Der Lernende wählt sein Profil, um mit seinem Lernfortschritt weiterzulernen. |
| **Akteure** | Lernender |
| **Auslöser** | Der Lernende startet das Programm. |
| **Vorbedingungen** | Mindestens ein Profil existiert. |
| **Nachbedingungen** | Das gewählte Profil ist aktiv; sein gespeicherter Lernfortschritt wird verwendet. |
| **Szenario** | 1. Das System zeigt die nummerierte Profilliste. 2. Der Lernende gibt die Nummer seines Profils ein. 3. Das System lädt den Lernfortschritt des Profils und zeigt das Hauptmenü. |
| **Alternativen** | 1a. Es existiert noch kein Profil: Das System startet UC-01 "Profil anlegen". 2a. Die Eingabe ist keine gültige Nummer: Das System zeigt eine Meldung und kehrt zu Schritt 1 zurück. |
| **Priorität / Häufigkeit** | siehe Priorisierung / hoch (bei jedem Start) |
| **User Stories** | US-02 |

### UC-03 Lernrichtung und Thema wählen

| Feld | Inhalt |
|---|---|
| **Name / ID** | Lernrichtung und Thema wählen / UC-03 |
| **Beschreibung** | Der Lernende legt fest, in welcher Lernrichtung und zu welchem Thema er lernt. Wird von UC-04 und UC-06 eingebunden. |
| **Akteure** | Lernender |
| **Auslöser** | Aufruf durch UC-04 oder UC-06. |
| **Vorbedingungen** | Ein Profil ist aktiv. |
| **Nachbedingungen** | Lernrichtung und Thema sind gewählt. |
| **Szenario** | 1. Das System zeigt die vier Lernrichtungen. 2. Der Lernende wählt eine Lernrichtung. 3. Das System zeigt die Themen dieser Lernrichtung. 4. Der Lernende wählt ein Thema. 5. Das System übergibt Lernrichtung und Thema an den aufrufenden Use Case. |
| **Alternativen** | 2a / 4a. Die Eingabe ist keine gültige Nummer: Das System zeigt eine Meldung und wiederholt den vorherigen Schritt. |
| **Priorität / Häufigkeit** | siehe Priorisierung / hoch |
| **User Stories** | US-03, US-04 |

### UC-04 Lerneinheit durchführen

| Feld | Inhalt |
|---|---|
| **Name / ID** | Lerneinheit durchführen / UC-04 |
| **Beschreibung** | Der Lernende bearbeitet eine Lerneinheit mit 10 Aufgaben in wechselnden Aufgabentypen. |
| **Akteure** | Lernender |
| **Auslöser** | Der Lernende wählt im Hauptmenü "Lernen". |
| **Vorbedingungen** | Ein Profil ist aktiv. |
| **Nachbedingungen** | Der Lernstand jedes abgefragten Wortes (richtig/falsch, gelernt) ist im Profil gespeichert. |
| **Includes** | UC-03 Lernrichtung und Thema wählen |
| **Extensions** | Erweiterungspunkt "Ende der Lerneinheit": UC-05 Fehler sofort wiederholen |
| **Szenario** | 1. Der Lernende wählt "Lernen". 2. Lernrichtung und Thema wählen (UC-03). 3. Das System stellt 10 Wörter zusammen: zuerst die zuletzt falsch beantworteten, dann nicht gelernte; gelernte nur, wenn nicht genug andere vorhanden sind. 4. Das System zeigt die nächste Aufgabe in einem der drei Aufgabentypen; Slang-Ausdrücke sind mit "[Slang]" gekennzeichnet. 5. Der Lernende gibt seine Antwort ein. 6. Das System prüft die Antwort, meldet "richtig" und aktualisiert den Lernstand. 7. Die Schritte 4–6 wiederholen sich, bis 10 Aufgaben bearbeitet sind. 8. **Erweiterungspunkt "Ende der Lerneinheit".** 9. Das System zeigt das Ergebnis der Lerneinheit ("X von 10 richtig"), speichert den Lernstand und kehrt zum Hauptmenü zurück. |
| **Alternativen** | 6a. Die Antwort ist falsch: Das System meldet "falsch", zeigt die richtige Lösung, merkt das Wort für die Wiederholung vor und fährt mit Schritt 7 fort. |
| **Priorität / Häufigkeit** | siehe Priorisierung / hoch |
| **User Stories** | US-05, US-06, US-07, US-08, US-09, US-11, US-12, US-14 |

### UC-05 Fehler sofort wiederholen

| Feld | Inhalt |
|---|---|
| **Name / ID** | Fehler sofort wiederholen / UC-05 |
| **Beschreibung** | Am Ende einer Lerneinheit werden die darin falsch beantworteten Wörter noch einmal abgefragt. Erweitert UC-04. |
| **Akteure** | Lernender |
| **Auslöser** | Erweiterungspunkt "Ende der Lerneinheit" in UC-04 ist erreicht. |
| **Vorbedingungen** | In der laufenden Lerneinheit wurde mindestens ein Wort falsch beantwortet. |
| **Nachbedingungen** | Jedes falsch beantwortete Wort wurde einmal wiederholt; der Lernstand ist aktualisiert. |
| **Szenario** | 1. Das System zeigt das nächste falsch beantwortete Wort als Aufgabe. 2. Der Lernende gibt seine Antwort ein. 3. Das System prüft die Antwort, zeigt das Ergebnis und aktualisiert den Lernstand. 4. Die Schritte 1–3 wiederholen sich für alle falsch beantworteten Wörter. 5. Rückkehr zu UC-04, Schritt 9. |
| **Alternativen** | 3a. Die Antwort ist wieder falsch: Das System zeigt die richtige Lösung; das Wort bleibt für die nächste Lerneinheit vorgemerkt (US-11). |
| **Priorität / Häufigkeit** | siehe Priorisierung / mittel |
| **User Stories** | US-10 |

### UC-06 Lernfortschritt anzeigen

| Feld | Inhalt |
|---|---|
| **Name / ID** | Lernfortschritt anzeigen / UC-06 |
| **Beschreibung** | Der Lernende sieht für ein Thema, wie viele Wörter er gelernt hat und wie viel Prozent seiner Antworten richtig waren. |
| **Akteure** | Lernender |
| **Auslöser** | Der Lernende wählt im Hauptmenü "Lernfortschritt". |
| **Vorbedingungen** | Ein Profil ist aktiv. |
| **Nachbedingungen** | Keine Daten wurden verändert. |
| **Includes** | UC-03 Lernrichtung und Thema wählen |
| **Szenario** | 1. Der Lernende wählt "Lernfortschritt". 2. Lernrichtung und Thema wählen (UC-03). 3. Das System zeigt "X von Y Wörtern gelernt" und "Z % richtig". |
| **Alternativen** | 3a. Im Thema wurde noch keine Antwort gegeben: Das System zeigt "0 von Y Wörtern gelernt" und "noch keine Antworten". |
| **Priorität / Häufigkeit** | siehe Priorisierung / mittel |
| **User Stories** | US-13 |


## 3. Aktivitätsdiagramm zu UC-04 "Lerneinheit durchführen"

![Aktivitätsdiagramm UC-04](aktivitaetsdiagramm-uc04.png)

- Swimlanes zeigen die Zuständigkeit: Lernender und System.
- Rauten mit Frage sind Entscheidungen mit Bedingungen in eckigen Klammern. Leere Rauten führen Zweige zusammen.
- Die Schleife [nein] wiederholt die Schritte, bis 10 Aufgaben bearbeitet sind.
- "Fehler wiederholen (UC-05)" wird nur ausgeführt, wenn Fehler vorhanden sind («extend»).