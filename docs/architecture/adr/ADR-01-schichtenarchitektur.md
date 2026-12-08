# ADR-01: Schichtenarchitektur mit drei Schichten

## Kontext
- Der Vokabeltrainer ist eine lokale Konsolenanwendung für einen Nutzer, entwickelt von einer Person (RB-04, RB-05).
- Konsolen-Ein-/Ausgaben dürfen nur in der Benutzungsschnittstelle stehen. Eine grafische Oberfläche ist als spätere Erweiterung denkbar (NFR-09, `vision.md`).
- Die Kernlogik (Antwortprüfung, Wortauswahl, Lernstand) muss mit Unit-Tests zu mindestens 80 % abgedeckt sein (NFR-08).
- Betrachtete Alternativen: Monolith ohne innere Struktur, Client-Server/Microservices, ereignisgesteuerte Architektur (siehe `architektur.md`, Abschnitt 1).

## Entscheidung
Das Programm wird in drei Schichten gegliedert: Präsentation (Konsolen-UI), Geschäftslogik (Profilverwaltung, Lerneinheit, Lernfortschritt) und Datenzugriff (Profilspeicher, Wortschatz). Es gilt strikte Schichtung: Jede Schicht nutzt nur die direkt darunterliegende Schicht über Schnittstellen.

Begründung: klare Trennung von UI, Logik und Daten. Die Geschäftslogik ist ohne Konsole testbar und die UI austauschbar.

## Status
Akzeptiert

## Konsequenzen
+ Konsolenausgaben und Lernregeln sind getrennt (NFR-09). Eine grafische Oberfläche ersetzt nur die Präsentationsschicht.
+ Die Geschäftslogik kann ohne Benutzereingaben mit Unit-Tests geprüft werden (NFR-08).
+ Änderungen an der Speicherung betreffen nur die Datenzugriffsschicht.
- Mehr Dateien und Schnittstellen als bei einem einfachen Skript.
- Jeder Aufruf durchläuft mehrere Schichten. Bei einem lokalen Programm ist der Overhead jedoch vernachlässigbar (NFR-01).
