# Akzeptanztests

Die Akzeptanztests sind aus den Akzeptanzkriterien in `docs/requirements/user-stories.md` abgeleitet. Jedes Kriterium wird automatisiert geprüft (Spalte "Automatisierter Test") und zusätzlich manuell im Terminal (Spalte "Manuell").

In den Akzeptanzkriterien steht als Beispiel das Thema "Reisen" mit 15 Wörtern. Im mitgelieferten Wortschatz gibt es dieses Thema nicht, die Themen haben je 14 Wörter. Für die manuellen Tests wird deshalb das Thema "Alltag" (Englisch -> Deutsch) verwendet, darin gibt es "house" / "das Haus". Die automatisierten Unit-Tests verwenden ein Testthema "Reisen" mit 15 Wörtern aus `tests/fakes.py`.

Start des Programms: `cd src` und `python -m vokabeltrainer`. Für einen Test mit leerem Zustand den Ordner `~/.vokabeltrainer/profile` vorher umbenennen oder löschen.

Legende Spalte "Manuell": ✅ bestanden, ❌ nicht bestanden (mit Issue-Nummer), leer = noch nicht geprüft.

## EP-01 Profilverwaltung

| AK | Eingaben | Erwartetes Ergebnis | Automatisierter Test | Manuell |
|---|---|---|---|---|
| AK-01.1 | erster Start ohne Profil, Name "Anna", danach "Profil wechseln" | Meldung "Profil "Anna" wurde angelegt.", Hauptmenü "(Anna)"; unter "Profil wechseln" steht "Anna" in der Profilliste | `test_profilverwaltung.test_profil_anlegen`, `test_system.test_erster_start_legt_profil_an`, `test_system.test_profil_auswaehlen_nach_neustart` | ✅ |
| AK-01.2 | Profil "Anna" existiert, "Neues Profil", Name "Anna" | Meldung "Ein Profil "Anna" existiert bereits.", erneute Eingabe | `test_profilverwaltung.test_doppelter_name_abgelehnt`, `test_system.test_leere_und_doppelte_namen_werden_abgelehnt` | ✅ |
| AK-01.3 | "Neues Profil", leere Eingabe (nur Enter) | Meldung "Der Name darf nicht leer sein.", erneute Eingabe | `test_profilverwaltung.test_leerer_name_abgelehnt`, `test_system.test_leere_und_doppelte_namen_werden_abgelehnt` | ✅ |
| AK-01.4 | Profil "Max" existiert, "Neues Profil", Name "max" | Meldung "existiert bereits", erneute Eingabe | `test_profilverwaltung.test_doppelter_name_ohne_gross_klein`, `test_system.test_leere_und_doppelte_namen_werden_abgelehnt` | ✅ |
| AK-02.1 | Profile "Anna" und "Ben", Programm neu starten, Nummer von "Anna" | Hauptmenü zeigt "(Anna)", Lernfortschritt von Anna | `test_system.test_profil_auswaehlen_nach_neustart` | ✅ |
| AK-02.2 | Anna lernt "Alltag", dann lernt Ben "Alltag" mit falschen Antworten, dann Lernfortschritt von Anna | Annas Prozentwert ist unverändert | `test_daten.test_lernstand_je_profil_und_richtung_getrennt`, `test_integration.test_lernstand_getrennt_nach_profil_und_richtung`, `test_system.test_profile_sind_getrennt` | ✅ |
| AK-02.3 | Anna lernt "Alltag", Programm beenden, neu starten, "Anna" wählen, Lernfortschritt | gleicher Lernfortschritt wie vor dem Beenden | `test_daten.test_lernstand_nach_neustart_vorhanden`, `test_integration.test_lernstand_wird_gespeichert_und_wieder_geladen`, `test_system.test_lernstand_bleibt_nach_neustart_erhalten` | ✅ |   

## EP-02 Lerninhalte auswählen

| AK | Eingaben | Erwartetes Ergebnis | Automatisierter Test | Manuell |
|---|---|---|---|---|
| AK-03.1 | Hauptmenü "Lernen" | genau vier Lernrichtungen: Englisch -> Deutsch, Deutsch -> Englisch, Russisch -> Deutsch, Deutsch -> Russisch | `test_modelle.test_vier_lernrichtungen`, `test_system.test_russisch_mit_kyrillischen_zeichen` | ✅ |
| AK-03.2 | Lernrichtung "Deutsch -> Englisch", Aufgabe "Übersetzung eintippen" | deutsches Wort wird angezeigt, englische Antwort ist richtig | `test_lerneinheit.test_frage_und_loesung_je_lernrichtung` | ✅ |
| AK-04.1 | Lernrichtung wählen | Themen Alltag, Lebensmittel, Restaurant, Schule, Sport | `test_daten.test_fuenf_themen_je_sprachpaar` | ✅ |
| AK-04.2 | Thema "Alltag", ganze Lerneinheit | alle Wörter stammen aus "Alltag" | `test_lerneinheit.test_zehn_aufgaben_aus_dem_thema`, `test_system.test_alle_woerter_aus_dem_gewaehlten_thema` | ✅ |

