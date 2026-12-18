# Reflexion

## Was lief gut

**Anforderungen als Grundlage für die Tests.** Die Akzeptanzkriterien habe ich im Format Gegeben/Wenn/Dann geschrieben. Dadurch konnte ich später aus fast jedem Kriterium direkt einen Testfall ableiten. Am Ende ist jedes der 34 Akzeptanzkriterien mindestens einmal geprüft, 30 davon zusätzlich manuell.

**Schichtenarchitektur.** Die Trennung in Präsentation, Logik und Daten (ADR-01) hat sich gelohnt. Die Logik konnte ich ohne Konsole und ohne echte Dateien testen, weil die Speicher hinter Schnittstellen liegen (ADR-04). Bei der Impact-Analyse in `change-request.md` hat sich gezeigt, dass eine neue Funktion nur 2 von 6 Komponenten betreffen würde.

**Tests haben einen echten Fehler gefunden.** Beim Schreiben der Systemtests ist aufgefallen, dass die Vorschläge bei Auswahlaufgaben trotz festem Zufallswert bei jedem Start anders waren (#22). Im normalen Betrieb hätte den Fehler niemand bemerkt, aber die Tests wären nicht reproduzierbar gewesen. Er wurde über ein Issue, einen eigenen Branch und einen Regressionstest behoben.

**Lauffähig auf zwei Systemen.** Das Programm läuft auf Windows 11 und macOS, auch mit kyrillischen Zeichen und Umlauten.

Für mich war es eine neue Erfahrung, auf diese Art mit KI zu arbeiten. Ich hatte praktisch keine Erfahrung mit Python, mit draw.io und damit, wie man ein solches Programm von den Anforderungen bis zu den Tests entwickelt. Trotzdem konnte ich zusammen mit der KI das Programm, die Dokumentation und die Tests erstellen. Dabei habe ich vor allem gelernt, wie die einzelnen Phasen zusammenhängen.

## Was würde ich anders machen

**Früher anfangen.** Ich habe spät mit dem Projekt begonnen. Dadurch lagen Implementierung, Tests und Dokumentation zeitlich sehr eng beieinander, und die Commit-Historie konzentriert sich auf die letzten Wochen.

**Das Board von Anfang an nutzen.** Die Issues habe ich zwar für jede Phase angelegt, das GitHub-Projects-Board aber erst am Ende eingerichtet. Mit dem Board von Beginn an hätte ich die Arbeit besser planen und den Stand schneller sehen können.

**Auf Issue- und PR-Nummern achten.** Issues und Pull Requests teilen sich auf GitHub die Nummern. Das wusste ich nicht, deshalb hat ein PR auf die falsche Nummer verwiesen und ich musste ein Issue manuell schließen (#21).

**Usability früher testen.** Beide Testpersonen fanden es unbequem, dass man eine Lerneinheit nur mit Strg+C verlassen kann (B-02). Das hätte ich schon beim Use Case UC-04 als alternativen Ablauf vorsehen können. Außerdem habe ich der ersten Testperson geholfen, sodass ihr Ergebnis für NFR-02 nicht aussagekräftig ist. Beim nächsten Mal würde ich den Ablauf des Tests vorher festlegen.

**Testumgebung früher prüfen.** Auf dem Mac war zuerst nur Python 3.9 installiert, und das Programm brach mit einer unverständlichen Meldung ab (B-03). Eine Prüfung der Python-Version beim Start wäre benutzerfreundlicher.

## Welche Artefakte haben mir am meisten geholfen und warum

**Akzeptanzkriterien.** Sie waren die direkte Vorlage für die Tests und haben bei der Implementierung gezeigt, wann eine Funktion fertig ist.

**Use Case UC-04 mit Aktivitätsdiagramm.** Die Lerneinheit ist der komplizierteste Teil des Programms (Wortauswahl, Aufgabentypen, Wiederholung, Ergebnis). Das Diagramm hat den Ablauf übersichtlich gemacht, bevor ich an Klassen gedacht habe.

**ADRs.** Durch die ADRs kann ich begründen, warum ich JSON statt SQLite und eine Schichtenarchitektur gewählt habe, und nicht nur, was ich gewählt habe.

**Traceability-Matrix.** Mit der Matrix lässt sich zu jeder Anforderung sofort sagen, welche Klassen, Dateien und Tests betroffen sind. Dadurch war die Impact-Analyse schnell möglich.

Außerdem war für mich die klare Struktur des Repositorys sehr wichtig: Jede Phase hat einen eigenen Ordner (z. B. docs/requirements, docs/architecture, docs/testing) und jedes Thema eine eigene Datei. So verliert man kaum den Überblick und findet alle benötigten Dateien und Stellen sofort.

## Fazit

Das Projekt selbst war für mich etwas Neues und sehr lehrreich. Mir hat es gefallen, allein statt in einer Gruppe zu arbeiten: Man setzt sich selbst Ziele und Fristen und gestaltet den Ablauf komplett selbst. Dabei habe ich aber auch gemerkt, dass man sich die Zeit dann selbst gut einteilen muss. Am Ende ist ein lauffähiges und getestetes Programm mit vollständiger Dokumentation entstanden.
