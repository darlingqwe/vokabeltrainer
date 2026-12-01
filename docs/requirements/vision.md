# Produktvision und Ziele

## 1. Produktvision

**Problem:** Das Lernen einer Fremdsprache ist schwierig: Die Sprache selbst ist komplex, Umgangssprache (Slang) steht in keinem Lehrbuch und Vokabeln werden oft nur stur auswendig gelernt ("Pauken").

**Zielgruppe:** Menschen, die mehrere Sprachen beherrschen möchten, z. B. Studierende,
die zusätzliche Sprachen lernen, Reisende und Menschen, die ihren Horizont erweitern wollen.

**Nutzen:** Der Vokabeltrainer bietet eine einfache Struktur, um einzelne Wörter, Phrasen, Standardsprache und Slang nach Themen zu lernen. Falsch beantwortete Wörter und Phrasen müssen wiederholt werden. Gut beherrschte erscheinen seltener.
Der Nutzer sieht seinen Lernfortschritt. So lernt man gezielter statt durch reines Pauken.

**Umfang:**
Der Vokabeltrainer ist ein Konsolenprogramm. Er:
- enthält vorbereitete Wörter und Phrasen (inkl. Slang), geordnet nach Themen.
- lässt den Nutzer ein Thema auswählen.
- bietet drei Aufgabentypen: Übersetzung eintippen, aus vier Vorschlägen auswählen, in die Gegenrichtung übersetzen.
- wiederholt falsch beantwortete Wörter und zeigt gut beherrschte seltener.
- zeigt den Lernfortschritt je Thema an.
- verwaltet mehrere lokale Nutzerprofile auf einem Rechner (ohne Passwort),  jeweils mit eigenem Lernfortschritt.
- unterstützt zwei Sprachpaare in beide Richtungen, der Nutzer wählt die Lernrichtung: Englisch -> Deutsch, Russisch -> Deutsch, Deutsch -> Englisch, Deutsch -> Russisch.

Nicht Teil dieses Projekts:
- grafische Oberfläche und mobile App (mögliche spätere Erweiterungen).
- Benutzerkonten mit Passwort oder Online-Speicherung.
- Sprachausgabe.
- Eingabe eigener Wörter durch den Nutzer.


## 2. Ziele

**Oberziel (Z0):** Bequemes Lernen einer Fremdsprache, sowohl für korrekte Rechtschreibung als auch für Wörter und Phrasen, die in der gesprochenen Alltagssprache tatsächlich verwendet werden (einschließlich Slang).

**Teilziele:**
- **Z1:** Stures Pauken wird durch abwechslungsreiche Aufgaben ersetzt: Das Programm wechselt zwischen drei Aufgabentypen.
  - Z1.1: Übersetzung eintippen
  - Z1.2: Aus vier Vorschlägen auswählen
  - Z1.3: In die Gegenrichtung übersetzen
- **Z2:** Besondere Aufmerksamkeit gilt dem Slang der gelernten Sprache.
- **Z3:** Der Nutzer sieht seinen Lernfortschritt und kann daran ablesen, wie viel er noch lernen muss und wie er vorankommt.
  - Z3.1: Anzahl gelernter Wörter anzeigen
  - Z3.2: Anteil richtiger Antworten in Prozent anzeigen
- **Z4:** Der Nutzer lernt aus seinen Fehlern: Falsch beantwortete Wörter und Phrasen werden wiederholt, bis er sie sich durch die Korrektur seiner Fehler einprägt.
  - Z4.1: Sofortige Wiederholung in derselben Lerneinheit
  - Z4.2: Wiederholung in einer späteren Lerneinheit


## 3. Zielbaum

![Zielbaum](zielbaum.png)

- **UND:** Z1–Z4 sind alle nötig; ebenso alle drei Aufgabentypen (Z1.1–Z1.3) und beide Kennzahlen (Z3.1, Z3.2).
- **ODER:** Sofortige oder spätere Wiederholung (Z4.1, Z4.2) trägt jeweils allein zum Lernen aus Fehlern bei.
- **Konflikt:** Die sofortige Wiederholung (Z4.1) zeigt dieselben Inhalte erneut und steht damit im Konflikt zu abwechslungsreichen Aufgaben (Z1).