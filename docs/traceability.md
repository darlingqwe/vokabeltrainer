# Traceability-Matrix

Die Matrix verbindet jede Anforderung mit den Artefakten, die aus ihr entstanden sind (Pre- und Post-Traceability, Folien "Requirements Engineering", Folie 88):

Anforderung → User Story → Use Case → Komponente / ADR → Klasse → Datei → Test

## 0. Herkunft der Anforderungen (Pre-Traceability)

Alle User Stories stammen vom Stakeholder SH-01 (Lernende, `docs/requirements/stakeholder.md`). Die Ziele stehen in `docs/requirements/vision.md`.

| Ziel | Epic | User Stories | Anforderungen |
|---|---|---|---|
| Umfang, Z3 | EP-01 Profilverwaltung | US-01, US-02 | REQ-01 – REQ-08 |
| Umfang, Z0 | EP-02 Lerninhalte auswählen | US-03, US-04 | REQ-09 – REQ-13 |
| Z1 (Z1.1 – Z1.3) | EP-03 Abwechslungsreiche Aufgaben | US-05 – US-08 | REQ-14 – REQ-22 |
| Z2 | EP-04 Slang lernen | US-09 | REQ-23, REQ-24 |
| Z4 (Z4.1, Z4.2) | EP-05 Aus Fehlern lernen | US-10 – US-12 | REQ-25 – REQ-29 |
| Z3 (Z3.1, Z3.2) | EP-06 Lernfortschritt | US-13, US-14 | REQ-30 – REQ-33 |

Quellen der Spalten:
- User Story, Use Case: `docs/requirements/funktionale-anforderungen.md`
- Komponente: `docs/architecture/architektur.md`, Abschnitt 2
- ADR: `docs/architecture/adr/`
- Klasse: `docs/design/entwurf.md`, Abschnitt 1.4
- Datei: Pfade relativ zu `src/vokabeltrainer/`
- Test: `<Testdatei>.<Testmethode>` in `tests/`; der Docstring jedes Tests nennt die geprüften REQ, NFR und AK

## 1. Funktionale Anforderungen

