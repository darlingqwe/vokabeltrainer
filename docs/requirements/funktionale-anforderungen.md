# Detaillierte funktionale Anforderungen


## EP-01 Profilverwaltung

| ID | Anforderung | User Story | Use Case | Abhängig von |
|---|---|---|---|---|
| REQ-01 | Das System muss dem Lernenden die Möglichkeit bieten, ein Profil mit einem Namen anzulegen. | US-01 | UC-01 | - |
| REQ-02 | Falls der eingegebene Profilname leer ist, muss das System das Anlegen ablehnen und eine Fehlermeldung anzeigen. | US-01 | UC-01 | REQ-01 |
| REQ-03 | Falls bereits ein Profil mit dem eingegebenen Namen existiert (ohne Berücksichtigung der Groß-/Kleinschreibung), muss das System das Anlegen ablehnen und eine Fehlermeldung anzeigen. | US-01 | UC-01 | REQ-01 |
| REQ-04 | Das System muss beim Start alle vorhandenen Profile als nummerierte Liste anzeigen. | US-02 | UC-02 | - |
| REQ-05 | Das System muss dem Lernenden die Möglichkeit bieten, ein Profil über seine Nummer auszuwählen. | US-02 | UC-02 | REQ-04 |
| REQ-06 | Falls beim Start noch kein Profil existiert, muss das System das Anlegen eines Profils starten. | US-01 | UC-02 | REQ-01 |
| REQ-07 | Das System muss den Lernstand je Profil und Lernrichtung getrennt speichern. | US-02 | UC-02 | REQ-05 |
| REQ-08 | Das System muss den Lernstand dauerhaft speichern, sodass er nach einem Neustart des Programms unverändert vorhanden ist. | US-02 | UC-02, UC-04 | REQ-07 |

## EP-02 Lerninhalte auswählen

| ID | Anforderung | User Story | Use Case | Abhängig von |
|---|---|---|---|---|
| REQ-09 | Das System muss dem Lernenden die Möglichkeit bieten, eine der vier Lernrichtungen Englisch -> Deutsch, Deutsch -> Englisch, Russisch -> Deutsch und Deutsch -> Russisch zu wählen. | US-03 | UC-03 | - |
| REQ-10 | Das System muss bei den Aufgabentypen "Übersetzung eintippen" und "Aus vier Vorschlägen wählen" das Wort in der Ausgangssprache der gewählten Lernrichtung anzeigen und die Antwort in der Zielsprache erwarten. | US-03 | UC-04 | REQ-09 |
| REQ-11 | Das System muss dem Lernenden die Möglichkeit bieten, eines der vorbereiteten Themen der gewählten Lernrichtung zu wählen. | US-04 | UC-03 | REQ-09 |
| REQ-12 | Das System muss in einer Lerneinheit ausschließlich Wörter des gewählten Themas abfragen. | US-04 | UC-04 | REQ-11 |
| REQ-13 | Falls der Lernende bei einer Auswahl im Menü (Profil, Lernrichtung, Thema) eine ungültige Nummer eingibt, muss das System eine Fehlermeldung anzeigen und die Auswahl erneut anbieten. | US-02, US-03, US-04 | UC-02, UC-03 | REQ-05, REQ-09, REQ-11 |

## EP-03 Abwechslungsreiche Aufgaben