## EP-03 Abwechslungsreiche Aufgaben

| AK | Eingaben | Erwartetes Ergebnis | Automatisierter Test | Manuell |
|---|---|---|---|---|
| AK-05.1 | Aufgabe "house" (Eintippen), Eingabe "das Haus" | "richtig" | `test_aufgaben.test_richtige_antwort` | ✅ |
| AK-05.2 | Aufgabe "house", Eingabe " das haus " | "richtig" | `test_aufgaben.test_gross_klein_und_leerzeichen_ignoriert` | ✅ |
| AK-05.3 | Aufgabe "house", Eingabe "die Maus" | "falsch – richtig ist: das Haus" | `test_aufgaben.test_falsche_antwort`, `test_system.test_fehler_werden_am_ende_wiederholt` | ✅ |
| AK-05.4 | Aufgabe "house", Eingabe "Haus" bzw. "der Haus" | "falsch – richtig ist: das Haus" | `test_aufgaben.test_ohne_oder_mit_falschem_artikel_falsch` | ✅ |
| AK-06.1 | Auswahlaufgabe | genau vier nummerierte Vorschläge, einer davon richtig, die anderen aus demselben Thema | `test_lerneinheit.test_auswahl_hat_vier_vorschlaege` | ✅ |
| AK-06.2 | Auswahlaufgabe, Nummer der richtigen Lösung | "richtig" | `test_aufgaben.test_richtige_nummer` | ✅ |
| AK-06.3 | Auswahlaufgabe, Nummer eines anderen Vorschlags | "falsch – richtig ist: …" | `test_aufgaben.test_falsche_nummer`, `test_system.test_fehler_werden_am_ende_wiederholt` | ✅ |
| AK-07.1 | Englisch -> Deutsch, Gegenrichtungsaufgabe "das Haus", Eingabe "house" | "richtig" | `test_aufgaben.test_gegenrichtung`, `test_lerneinheit.test_frage_und_loesung_je_lernrichtung` | ✅ |
| AK-08.1 | ganze Lerneinheit | alle drei Aufgabentypen kommen vor | `test_lerneinheit.test_jeder_aufgabentyp_mindestens_einmal`, `test_system.test_alles_richtig_ohne_wiederholung` | ✅ |

## EP-04 Slang lernen

| AK | Eingaben | Erwartetes Ergebnis | Automatisierter Test | Manuell |
|---|---|---|---|---|
| AK-09.1 | Wortschatzdateien aller Themen | jedes Thema enthält Slang (je 2 Ausdrücke) | `test_daten.test_inhalt_jedes_themas` | ✅ |
| AK-09.2 | Lerneinheit, bis "chill" oder "hang out" kommt | "[Slang]" steht neben dem Wort | `test_system.test_slang_wird_gekennzeichnet` | ✅ |
| AK-09.3 | Lerneinheit, normales Wort z. B. "house" | kein "[Slang]" | `test_system.test_slang_wird_gekennzeichnet` | ✅ |

## EP-05 Aus Fehlern lernen

