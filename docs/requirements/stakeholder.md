# Stakeholder, Nutzerrollen und Kontextfacetten

## 1. Stakeholder

| ID | Stakeholder | Interesse |
|---|---|---|
| SH-01 | Lernende: Studierende, Reisende und Menschen, die sich für Sprachen interessieren | Eine Fremdsprache lernen, sich vielseitig weiterbilden, Slang kennenlernen |
| SH-02 | Entwickler (Projektautor) | Projekt fristgerecht fertigstellen und verständlicher, testbarer Code schreiben |
| SH-03 | Lehrender | Vollständige, nachverfolgbare Artefakte gemäß Aufgabenstellung und Kursbuch |

## 2. Weitere Anforderungsquellen

| ID | Quelle | Art | Beitrag |
|---|---|---|---|
| Q-01 | Online-Wörterbücher (z. B. multitran.com) | bestehende Dokumentation | Wörter, Phrasen und Slang inkl. Übersetzungen für die vorbereiteten Themen |
| Q-02 | Sprachlern-Apps (z. B. Duolingo) | Konkurrenzsystem | Bewährte Aufgabentypen und Darstellung des Lernfortschritts |

## 3. Nutzerrollen

Es gibt nur eine Nutzerrolle: **Lernender**. Alle Nutzer sind gleichberechtigt. Jeder hat ein eigenes lokales Profil (ohne Passwort) mit eigenem Lernfortschritt.

## 4. Kontextfacetten

| Facette | Inhalt im Vokabeltrainer | Anforderungsquellen |
|---|---|---|
| **Objekt** (Objekte, die das System repräsentiert) | Wörter, Phrasen und Slang mit Übersetzung, Themen, Sprachpaare Englisch-Deutsch und Russisch-Deutsch in beide Richtungen, Nutzerprofile, Lernfortschritt | Q-01, SH-02 |
| **Nutzung** (Interaktionen und Abläufe der Nutzer) | Profil wählen, Lernrichtung und Thema wählen, Aufgaben bearbeiten (Übersetzung eintippen, aus vier Vorschlägen wählen, in die Gegenrichtung übersetzen), Lernfortschritt ansehen. Eingabe per Tastatur in der Konsole | SH-01, Q-02 |
| **IT-System** (Hard- und Software im Umfeld) | Konsolenprogramm in Python. Lokale Speicherung ohne Internetverbindung. Betrieb unter Windows und macOS. Eingabe kyrillischer und deutscher Sonderzeichen | SH-02 |
| **Entwicklung** (Prozess, Werkzeuge, Organisation) | Einzelprojekt. GitHub mit Issues, Board, Branches, Pull Requests und Releases. Dokumentation in Markdown | Aufgabenstellung, SH-03 |

## 5. Erhebung

| Technik | Quelle | Ergebnis |
|---|---|---|
| Nutzung der eigenen Erfahrung | Entwickler, der selbst Englisch und Deutsch lernt (gehört zur Zielgruppe SH-01) | Problem "stures Pauken" und fehlender Slang. Wunsch nach Wiederholung von Fehlern und sichtbarem Fortschritt |
| Analyse bestehender Systeme | Q-02 (z. B. Duolingo) | Aufgabentypen "Übersetzung eintippen" und "aus Vorschlägen wählen". Anzeige des Lernfortschritts |
| Analyse bestehender Dokumentation | Q-01 (z. B. multitran.com) | Quelle für Wörter, Phrasen und Slang der vorbereiteten Themen |

Interviews, Workshops und Beobachtungen wurden nicht durchgeführt, da es sich um ein Einzelprojekt mit kurzer Bearbeitungszeit handelt und der Entwickler selbst zur Zielgruppe gehört. Dadurch kann implizites Wissen anderer Lernender fehlen (vgl. Folie 49); dies ist ein bekanntes Risiko.