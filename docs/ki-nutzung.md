# Nutzung von generativer KI

Verwendetes Werkzeug: Claude (Anthropic), als Chat-Assistent während des gesamten Projekts.

Die KI hatte Zugriff auf die Kursmaterialien (Aufgabenstellung, Folien, Kursbuch, Übungen). Ich habe sie gebeten, sich bei allen Vorschlägen an diese Materialien zu halten.

## Wofür wurde KI genutzt

| Phase | Wofür | Prompts (sinngemäß) |
|---|---|---|
| Allgemein | Erklären der Aufgabenstellung, Planung der Schritte, Git- und GitHub-Befehle | "Was muss ich für die Abgabe machen?", "Erkläre Schritt für Schritt, was ich als Nächstes tun muss", "Wie erstelle ich einen Branch und einen Pull Request?" |
| Anforderungen | Formulieren der Dokumente nach den Vorlagen aus dem Kurs (Satzschablone, Use-Case-Vorlage, Gegeben/Wenn/Dann), Prüfen meiner Diagramme | "Formuliere meine Ziele als Anforderungen nach der Satzschablone", "Prüfe meinen Zielbaum und mein Use-Case-Diagramm" |
| Architektur | Vorschlagen von Alternativen, Formulieren der ADRs | "Welche Architekturstile kommen für mein Projekt in Frage?", "Schreibe ADRs nach der Vorlage von Folie 63" |
| Detailentwurf | Erstellen der Klassen-, Sequenz- und Datenmodelldiagramme (Mermaid) und von `entwurf.md` | "Erstelle aus der Architektur ein Klassendiagramm und Sequenzdiagramme für UC-04 und UC-01" |
| Implementierung | Schreiben des gesamten Quellcodes, des Wortschatzes und der Unit-Tests nach meinem Entwurf | "Implementiere den Entwurf in Python 3.12 nach PEP 8 mit Unit-Tests" |
| Tests | Schreiben der Integrations- und Systemtests, Entwürfe für Testkonzept, Akzeptanztests und Testbericht | "Schreibe Systemtests für die Konsole mit simulierten Eingaben", "Leite aus den Akzeptanzkriterien Akzeptanztests ab" |
| Traceability, Change Request | Entwurf der Traceability-Matrix und der Impact-Analyse | "Erstelle eine Traceability-Matrix von den Anforderungen bis zu den Tests" |

## Was habe ich selbst gemacht, geprüft oder verändert

**Inhalt der Anforderungen.** Die Idee, die Probleme, die Zielgruppe, die Ziele, die Sprachpaare, die Themen, die Aufgabentypen und die Entscheidung für Slang kommen von mir. Die Priorisierung mit der 100-Dollar-Methode habe ich selbst und mit einem Freund als zweitem Stakeholder durchgeführt.

**Diagramme der Anforderungsphase.** Zielbaum, Use-Case-Diagramm, Aktivitätsdiagramm und Komponentendiagramm habe ich selbst in draw.io gezeichnet. Die KI hat Fehler darin angemerkt, die ich dann korrigiert habe.

**Entscheidungen.** Ich habe mich für Python statt C#, JSON-Dateien statt einer Datenbank und eine Schichtenarchitektur entschieden, nachdem mir die KI Alternativen vorgeschlagen hatte. Da ich bisher hauptsächlich mit C# gearbeitet hatte, wollte ich zuerst damit arbeiten. Python war aber praktischer.

**Formulierungen.** Texte, die nicht nach mir klangen, habe ich selbst geändert.

**Prüfung des Codes.** Ich habe den Code ausgeführt, Ruff und alle Tests auf Windows laufen lassen und die Ergebnisse mit dem Testbericht verglichen.

**Wortschatz.** Alle Wörter und Übersetzungen habe ich selbst kontrolliert (u. a. mit Multitran).

**Manuelle Tests.** Die manuellen Akzeptanztests (30 Kriterien), die Prüfung der NFR, den Test auf macOS und die Usability-Tests mit zwei Testpersonen habe ich selbst durchgeführt. Die Ergebnisse und Beobachtungen B-01 bis B-04 stammen aus diesen Tests.

**GitHub.** Alle Issues, Branches, Pull Requests, Tags, Releases und das Board habe ich selbst angelegt.

**Diese Dokumente.** Reflexion und KI-Nutzung habe ich selbst geschrieben.

## Was ich daraus gelernt habe

Ich habe verstanden, wie ein Python-Programm aufgebaut ist und wie man es testet, obwohl ich vorher nur wenig Erfahrung mit dieser Programmiersprache hatte. Außerdem kann ich jetzt mit Git, GitHub und der Kommandozeile umgehen und Diagramme mit draw.io erstellen. Am schwierigsten war für mich die Dokumentation: Die vielen Nummern (REQ, NFR, AK, Issues) mussten in allen Dokumenten zueinander passen. Bei der Arbeit mit der KI habe ich gelernt, dass man ihre Ergebnisse immer selbst prüfen muss, weil auch sie Fehler macht, z. B. bei den Issue-Nummern.
