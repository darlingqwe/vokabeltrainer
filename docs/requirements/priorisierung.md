# Priorisierung

## 1. Vorgehen

Es werden zwei Verfahren aus der Vorlesung kombiniert (Folien 67–70):

1. **100-Dollar-Methode für die Epics.** Sie erzwingt Trade-offs und zeigt, wie viel wichtiger ein Epic als ein anderes ist. Bei sechs Epics ist das noch übersichtlich.
2. **MoSCoW (Gruppierung) für jede einzelne Anforderung**, wie in der Aufgabenstellung vorgeschlagen. Bei 33 funktionalen und 9 nicht-funktionalen Anforderungen ist eine Gruppierung schnell durchführbar. Da eine Gruppierung allein keine Trade-offs erzwingt, dient die 100-Dollar-Verteilung der Epics als Grundlage.

Neben dem Wert für den Nutzer werden als Kriterium die technischen Abhängigkeiten berücksichtigt (Folie 66, Spalte "Abhängig von" in `funktionale-anforderungen.md`).

| Klasse | Bedeutung |
|---|---|
| **Must** | Ohne diese Anforderung erfüllt das Produkt seine Vision nicht, Pflicht für v1.0. |
| **Should** | Wichtig, für v1.0 geplant. Wird bei Zeitmangel zuerst gestrichen. |
| **Could** | Nur umsetzen, wenn alle Must- und Should-Anforderungen fertig und getestet sind. |
| **Won't** | In diesem Release bewusst nicht umgesetzt. |

## 2. 100-Dollar-Methode für die Epics

Zwei Stakeholder haben unabhängig je 100 $ verteilt: der Entwickler (SH-02, zugleich Lernender) und ein weiterer Lernender (SH-01), dem Thema und Anwendung vorher kurz erklärt wurden.

| Epic | Entwickler | Lernender | Differenz | Mittelwert |
|---|---|---|---|---|
| EP-04 Slang lernen | 20 | 20 | 0 | 20 |
| EP-06 Lernfortschritt | 20 | 20 | 0 | 20 |
| EP-05 Aus Fehlern lernen | 17 | 20 | +3 | 18,5 |
| EP-03 Abwechslungsreiche Aufgaben | 17 | 15 | −2 | 16 |
| EP-02 Lerninhalte auswählen | 13 | 15 | +2 | 14 |
| EP-01 Profilverwaltung | 13 | 10 | −3 | 11,5 |

**Auswertung:** Beide Stakeholder halten Slang und sichtbaren Lernfortschritt für am wichtigsten (Z2, Z3). Die größten Abweichungen (je 3 $) betreffen EP-01 und EP-05. Sie sind klein, sodass kein schwerwiegender Konflikt besteht (siehe Abschnitt 6). Profilverwaltung und Auswahl der Lerninhalte haben den geringsten Wert, sind aber technische Voraussetzung für alle anderen Epics. Ihre Anforderungen werden deshalb überwiegend als Must eingestuft.

## 3. Funktionale Anforderungen

