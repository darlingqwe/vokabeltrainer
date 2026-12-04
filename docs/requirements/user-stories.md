# Epics und User Stories

> User Stories nach Vorlage aus Folie 31, Akzeptanzkriterien im Format Gegeben/Wenn/Dann (Kursbuch 7.4.5)

## Begriffe

| Begriff | Bedeutung |
|---|---|
| Lerneinheit | Folge von 10 Aufgaben zu einem Thema in einer Lernrichtung |
| gelernt | Ein Wort gilt als gelernt, wenn es dreimal hintereinander richtig beantwortet wurde. |
| Slang | Umgangssprachlicher Ausdruck, in jedem Thema enthalten und mit "[Slang]" gekennzeichnet |
| Artikel | Deutsche Nomen werden mit Artikel gespeichert, angezeigt und abgefragt (z. B. "das Haus"). Englische und russische Wörter werden ohne Artikel verwendet. |

## Übersicht

| Epic | User Stories | Ziel |
|---|---|---|
| EP-01 Profilverwaltung | US-01, US-02 | Umfang, Z3 |
| EP-02 Lerninhalte auswählen | US-03, US-04 | Umfang, Z0 |
| EP-03 Abwechslungsreiche Aufgaben | US-05, US-06, US-07, US-08 | Z1 |
| EP-04 Slang lernen | US-09 | Z2 |
| EP-05 Aus Fehlern lernen | US-10, US-11, US-12 | Z4 |
| EP-06 Lernfortschritt | US-13, US-14 | Z3 |

---

## EP-01 Profilverwaltung
Als Lernender möchte ich ein eigenes Profil nutzen, um meinen Lernfortschritt getrennt von anderen Nutzern zu behalten.

### US-01 Profil anlegen
Als Lernender möchte ich ein Profil mit meinem Namen anlegen, um meinen eigenen Lernfortschritt zu speichern.

| ID | Akzeptanzkriterium |
|---|---|
| AK-01.1 | **Gegeben** es gibt kein Profil "Anna", **wenn** ich ein Profil "Anna" anlege, **dann** erscheint "Anna" in der Profilliste. |
| AK-01.2 | **Gegeben** es gibt das Profil "Anna", **wenn** ich erneut ein Profil "Anna" anlege, **dann** lehnt das System dies mit einer Meldung ab. |
| AK-01.3 | **Gegeben** ein beliebiger Zustand, **wenn** ich einen leeren Namen eingebe, **dann** lehnt das System dies mit einer Meldung ab. |
| AK-01.4 | **Gegeben** es gibt das Profil "Max", **wenn** ich ein Profil "max" anlege, **dann** lehnt das System dies mit einer Meldung ab. |

### US-02 Profil auswählen
Als Lernender möchte ich beim Start mein Profil auswählen, um mit meinem bisherigen Lernfortschritt weiterzulernen.

| ID | Akzeptanzkriterium |
|---|---|
| AK-02.1 | **Gegeben** die Profile "Anna" und "Ben", **wenn** ich "Anna" wähle, **dann** wird Annas Lernfortschritt verwendet. |
| AK-02.2 | **Gegeben** "Anna" hat Wörter gelernt, **wenn** "Ben" eine Lerneinheit bearbeitet, **dann** bleibt Annas Lernfortschritt unverändert. |
| AK-02.3 | **Gegeben** "Anna" hat Wörter gelernt, **wenn** ich das Programm beende, neu starte und "Anna" wähle, **dann** ist Annas Lernfortschritt unverändert vorhanden. |

---

## EP-02 Lerninhalte auswählen
Als Lernender möchte ich Lernrichtung und Thema wählen, um gezielt das zu lernen, was mich interessiert.

### US-03 Lernrichtung wählen
Als Lernender möchte ich eine Lernrichtung wählen, um die Sprache zu lernen, die ich brauche.

| ID | Akzeptanzkriterium |
|---|---|
| AK-03.1 | **Gegeben** ich habe ein Profil gewählt, **wenn** das System die Lernrichtungen anzeigt, **dann** sind genau diese vier wählbar: Englisch -> Deutsch, Deutsch -> Englisch, Russisch -> Deutsch, Deutsch -> Russisch. |
| AK-03.2 | **Gegeben** ich habe "Deutsch -> Englisch" gewählt, **wenn** eine Aufgabe "Übersetzung eintippen" erscheint, **dann** zeigt das System ein deutsches Wort und erwartet die englische Übersetzung. |

### US-04 Thema wählen
Als Lernender möchte ich ein Thema wählen, um Wörter aus einem Bereich zu lernen, der mich interessiert.