| AK | Eingaben | Erwartetes Ergebnis | Automatisierter Test | Manuell |
|---|---|---|---|---|
| AK-10.1 | Lerneinheit, ein Wort falsch beantworten | nach Aufgabe 10 erscheint "Wiederholung" mit diesem Wort | `test_lerneinheit.test_fehler_am_ende_wiederholen`, `test_system.test_fehler_werden_am_ende_wiederholt` | ✅ |
| AK-10.2 | Lerneinheit, alles richtig | keine Wiederholung, direkt "Ergebnis: 10 von 10 richtig" | `test_lerneinheit.test_ohne_fehler_keine_wiederholung`, `test_system.test_alles_richtig_ohne_wiederholung` | ✅ |
| AK-11.1 | Lerneinheit mit falschen Antworten (auch in der Wiederholung falsch), neue Lerneinheit im selben Thema | die falsch beantworteten Wörter kommen zuerst | `test_lerneinheit.test_zuletzt_falsche_zuerst`, `test_integration.test_falsche_woerter_kommen_nach_neustart_zuerst` | ✅ |
| AK-12.1 | ein Wort dreimal hintereinander richtig | Wort gilt als gelernt | `test_modelle.test_nach_drei_richtigen_gelernt` | – (nur automatisiert, mehrere Lerneinheiten nötig) |
| AK-12.2 | gelerntes Wort falsch beantworten | Wort gilt nicht mehr als gelernt | `test_modelle.test_falsche_antwort_entfernt_gelernt` | – (nur automatisiert) |
| AK-12.3 | Thema mit 15 Wörtern, 3 gelernt | Lerneinheit ohne gelernte Wörter | `test_lerneinheit.test_gelernte_nicht_wenn_genug_offene` | – (nur automatisiert) |
| AK-12.4 | Thema mit 15 Wörtern, 8 gelernt | 7 nicht gelernte und 3 gelernte Wörter | `test_lerneinheit.test_gelernte_zum_auffuellen` | – (nur automatisiert) |

## EP-06 Lernfortschritt

| AK | Eingaben | Erwartetes Ergebnis | Automatisierter Test | Manuell |
|---|---|---|---|---|
| AK-13.1 | Lernfortschritt für ein Thema aufrufen | "X von 14 Wörtern gelernt" | `test_lernfortschritt.test_gelernte_und_prozent`, `test_system.test_fortschritt_vor_und_nach_einer_lerneinheit` | ✅ |
| AK-13.2 | Lernfortschritt nach einer Lerneinheit | "Z % richtig"; ohne Antworten "noch keine Antworten" | `test_lernfortschritt.test_gelernte_und_prozent`, `test_lernfortschritt.test_ohne_antworten`, `test_system.test_fortschritt_vor_und_nach_einer_lerneinheit` | ✅ |
| AK-14.1 | Lerneinheit mit 3 falschen Antworten | "Ergebnis: 7 von 10 richtig" | `test_lerneinheit.test_ergebnis_ohne_wiederholungen`, `test_system.test_fehler_werden_am_ende_wiederholt` | ✅ |
| AK-14.2 | wie AK-14.1, Wiederholungen richtig beantworten | weiterhin "7 von 10 richtig" | `test_lerneinheit.test_ergebnis_ohne_wiederholungen`, `test_system.test_fehler_werden_am_ende_wiederholt` | ✅ |

## Nicht-funktionale Anforderungen

| NFR | Prüfung | Automatisierter Test | Manuell |
|---|---|---|---|
| NFR-01 | Zeit zwischen Antwort und nächster Aufgabe unter 1 Sekunde | `test_system.test_antwortzeit_unter_einer_sekunde` | ✅ |
| NFR-02 | 2 Testpersonen legen ohne Anleitung ein Profil an und starten eine Lerneinheit, Zeit unter 3 Minuten | – | siehe Testbericht |
| NFR-03 | ungültige Eingaben in Menüs, bei Auswahlaufgaben und beim Profilnamen, Programm bricht nicht ab | `test_system.test_ungueltige_menuenummern_brechen_nicht_ab`, `test_system.test_ungueltige_nummer_bei_auswahlaufgabe`, `test_system.test_leere_und_doppelte_namen_werden_abgelehnt` | ✅ |
| NFR-04 | Programm während einer Lerneinheit beenden (Strg+C), neu starten | `test_daten.test_keine_temporaeren_dateien_und_gueltiges_json`, `test_system.test_abbruch_waehrend_lerneinheit` | ✅ |
| NFR-05 | keine Netzwerkmodule, nur Profilname gespeichert | `test_codepruefung.test_keine_netzwerkzugriffe` | Code-Review ✅ |
| NFR-06 | Installation laut README in 3 Schritten, Windows und macOS | `test_codepruefung.test_nur_standardbibliothek` | Windows: ✅/ macOS: ✅|
| NFR-07 | Umlaute und Kyrillisch eingeben und anzeigen | `test_integration.test_profildatei_mit_umlauten_und_kyrillisch`, `test_system.test_russisch_mit_kyrillischen_zeichen` | Windows: ✅/ macOS: ✅|
| NFR-08 | Überdeckung der Kernlogik ≥ 80 %, Ruff 0 Verstöße | coverage, `ruff check .` | ✅ |
| NFR-09 | kein print/input in Logik und Daten | `test_codepruefung.test_kein_print_und_input_ausserhalb_der_ui` | ✅ |