| ID | Kurzbeschreibung | Priorität | Begründung |
|---|---|---|---|
| REQ-01 | Profil anlegen | Must | Ohne Profil kann kein Lernstand gespeichert werden (EP-01). |
| REQ-02 | Leeren Profilnamen ablehnen | Should | Verhindert unbrauchbare Profile. Das Lernen funktioniert aber auch ohne diese Prüfung. |
| REQ-03 | Doppelten Profilnamen ablehnen | Should | Verhindert Verwechslungen zwischen Profilen. Kein Kern des Lernens. |
| REQ-04 | Profile als Liste anzeigen | Must | Voraussetzung für die Auswahl eines Profils (REQ-05). |
| REQ-05 | Profil auswählen | Must | Ohne Auswahl kein getrennter Lernfortschritt (EP-01). |
| REQ-06 | Beim ersten Start Profil anlegen | Must | Ohne diese Anforderung kann ein neuer Nutzer das Programm nicht beginnen. |
| REQ-07 | Lernstand je Profil und Lernrichtung getrennt | Must | Grundlage für Lernfortschritt (EP-06) und Wiederholung (EP-05). |
| REQ-08 | Lernstand dauerhaft speichern | Must | Ohne Speicherung geht der Fortschritt bei jedem Neustart verloren (Z3). |
| REQ-09 | Lernrichtung wählen | Must | Technische Voraussetzung jeder Lerneinheit (UC-03 wird immer eingebunden). |
| REQ-10 | Ausgangs- und Zielsprache je Lernrichtung | Must | Legt fest, was angezeigt und erwartet wird, Voraussetzung aller Aufgaben. |
| REQ-11 | Thema wählen | Must | Technische Voraussetzung jeder Lerneinheit. |
| REQ-12 | Nur Wörter des Themas abfragen | Must | Ohne diese Regel ist die Themenwahl wirkungslos. |
| REQ-13 | Ungültige Menüeingaben abfangen | Should | Wichtig für die Robustheit (NFR-03), aber kein Kern des Lernens. |
| REQ-14 | Lerneinheit aus 10 Aufgaben | Must | Grundstruktur des Lernens (UC-04). |
| REQ-15 | Alle drei Aufgabentypen je Lerneinheit | Must | Z1 ist UND-Teilziel von Z0, ohne Abwechslung bleibt es Pauken. |
| REQ-16 | Eingetippte Antwort prüfen | Must | Kern jeder Aufgabe (Z1.1). |
| REQ-17 | Deutsche Nomen mit Artikel | Must | Der Artikel gehört zum korrekten Deutschlernen, ohne ihn lernt der Nutzer das Genus (der/die/das) nicht mit. |
| REQ-18 | "richtig" melden | Must | Rückmeldung an den Nutzer ist Teil jeder Aufgabe. |
| REQ-19 | "falsch" melden und Lösung zeigen | Must | Ohne Lösung kann der Nutzer nicht aus Fehlern lernen (Z4). |
| REQ-20 | Vier Vorschläge anzeigen | Must | Aufgabentyp Z1.2 ist UND-Teil von Z1. |
| REQ-21 | Vorschlag per Nummer wählen | Must | Ohne Auswahl ist die Auswahlaufgabe nicht bedienbar. |
| REQ-22 | Gegenrichtungsaufgabe | Must | Aufgabentyp Z1.3 ist UND-Teil von Z1. |
| REQ-23 | Slang in jedem Thema | Must | EP-04 hat den höchsten Betrag (20 $), Z2 ist UND-Teilziel von Z0. |
| REQ-24 | Slang mit "[Slang]" kennzeichnen | Must | Ohne Kennzeichnung erkennt der Nutzer Slang nicht als solchen (Z2). |
| REQ-25 | Fehler am Ende der Lerneinheit wiederholen | Should | Z4.1 und Z4.2 sind ODER-Alternativen. Z4 ist bereits durch REQ-26 erfüllt. Zudem steht Z4.1 im Konflikt mit Z1. |
| REQ-26 | Falsch beantwortete Wörter zuerst | Must | Erfüllt Z4 über die Alternative Z4.2 (EP-05, Mittelwert 18,5 $). |
| REQ-27 | Wort nach 3 richtigen Antworten "gelernt" | Must | Grundlage für den Lernfortschritt (EP-06, 20 $). |
| REQ-28 | "gelernt" bei falscher Antwort entfernen | Must | Ohne diese Regel zeigt der Fortschritt einen falschen Lernstand. |
| REQ-29 | Gelernte Wörter seltener | Should | Verbessert die Effizienz des Lernens, ist aber für Z0–Z4 nicht zwingend. |
| REQ-30 | "X von Y Wörtern gelernt" anzeigen | Must | Z3.1 ist UND-Teil von Z3. EP-06 hat den höchsten Betrag (20 $). |
| REQ-31 | "Z % richtig" anzeigen | Must | Z3.2 ist UND-Teil von Z3. |
| REQ-32 | "noch keine Antworten" statt Prozentwert | Could | Sonderfall der Anzeige, ohne ihn würde "0 % richtig" angezeigt. |
| REQ-33 | Ergebnis "X von 10 richtig" nach der Lerneinheit | Should | Motiviert den Nutzer direkt, der Fortschritt ist aber auch über REQ-30/31 sichtbar. |