| ID | Anforderung | User Story | Use Case | Abhängig von |
|---|---|---|---|---|
| REQ-14 | Das System muss eine Lerneinheit aus 10 Aufgaben bilden. | US-08 | UC-04 | REQ-12 |
| REQ-15 | Das System muss die drei Aufgabentypen so auf die 10 Aufgaben verteilen, dass jeder Aufgabentyp mindestens einmal vorkommt. | US-08 | UC-04 | REQ-14 |
| REQ-16 | Das System muss eine eingetippte Antwort als richtig werten, wenn sie ohne Berücksichtigung der Groß-/Kleinschreibung und der Leerzeichen am Anfang und Ende mit der gespeicherten Übersetzung übereinstimmt. | US-05, US-07 | UC-04 | - |
| REQ-17 | Das System muss deutsche Nomen mit Artikel anzeigen und eine eingetippte Antwort ohne korrekten Artikel als falsch werten. | US-05 | UC-04 | REQ-16 |
| REQ-18 | Falls eine Antwort richtig ist, muss das System "richtig" melden. | US-05, US-06, US-07 | UC-04 | REQ-16, REQ-21 |
| REQ-19 | Falls eine Antwort falsch ist, muss das System "falsch" melden und die richtige Lösung anzeigen. | US-05, US-06 | UC-04 | REQ-16, REQ-21 |
| REQ-20 | Das System muss bei einer Auswahlaufgabe genau vier nummerierte Vorschläge anzeigen, genau einer ist die richtige Übersetzung, die drei anderen sind Übersetzungen anderer Wörter desselben Themas. | US-06 | UC-04 | REQ-12 |
| REQ-21 | Das System muss dem Lernenden die Möglichkeit bieten, bei einer Auswahlaufgabe einen Vorschlag über seine Nummer auszuwählen. | US-06 | UC-04 | REQ-20 |
| REQ-22 | Das System muss bei einer Gegenrichtungsaufgabe das Wort in der Zielsprache der gewählten Lernrichtung anzeigen und die Antwort in der Ausgangssprache erwarten. | US-07 | UC-04 | REQ-09 |

## EP-04 Slang lernen

| ID | Anforderung | User Story | Use Case | Abhängig von |
|---|---|---|---|---|
| REQ-23 | Das System muss in jedem Thema mindestens einen als Slang gekennzeichneten Ausdruck enthalten. | US-09 | UC-04 | REQ-11 |
| REQ-24 | Falls ein angezeigtes Wort als Slang gekennzeichnet ist, muss das System "[Slang]" neben dem Wort anzeigen. | US-09 | UC-04 | REQ-23 |

## EP-05 Aus Fehlern lernen

| ID | Anforderung | User Story | Use Case | Abhängig von |
|---|---|---|---|---|
| REQ-25 | Falls in einer Lerneinheit mindestens ein Wort falsch beantwortet wurde, muss das System nach den 10 Aufgaben jedes falsch beantwortete Wort einmal erneut abfragen. | US-10 | UC-05 | REQ-14, REQ-19 |
| REQ-26 | Das System muss beim Zusammenstellen einer Lerneinheit zuerst die Wörter des Themas auswählen, deren letzte Antwort falsch war. | US-11 | UC-04 | REQ-07, REQ-14 |
| REQ-27 | Das System muss ein Wort als gelernt kennzeichnen, sobald es dreimal hintereinander richtig beantwortet wurde. | US-12 | UC-04 | REQ-07 |
| REQ-28 | Falls ein gelerntes Wort falsch beantwortet wird, muss das System die Kennzeichnung "gelernt" entfernen. | US-12 | UC-04 | REQ-27 |
| REQ-29 | Das System muss gelernte Wörter nur dann in eine Lerneinheit aufnehmen, wenn das Thema weniger als 10 nicht gelernte Wörter enthält. | US-12 | UC-04 | REQ-14, REQ-27 |

## EP-06 Lernfortschritt

| ID | Anforderung | User Story | Use Case | Abhängig von |
|---|---|---|---|---|
| REQ-30 | Das System muss dem Lernenden die Möglichkeit bieten, für ein Thema den Lernfortschritt im Format "X von Y Wörtern gelernt" anzuzeigen. | US-13 | UC-06 | REQ-27 |
| REQ-31 | Das System muss im Lernfortschritt den Anteil richtiger an allen bisher im Thema gegebenen Antworten in ganzen Prozent anzeigen ("Z % richtig"). | US-13 | UC-06 | REQ-07 |
| REQ-32 | Falls im Thema noch keine Antwort gegeben wurde, muss das System statt des Prozentwerts "noch keine Antworten" anzeigen. | US-13 | UC-06 | REQ-31 |
| REQ-33 | Das System muss nach jeder Lerneinheit das Ergebnis im Format "X von 10 richtig" anzeigen. Wiederholungen nach REQ-25 werden dabei nicht gezählt. | US-14 | UC-04 | REQ-14, REQ-25 |