| ID | Akzeptanzkriterium |
|---|---|
| AK-04.1 | **Gegeben** ich habe eine Lernrichtung gewählt, **wenn** das System die Themen anzeigt, **dann** sind alle vorbereiteten Themen dieser Lernrichtung wählbar. |
| AK-04.2 | **Gegeben** ich habe das Thema "Reisen" gewählt, **wenn** eine Lerneinheit läuft, **dann** stammen alle abgefragten Wörter aus dem Thema "Reisen". |

---

## EP-03 Abwechslungsreiche Aufgaben
Als Lernender möchte ich verschiedene Aufgabentypen bearbeiten, um nicht stur zu pauken.

### US-05 Übersetzung eintippen (Z1.1)
Als Lernender möchte ich die Übersetzung eines Wortes selbst eintippen, um die richtige Schreibweise zu üben.

| ID | Akzeptanzkriterium |
|---|---|
| AK-05.1 | **Gegeben** die Aufgabe zeigt "house" (Englisch → Deutsch), **wenn** ich "das Haus" eingebe, **dann** wertet das System die Antwort als richtig. |
| AK-05.2 | **Gegeben** die Aufgabe zeigt "house", **wenn** ich " das haus " eingebe, **dann** wertet das System die Antwort als richtig (Groß-/Kleinschreibung sowie Leerzeichen am Anfang und Ende werden ignoriert). |
| AK-05.3 | **Gegeben** die Aufgabe zeigt "house", **wenn** ich "die Maus" eingebe, **dann** wertet das System die Antwort als falsch und zeigt die richtige Lösung "das Haus" an. |
| AK-05.4 | **Gegeben** die Aufgabe zeigt "house", **wenn** ich "Haus" ohne Artikel oder "der Haus" eingebe, **dann** wertet das System die Antwort als falsch und zeigt die richtige Lösung "das Haus" an. |

### US-06 Aus vier Vorschlägen wählen (Z1.2)
Als Lernender möchte ich die richtige Übersetzung aus vier Vorschlägen auswählen, um Wörter auch ohne exakte Schreibweise wiederzuerkennen.

| ID | Akzeptanzkriterium |
|---|---|
| AK-06.1 | **Gegeben** eine Auswahlaufgabe zu "house", **wenn** das System sie anzeigt, **dann** gibt es genau vier nummerierte Vorschläge: genau einer ist "das Haus", die drei anderen sind Übersetzungen anderer Wörter desselben Themas. |
| AK-06.2 | **Gegeben** eine Auswahlaufgabe zu "house", **wenn** ich die Nummer von "das Haus" eingebe, **dann** wertet das System die Antwort als richtig. |
| AK-06.3 | **Gegeben** eine Auswahlaufgabe zu "house", **wenn** ich die Nummer eines anderen Vorschlags eingebe, **dann** wertet das System die Antwort als falsch und zeigt die richtige Lösung an. |

### US-07 In die Gegenrichtung übersetzen (Z1.3)
Als Lernender möchte ich Wörter auch in die Gegenrichtung übersetzen, um sie in beide Richtungen zu beherrschen.

| ID | Akzeptanzkriterium |
|---|---|
| AK-07.1 | **Gegeben** die Lernrichtung "Englisch → Deutsch", **wenn** eine Gegenrichtungsaufgabe "das Haus" zeigt, **dann** erwartet das System "house" als richtige Antwort. |

### US-08 Aufgabentypen abwechseln (Z1)
Als Lernender möchte ich, dass sich die Aufgabentypen abwechseln, um abwechslungsreich zu lernen.

| ID | Akzeptanzkriterium |
|---|---|
| AK-08.1 | **Gegeben** eine Lerneinheit mit 10 Aufgaben, **wenn** ich sie vollständig bearbeite, **dann** kommt jeder der drei Aufgabentypen mindestens einmal vor. |

---

## EP-04 Slang lernen
Als Lernender möchte ich Slang-Ausdrücke lernen, um die gesprochene Alltagssprache zu verstehen.

### US-09 Slang erkennen (Z2)
Als Lernender möchte ich Slang-Ausdrücke innerhalb der Themen als solche erkennen, um sie von der Standardsprache zu unterscheiden.

| ID | Akzeptanzkriterium |
|---|---|
| AK-09.1 | **Gegeben** die vorbereiteten Inhalte, **wenn** ich ein beliebiges Thema betrachte, **dann** enthält es mindestens einen Slang-Ausdruck. |
| AK-09.2 | **Gegeben** ein Wort ist als Slang gekennzeichnet, **wenn** es in einer Aufgabe angezeigt wird, **dann** steht "[Slang]" daneben. |
| AK-09.3 | **Gegeben** ein Wort ist nicht als Slang gekennzeichnet, **wenn** es in einer Aufgabe angezeigt wird, **dann** steht kein "[Slang]" daneben. |

