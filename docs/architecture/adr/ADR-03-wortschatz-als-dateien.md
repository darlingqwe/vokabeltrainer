# ADR-03: Wortschatz als mitgelieferte Dateien je Lernrichtung und Thema

## Kontext
- Der Vokabeltrainer enthält vorbereitete Wörter, Phrasen und Slang. Nutzer geben keine eigenen Wörter ein (`vision.md`, W-04).
- Die Inhalte stammen aus Online-Wörterbüchern (Q-01), das Programm arbeitet aber ohne Internet (NFR-05).
- Jedes Thema braucht je Lernrichtung mindestens 10 Wörter und mindestens einen Slang-Ausdruck (A-02, REQ-23). Deutsche Nomen werden mit Artikel gespeichert (REQ-17).
- Die nächste Aufgabe muss innerhalb von 1 Sekunde erscheinen (NFR-01).
- Betrachtete Alternativen: Wortschatz im Quellcode, Abruf aus einem Online-Wörterbuch zur Laufzeit, mitgelieferte Dateien.

## Entscheidung
Der Wortschatz wird als JSON-Dateien mit dem Programm ausgeliefert, eine Datei je Sprachpaar und Thema. Jeder Eintrag enthält das Wort, die Übersetzung und eine Slang-Kennzeichnung. Beim Start einer Lerneinheit wird das gewählte Thema einmal geladen. Die Gegenrichtung (z. B. Deutsch -> Englisch) nutzt dieselbe Datei.

Begründung: Inhalte sind vom Code getrennt und ohne Programmänderung erweiterbar. Kein Netzwerk nötig, Laden eines kleinen Themas ist schnell.

## Status
Akzeptiert

## Konsequenzen
+ Neue Themen lassen sich durch eine weitere Datei ergänzen, ohne den Code zu ändern.
+ Kein Netzwerkzugriff (NFR-05), schnelle Antworten, da das Thema im Speicher liegt (NFR-01).
+ Die Inhalte können automatisiert geprüft werden (z. B. mindestens 10 Wörter und ein Slang-Ausdruck je Thema).
- Die Wortlisten müssen vom Entwickler manuell zusammengestellt und gepflegt werden.
- Fehler in einer Datei (z. B. fehlender Artikel) werden erst beim Laden oder durch einen Test erkannt.