| REQ | User Story | Use Case | Komponente | ADR | Klasse / Methode | Datei | Tests |
|---|---|---|---|---|---|---|---|
| REQ-01 | US-01 | UC-01 | Profilverwaltung | ADR-01 | Profilverwaltung.anlegen | `logik/profilverwaltung.py` | `test_daten.test_profile_speichern_und_laden`, `test_profilverwaltung.test_profil_anlegen`, `test_system.test_erster_start_legt_profil_an` |
| REQ-02 | US-01 | UC-01 | Profilverwaltung | ADR-01 | Profilverwaltung.anlegen, ProfilError | `logik/profilverwaltung.py` | `test_profilverwaltung.test_leerer_name_abgelehnt`, `test_system.test_leere_und_doppelte_namen_werden_abgelehnt` |
| REQ-03 | US-01 | UC-01 | Profilverwaltung | ADR-01 | Profilverwaltung.anlegen, ProfilError | `logik/profilverwaltung.py` | `test_profilverwaltung.test_doppelter_name_abgelehnt`, `test_profilverwaltung.test_doppelter_name_ohne_gross_klein`, `test_system.test_leere_und_doppelte_namen_werden_abgelehnt` |
| REQ-04 | US-02 | UC-02 | Konsolen-UI, Profilverwaltung | ADR-01 | KonsolenUI, Profilverwaltung.profile | `praesentation/konsole.py`, `logik/profilverwaltung.py` | `test_daten.test_profile_speichern_und_laden`, `test_system.test_profil_auswaehlen_nach_neustart` |
| REQ-05 | US-02 | UC-02 | Konsolen-UI, Profilverwaltung | ADR-01 | KonsolenUI | `praesentation/konsole.py` | `test_system.test_profil_auswaehlen_nach_neustart` |
| REQ-06 | US-01 | UC-02 | Konsolen-UI, Profilverwaltung | ADR-01 | KonsolenUI | `praesentation/konsole.py` | `test_system.test_erster_start_legt_profil_an` |
| REQ-07 | US-02 | UC-02 | Profilspeicher | ADR-02, ADR-04 | Lernstand, JsonProfilSpeicher | `logik/modelle.py`, `daten/json_profilspeicher.py` | `test_daten.test_lernstand_je_profil_und_richtung_getrennt`, `test_integration.test_lernstand_getrennt_nach_profil_und_richtung`, `test_system.test_profile_sind_getrennt` |
| REQ-08 | US-02 | UC-02, UC-04 | Lerneinheit, Profilspeicher | ADR-02 | Lerneinheit.ergebnis, JsonProfilSpeicher | `logik/lerneinheit.py`, `daten/json_profilspeicher.py` | `test_daten.test_profile_speichern_und_laden`, `test_daten.test_lernstand_nach_neustart_vorhanden`, `test_integration.test_lernstand_wird_gespeichert_und_wieder_geladen`, `test_lerneinheit.test_ergebnis_speichert_lernstand`, `test_system.test_lernstand_bleibt_nach_neustart_erhalten` |
| REQ-09 | US-03 | UC-03 | Konsolen-UI, Wortschatz | ADR-03 | Lernrichtung, KonsolenUI | `logik/modelle.py`, `praesentation/konsole.py` | `test_modelle.test_vier_lernrichtungen`, `test_system.test_russisch_mit_kyrillischen_zeichen` |
| REQ-10 | US-03 | UC-04 | Lerneinheit | – | Lerneinheit, Lernrichtung | `logik/lerneinheit.py`, `logik/modelle.py` | `test_lerneinheit.test_frage_und_loesung_je_lernrichtung`, `test_modelle.test_sprachpaar_und_ziel`, `test_system.test_russisch_mit_kyrillischen_zeichen` |
| REQ-11 | US-04 | UC-03 | Konsolen-UI, Wortschatz | ADR-03 | JsonWortschatz.themen, KonsolenUI | `daten/json_wortschatz.py`, `wortschatz/*/*.json`, `praesentation/konsole.py` | `test_daten.test_fuenf_themen_je_sprachpaar` |
| REQ-12 | US-04 | UC-04 | Lerneinheit | ADR-03 | Lerneinheit.starten | `logik/lerneinheit.py` | `test_lerneinheit.test_zehn_aufgaben_aus_dem_thema`, `test_system.test_alle_woerter_aus_dem_gewaehlten_thema` |
| REQ-13 | US-02, US-03, US-04 | UC-02, UC-03 | Konsolen-UI | ADR-01 | KonsolenUI | `praesentation/konsole.py` | `test_system.test_ungueltige_menuenummern_brechen_nicht_ab`, `test_system.test_ungueltige_nummer_bei_auswahlaufgabe` |
| REQ-14 | US-08 | UC-04 | Lerneinheit | – | Lerneinheit (ANZAHL_AUFGABEN) | `logik/lerneinheit.py` | `test_lerneinheit.test_zehn_aufgaben_aus_dem_thema`, `test_system.test_alles_richtig_ohne_wiederholung` |
| REQ-15 | US-08 | UC-04 | Lerneinheit | – | Lerneinheit, Aufgabentyp | `logik/lerneinheit.py`, `logik/modelle.py` | `test_lerneinheit.test_jeder_aufgabentyp_mindestens_einmal`, `test_system.test_alles_richtig_ohne_wiederholung` |
| REQ-16 | US-05, US-07 | UC-04 | Lerneinheit | – | Eintippaufgabe, normalisieren | `logik/aufgaben.py` | `test_aufgaben.test_richtige_antwort`, `test_aufgaben.test_gross_klein_und_leerzeichen_ignoriert` |
| REQ-17 | US-05 | UC-04 | Lerneinheit | – | Eintippaufgabe | `logik/aufgaben.py`, `wortschatz/*/*.json` | `test_aufgaben.test_ohne_oder_mit_falschem_artikel_falsch` |
| REQ-18 | US-05, US-06, US-07 | UC-04 | Konsolen-UI, Lerneinheit | – | Aufgabe.pruefen, KonsolenUI | `logik/aufgaben.py`, `praesentation/konsole.py` | `test_system.test_alles_richtig_ohne_wiederholung` |
| REQ-19 | US-05, US-06 | UC-04 | Konsolen-UI, Lerneinheit | – | Aufgabe.pruefen, KonsolenUI | `logik/aufgaben.py`, `praesentation/konsole.py` | `test_aufgaben.test_falsche_antwort`, `test_aufgaben.test_falsche_nummer`, `test_system.test_fehler_werden_am_ende_wiederholt` |
| REQ-20 | US-06 | UC-04 | Lerneinheit | – | Lerneinheit, Auswahlaufgabe | `logik/lerneinheit.py`, `logik/aufgaben.py` | `test_lerneinheit.test_auswahl_hat_vier_vorschlaege` |
| REQ-21 | US-06 | UC-04 | Konsolen-UI, Lerneinheit | – | Auswahlaufgabe, KonsolenUI | `logik/aufgaben.py`, `praesentation/konsole.py` | `test_aufgaben.test_richtige_nummer`, `test_system.test_ungueltige_nummer_bei_auswahlaufgabe` |
| REQ-22 | US-07 | UC-04 | Lerneinheit | – | Lerneinheit, Eintippaufgabe | `logik/lerneinheit.py`, `logik/aufgaben.py` | `test_aufgaben.test_gegenrichtung`, `test_lerneinheit.test_frage_und_loesung_je_lernrichtung` |
| REQ-23 | US-09 | UC-04 | Wortschatz | ADR-03 | Wort.slang, JsonWortschatz | `logik/modelle.py`, `daten/json_wortschatz.py`, `wortschatz/*/*.json` | `test_daten.test_inhalt_jedes_themas` |
| REQ-24 | US-09 | UC-04 | Konsolen-UI | – | KonsolenUI | `praesentation/konsole.py` | `test_system.test_slang_wird_gekennzeichnet` |
| REQ-25 | US-10 | UC-05 | Lerneinheit | – | Lerneinheit | `logik/lerneinheit.py` | `test_lerneinheit.test_fehler_am_ende_wiederholen`, `test_system.test_fehler_werden_am_ende_wiederholt` |
| REQ-26 | US-11 | UC-04 | Lerneinheit | – | Lerneinheit, WortStatus | `logik/lerneinheit.py`, `logik/modelle.py` | `test_integration.test_falsche_woerter_kommen_nach_neustart_zuerst`, `test_lerneinheit.test_zuletzt_falsche_zuerst` |
| REQ-27 | US-12 | UC-04 | Lerneinheit | – | WortStatus.ist_gelernt | `logik/modelle.py` | `test_modelle.test_nach_drei_richtigen_gelernt` |
| REQ-28 | US-12 | UC-04 | Lerneinheit | – | WortStatus | `logik/modelle.py` | `test_modelle.test_falsche_antwort_entfernt_gelernt` |
| REQ-29 | US-12 | UC-04 | Lerneinheit | – | Lerneinheit | `logik/lerneinheit.py` | `test_lerneinheit.test_gelernte_nicht_wenn_genug_offene`, `test_lerneinheit.test_gelernte_zum_auffuellen` |
| REQ-30 | US-13 | UC-06 | Lernfortschritt | – | Lernfortschritt, Fortschritt | `logik/lernfortschritt.py` | `test_lernfortschritt.test_gelernte_und_prozent`, `test_system.test_fortschritt_vor_und_nach_einer_lerneinheit` |
| REQ-31 | US-13 | UC-06 | Lernfortschritt | – | Lernfortschritt, Fortschritt | `logik/lernfortschritt.py` | `test_lernfortschritt.test_gelernte_und_prozent`, `test_system.test_fortschritt_vor_und_nach_einer_lerneinheit` |
| REQ-32 | US-13 | UC-06 | Lernfortschritt, Konsolen-UI | – | Fortschritt, KonsolenUI | `logik/lernfortschritt.py`, `praesentation/konsole.py` | `test_lernfortschritt.test_ohne_antworten`, `test_system.test_fortschritt_vor_und_nach_einer_lerneinheit` |
| REQ-33 | US-14 | UC-04 | Lerneinheit, Konsolen-UI | – | Lerneinheit.ergebnis, KonsolenUI | `logik/lerneinheit.py`, `praesentation/konsole.py` | `test_lerneinheit.test_ergebnis_ohne_wiederholungen`, `test_system.test_alles_richtig_ohne_wiederholung`, `test_system.test_fehler_werden_am_ende_wiederholt` |