---

## EP-05 Aus Fehlern lernen
Als Lernender möchte ich falsch beantwortete Wörter wiederholen, um sie mir dauerhaft einzuprägen.

### US-10 Sofortige Wiederholung (Z4.1)
Als Lernender möchte ich ein falsch beantwortetes Wort in derselben Lerneinheit noch einmal bekommen, um meinen Fehler sofort zu korrigieren.

| ID | Akzeptanzkriterium |
|---|---|
| AK-10.1 | **Gegeben** ich habe "das Haus" in der laufenden Lerneinheit falsch beantwortet, **wenn** die übrigen Aufgaben der Lerneinheit bearbeitet sind, **dann** wird "das Haus" am Ende der Lerneinheit noch einmal abgefragt. |
| AK-10.2 | **Gegeben** ich habe in der laufenden Lerneinheit alle Aufgaben richtig beantwortet, **wenn** die 10 Aufgaben bearbeitet sind, **dann** endet die Lerneinheit ohne Wiederholung. |

### US-11 Spätere Wiederholung (Z4.2)
Als Lernender möchte ich, dass falsch beantwortete Wörter in der nächsten Lerneinheit zuerst kommen, um sie mir langfristig einzuprägen.

| ID | Akzeptanzkriterium |
|---|---|
| AK-11.1 | **Gegeben** ich habe "das Haus" in der letzten Lerneinheit zum Thema "Reisen" falsch beantwortet, **wenn** ich eine neue Lerneinheit zu "Reisen" starte, **dann** werden die zuletzt falsch beantworteten Wörter, darunter "das Haus", vor allen anderen Wörtern abgefragt. |

### US-12 Gelernte Wörter seltener abfragen (Z4)
Als Lernender möchte ich, dass gelernte Wörter seltener abgefragt werden, um meine Zeit auf Wörter zu konzentrieren, die ich noch nicht beherrsche.

| ID | Akzeptanzkriterium |
|---|---|
| AK-12.1 | **Gegeben** ein Wort wurde dreimal hintereinander richtig beantwortet, **wenn** das System den Lernstand prüft, **dann** gilt das Wort als gelernt. |
| AK-12.2 | **Gegeben** ein gelerntes Wort, **wenn** ich es falsch beantworte, **dann** gilt es nicht mehr als gelernt. |
| AK-12.3 | **Gegeben** ein Thema mit 15 Wörtern, davon 3 gelernt, **wenn** ich eine Lerneinheit starte, **dann** enthält sie keine gelernten Wörter. |
| AK-12.4 | **Gegeben** ein Thema mit 15 Wörtern, davon 8 gelernt, **wenn** ich eine Lerneinheit starte, **dann** enthält sie alle 7 nicht gelernten Wörter und 3 gelernte Wörter. |

---

## EP-06 Lernfortschritt
Als Lernender möchte ich meinen Lernfortschritt sehen, um zu wissen, wie viel ich noch lernen muss.

### US-13 Lernfortschritt je Thema anzeigen (Z3.1, Z3.2)
Als Lernender möchte ich je Thema sehen, wie viele Wörter ich gelernt habe und wie viel Prozent meiner Antworten richtig waren, um meinen Fortschritt einzuschätzen.

| ID | Akzeptanzkriterium |
|---|---|
| AK-13.1 | **Gegeben** das Thema "Reisen" hat 15 Wörter, davon 6 gelernt, **wenn** ich den Lernfortschritt aufrufe, **dann** zeigt das System "6 von 15 Wörtern gelernt". |
| AK-13.2 | **Gegeben** ich habe im Thema "Reisen" bisher 20 Antworten gegeben, davon 15 richtig, **wenn** ich den Lernfortschritt aufrufe, **dann** zeigt das System "75 % richtig". |

### US-14 Ergebnis der Lerneinheit anzeigen (Z3.2)
Als Lernender möchte ich nach jeder Lerneinheit sehen, wie viele Aufgaben ich richtig beantwortet habe, um meinen Lernerfolg sofort einzuschätzen.

| ID | Akzeptanzkriterium |
|---|---|
| AK-14.1 | **Gegeben** ich habe in einer Lerneinheit 7 der 10 Aufgaben richtig beantwortet, **wenn** die Lerneinheit endet, **dann** zeigt das System "7 von 10 richtig". |
| AK-14.2 | **Gegeben** ich habe 7 der 10 Aufgaben richtig beantwortet und am Ende ein Wort bei der Wiederholung richtig beantwortet, **wenn** die Lerneinheit endet, **dann** zeigt das System weiterhin "7 von 10 richtig" (Wiederholungen zählen nicht zum Ergebnis). |