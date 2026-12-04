# Nicht-funktionale Anforderungen, Randbedingungen und Annahmen

## 1. Qualitätsanforderungen

Die Qualitätsanforderungen sind messbar formuliert.

| ID | Qualitätsmerkmal | Anforderung | Prüfung | Bezug |
|---|---|---|---|---|
| NFR-01 | Performance | Nach der Eingabe einer Antwort muss das System das Ergebnis und die nächste Aufgabe innerhalb von 1 Sekunde anzeigen. | Zeitmessung im Systemtest auf dem Entwicklungsrechner | Z0 |
| NFR-02 | Usability | Ein neuer Nutzer muss ohne Anleitung innerhalb von 3 Minuten ein Profil anlegen und eine Lerneinheit starten können. | Test mit 2 Testpersonen, Zeitmessung | Z0, SH-01 |
| NFR-03 | Usability | Bei ungültigen Eingaben darf das Programm nicht abbrechen. Es muss eine Meldung anzeigen und die Eingabe erneut anfordern. | Systemtests mit ungültigen Eingaben: 0 Abstürze | REQ-02, REQ-03, REQ-13 |
| NFR-04 | Zuverlässigkeit | Wird das Programm während einer Lerneinheit beendet, muss der zuvor gespeicherte Lernstand unverändert und beim nächsten Start lesbar sein. | Test: Programm während einer Lerneinheit beenden, neu starten, Lernstand prüfen | REQ-08 |
| NFR-05 | Sicherheit | Das System darf keine Netzwerkverbindung aufbauen und außer dem Profilnamen keine personenbezogenen Daten speichern. Alle Daten liegen lokal. | Code-Review | Umfang (offline) |
| NFR-06 | Portabilität | Das Programm muss unter Windows 11 und macOS mit Python ≥ 3.12 ohne zusätzliche Pakete laufen und sich in höchstens 3 Schritten laut README installieren und starten lassen. | Installationstest auf beiden Systemen | RB-02, SH-03 |
| NFR-07 | Portabilität | Kyrillische Zeichen und deutsche Umlaute müssen im Terminal unter Windows und macOS korrekt eingegeben und angezeigt werden. | Systemtest auf beiden Systemen | Sprachpaar Russisch–Deutsch |
| NFR-08 | Wartbarkeit | Die Kernlogik (Antwortprüfung, Wortauswahl, Lernstand) muss durch automatisierte Unit-Tests (unittest) mit mindestens 80 % Anweisungsüberdeckung geprüft sein. Ruff meldet 0 Verstöße. | Messung mit coverage und Ruff | SH-02, Aufgabenstellung |
| NFR-09 | Wartbarkeit | Ein- und Ausgaben über die Konsole dürfen nur in der Schicht der Benutzungsschnittstelle erfolgen. Die Fachlogik enthält kein print und kein input. | Code-Review | Umfang (spätere grafische Oberfläche) |

## 2. Randbedingungen

| ID | Art | Randbedingung |
|---|---|---|
| RB-01 | Termin | Release v1.0 muss bis 18.12.2026, 23:59 Uhr vorliegen. |
| RB-02 | Technologie | Python ≥ 3.12, zur Laufzeit wird nur die Standardbibliothek verwendet. |
| RB-03 | Technologie | Coding-Standard PEP 8, Docstrings nach PEP 257, Prüfung mit dem Linter Ruff. |
| RB-04 | Technologie | Das Programm ist eine Konsolenanwendung. |
| RB-05 | Organisation | Einzelprojekt, Verwaltung mit GitHub (Issues, Board, Pull Requests, Releases), Dokumentation in Markdown. |

## 3. Annahmen

| ID | Annahme |
|---|---|
| A-01 | Ein Rechner wird ggf. von mehreren Personen genutzt. Profile ohne Passwort genügen, ein Schutz zwischen den Nutzern ist nicht nötig. |
| A-02 | Jedes Thema enthält je Lernrichtung mindestens 10 Wörter (nötig für 10 Aufgaben und vier Vorschläge). |
| A-03 | Jedes Wort hat genau eine richtige Übersetzung. |
| A-04 | Das Terminal unterstützt UTF-8. |