Jede Anforderung REQ-01 bis REQ-33 ist mindestens einer Klasse und mindestens einem Test zugeordnet. Die Akzeptanzkriterien zu den User Stories und ihre Tests stehen in `docs/testing/akzeptanztests.md`.

## 2. Nicht-funktionale Anforderungen

| NFR | ADR | Umsetzung | Prüfung |
|---|---|---|---|
| NFR-01 | ADR-03 | `daten/json_wortschatz.py`, `logik/lerneinheit.py` (Wörter eines Themas werden einmal geladen) | `test_system.test_antwortzeit_unter_einer_sekunde` |
| NFR-02 | ADR-01 | `praesentation/konsole.py` (alle Menüs und Texte an einer Stelle) | Usability-Test, `docs/testing/testbericht.md` Abschnitt 3.2 |
| NFR-03 | ADR-01 | `praesentation/konsole.py` (`_nummer_eingeben`, Namenseingabe) | `test_system.test_leere_und_doppelte_namen_werden_abgelehnt`, `test_system.test_ungueltige_menuenummern_brechen_nicht_ab`, `test_system.test_ungueltige_nummer_bei_auswahlaufgabe` |
| NFR-04 | ADR-02 | `daten/json_profilspeicher.py` (`_schreibe_atomar`) | `test_daten.test_keine_temporaeren_dateien_und_gueltiges_json`, `test_system.test_abbruch_waehrend_lerneinheit` |
| NFR-05 | ADR-02, ADR-03 | `daten/` (nur lokale Dateien) | `test_codepruefung.test_keine_netzwerkzugriffe`, Code-Review |
| NFR-06 | ADR-02, ADR-03 | nur Standardbibliothek, `README.md` | `test_codepruefung.test_nur_standardbibliothek`, manuelle Installation auf Windows und macOS |
| NFR-07 | ADR-01, ADR-02 | `praesentation/konsole.py` (`_utf8_einstellen`), `daten/` (UTF-8) | `test_integration.test_profildatei_mit_umlauten_und_kyrillisch`, `test_system.test_russisch_mit_kyrillischen_zeichen` |
| NFR-08 | ADR-01, ADR-04 | `logik/schnittstellen.py`, `tests/fakes.py`, `pyproject.toml` (Ruff) | coverage, `ruff check .` |
| NFR-09 | ADR-01 | `praesentation/konsole.py` als einzige Datei mit `print` und `input` | `test_codepruefung.test_kein_print_und_input_ausserhalb_der_ui` |

## 3. Nutzung für eine Impact-Analyse

Bei einer Änderung wird die betroffene Anforderung in der Matrix gesucht. Die Zeile zeigt, welche Use Cases, Komponenten, Klassen, Dateien und Tests geprüft und eventuell angepasst werden müssen. Über die Spalte "Abhängig von" in `funktionale-anforderungen.md` findet man zusätzlich die Anforderungen, die von der geänderten Anforderung abhängen.

Ein durchgespieltes Beispiel steht in `docs/change-request.md`.