## 4. Nicht-funktionale Anforderungen

| ID | Kurzbeschreibung | Priorität | Begründung |
|---|---|---|---|
| NFR-01 | Antwort innerhalb von 1 Sekunde | Should | Wichtig für bequemes Lernen (Z0), bei kleinen Wortlisten praktisch immer erfüllt. |
| NFR-02 | Erlernbar in 3 Minuten | Should | Wichtig für neue Nutzer (Z0), der Test mit Testpersonen kostet Zeit. |
| NFR-03 | Kein Absturz bei ungültiger Eingabe | Must | Ein Absturz bricht die Lerneinheit ab und kann den Lernstand gefährden. |
| NFR-04 | Lernstand bleibt bei Abbruch erhalten | Must | Verlorener Lernstand macht Wiederholung und Fortschritt wertlos (EP-05, EP-06). |
| NFR-05 | Keine Netzwerkverbindung, nur lokale Daten | Must | Folgt aus dem Umfang (offline) und schützt die Daten der Nutzer. |
| NFR-06 | Läuft unter Windows 11 und macOS | Must | Der Lehrende (SH-03) und der Entwickler müssen das Programm starten können. |
| NFR-07 | Kyrillisch und Umlaute korrekt | Must | Ohne korrekte Zeichen ist das Sprachpaar Russisch–Deutsch unbrauchbar. |
| NFR-08 | ≥ 80 % Testabdeckung, 0 Ruff-Verstöße | Must | Tests und Coding-Standard sind Teil der Aufgabenstellung. |
| NFR-09 | Konsolen-Ein-/Ausgabe nur in der Benutzungsschnittstelle | Should | Erleichtert eine spätere grafische Oberfläche, ist für v1.0 aber nicht zwingend. |

## 5. Won't (in diesem Release nicht umgesetzt)

| ID | Funktion | Begründung |
|---|---|---|
| W-01 | Grafische Oberfläche und mobile App | Außerhalb des Umfangs (RB-04), mögliche spätere Erweiterung. |
| W-02 | Benutzerkonten mit Passwort und Online-Speicherung | Widerspricht NFR-05, Annahme A-01. |
| W-03 | Sprachausgabe | Außerhalb des Umfangs (`vision.md`). |
| W-04 | Eingabe eigener Wörter durch den Nutzer | Außerhalb des Umfangs, die Inhalte sind vorbereitet. |
| W-05 | Eigener Modus "Fehler gezielt wiederholen" | Nicht nötig: Falsch beantwortete Wörter werden automatisch in der nächsten Lerneinheit zuerst abgefragt (REQ-26). Ein zusätzlicher Modus würde den Umfang ohne wesentlichen Mehrwert vergrößern. |

## 6. Konflikte und ihre Lösung

| Konflikt | Typ (Folie 73) | Lösung (Folie 74) |
|---|---|---|
| EP-01/EP-02 haben den geringsten Wert, sind aber Voraussetzung für alle anderen Epics. | Abwägung zwischen Wert und technischer Abhängigkeit | Entscheidung: Die Anforderungen werden wegen der Abhängigkeiten als Must eingestuft. |
| Der Lernende gewichtet EP-05 höher (20 $) als der Entwickler (17 $). | Interessenkonflikt (gering) | Entscheidung: EP-05 ist durch REQ-26 (Must) abgedeckt. REQ-25 bleibt Should (siehe nächste Zeile). |
| Z1 (abwechslungsreiche Aufgaben) <-> Z4.1 (sofortige Wiederholung) | Interessenkonflikt | Kreative Lösung: Fehler werden erst am Ende der Lerneinheit wiederholt (UC-05). Zusätzlich Entscheidung: REQ-25 nur Should, da Z4 über Z4.2 erfüllt ist. |

**Grenzen der Priorisierung:** Die 100-Dollar-Methode wurde nur mit zwei Personen durchgeführt. Die Gruppierung (MoSCoW) erzwingt keine Trade-offs, 25 der 33 funktionalen Anforderungen sind Must.
