# Testbericht

Stand: 16.12.2026, Version v1.0

Testumgebung: Windows 11, Python 3.15.3; macOS 27.2.1, Python 3.15.3

## 1. Was wurde getestet

Getestet wurde nach dem Testkonzept (`testkonzept.md`) auf vier Stufen:

| Teststufe | Datei(en) | Anzahl Tests |
|---|---|---|
| Unit / Komponente | `test_modelle.py`, `test_aufgaben.py`, `test_profilverwaltung.py`, `test_lerneinheit.py`, `test_lernfortschritt.py`, `test_daten.py` | 42 |
| Integration | `test_integration.py` | 4 |
| System | `test_system.py` | 15 |
| Code-Prüfung | `test_codepruefung.py` | 4 |
| **Summe automatisiert** | | **65** |
| Abnahme (manuell) | `akzeptanztests.md` | 34 Akzeptanzkriterien, 9 NFR |

## 2. Ergebnisse der automatisierten Tests

```
python -m unittest discover -s tests -t .
Ran 65 tests ... OK
```

| Prüfung | Ergebnis |
|---|---|
| Tests | 65 von 65 bestanden |
| Ruff (`ruff check .`) | 0 Verstöße |
| Anweisungs- und Zweigüberdeckung gesamt | 97 % |
| Überdeckung der Kernlogik (`logik/`) | 99–100 % je Datei (NFR-08 verlangt 80 %) |

Überdeckung je Datei (`python -m coverage report`, mit `--branch`):

| Datei | Überdeckung | Nicht erreicht |
|---|---|---|
| `logik/aufgaben.py` | 100 % | – |
| `logik/lerneinheit.py` | 99 % | ein Zweig in `ergebnis()`: Aufruf ohne vorher gestartete Lerneinheit (kommt im Programm nicht vor) |
| `logik/lernfortschritt.py` | 100 % | – |
| `logik/modelle.py` | 100 % | – |
| `logik/profilverwaltung.py` | 100 % | – |
| `praesentation/konsole.py` | 100 % | – |
| `daten/json_wortschatz.py` | 100 % | – |
| `daten/json_profilspeicher.py` | 85 % | Fehlerfall beim atomaren Schreiben (temporäre Datei wird gelöscht) und Sonderfälle bei fehlender Profildatei |
| `__main__.py` | 70 % | Funktion `main()`; wird im Systemtest nachgebaut, da sie den echten Ordner im Home-Verzeichnis benutzt |

## 3. Ergebnisse der manuellen Tests

### 3.1 Akzeptanztests

Durchgeführt am 15.12.2026 auf Windows 11. Ergebnisse je Kriterium stehen in `akzeptanztests.md`, Spalte "Manuell".

| | Anzahl |
|---|---|
| bestanden | 30 |
| nicht bestanden | 0 |
| nur automatisiert geprüft | 4 (AK-12.1 bis AK-12.4) |

### 3.2 Usability-Test (NFR-02)

Aufgabe für die Testpersonen ohne weitere Erklärung: "Starte das Programm, lege ein Profil an und starte eine Lerneinheit." Die Zeit wurde vom Start des Programms bis zur ersten Aufgabe gemessen.

| Testperson | Vorkenntnisse | Zeit | Unter 3 Minuten? | Beobachtungen |
|---|---|---|---|---|
| TP-1 | lernt weder Deutsch noch Englisch; Windows, Installation selbst über git | nicht gemessen, nach Einschätzung deutlich unter 3 Minuten | nicht aussagekräftig | Ich habe bei einigen Wörtern und bei der Bedienung geholfen, deshalb war der Test nicht "ohne Anleitung". Profil anlegen und Lerneinheit funktionierten ohne Fehler. Die Testperson wollte eine Lerneinheit vorzeitig verlassen, das geht nur mit Strg+C (siehe B-02). |
| TP-2 | kann Deutsch und Englisch, gute Computerkenntnisse; Windows | 00:32 | ja | Ohne Hilfe bedient. Die Bedienung über Nummern war am Anfang ungewohnt. Das Verlassen einer Lerneinheit war unbequem (siehe B-02). Wunsch: bei Auswahlaufgaben auch das Wort eintippen können, nicht nur die Nummer (siehe B-04). |

### 3.3 Installation und Zeichen (NFR-06, NFR-07)

| System | Installation laut README (3 Schritte) | Umlaute eingeben/anzeigen | Kyrillisch eingeben/anzeigen |
|---|---|---|---|
| Windows 11 | ✅ | ✅ | ✅ |
| macOS | ✅ | ✅ | ✅ |

### 3.4 Weitere Beobachtungen

| Nr. | Beobachtung | Bewertung |
|---|---|---|
| B-01 | Beim Anlegen eines neuen Profils ("Neues Profil") gibt es keinen Weg zurück zur Profilauswahl. Das Programm fragt so lange nach einem Namen, bis ein gültiger Name eingegeben oder das Programm mit Strg+C beendet wird. | kein Fehler, die Anforderungen REQ-01 bis REQ-03 sind erfüllt; mögliche Verbesserung für eine spätere Version |
| B-02 | Eine laufende Lerneinheit kann nicht vorzeitig verlassen werden, nur über Strg+C, wodurch das ganze Programm beendet wird. Gefunden im Usability-Test (TP-1). | kein Fehler gegenüber den Anforderungen, aber ein Usability-Problem; mögliche Verbesserung für eine spätere Version |
| B-03 | Auf macOS war zuerst nur das vorinstallierte Python 3.9 vorhanden. Mit `python3 -m vokabeltrainer` brach das Programm mit einer Python-Fehlermeldung (Traceback) ab, weil Python 3.12 oder neuer nötig ist. Nach der Installation von Python 3.15.3 lief das Programm. | kein Fehler, die Voraussetzung steht im README (RB-02); eine verständliche Meldung bei zu alter Python-Version wäre benutzerfreundlicher |
| B-04 | Bei Auswahlaufgaben kann nur die Nummer des Vorschlags eingegeben werden. Eine Testperson (TP-2) wünschte sich, auch das Wort selbst eintippen zu können. | kein Fehler, REQ-21 verlangt die Eingabe der Nummer; Verbesserungswunsch für eine spätere Version |

## 4. Gefundene Fehler

Alle Fehler werden als GitHub Issues verfolgt.

| Issue | Fehler | Gefunden durch | Status |
|---|---|---|---|
| #22 | Die Vorschläge einer Auswahlaufgabe waren trotz festem Zufallswert bei jedem Programmlauf anders. Ursache: Die falschen Vorschläge wurden aus einer Menge (`set`) gebildet, deren Reihenfolge in Python bei jedem Start anders ist. Dadurch waren Testläufe nicht reproduzierbar. | beim Schreiben der Systemtests | behoben, Regressionstest `test_lerneinheit.test_vorschlaege_mit_fester_saat_reproduzierbar` |

## 5. Bewertung

Die Endkriterien aus dem Testkonzept sind erfüllt:

- Alle 65 automatisierten Tests laufen durch, Ruff meldet 0 Verstöße.
- Die Überdeckung der Kernlogik liegt bei 99–100 % und damit über den 80 % aus NFR-08.
- Alle 34 Akzeptanzkriterien sind geprüft: 30 automatisiert und manuell, 4 nur automatisiert (AK-12.1 bis AK-12.4).
- Der einzige gefundene Fehler (#22) ist behoben und durch einen Regressionstest abgesichert.
- Das Programm läuft auf Windows 11 und macOS mit Python 3.15.3.

NFR-02 ist mit TP-2 erfüllt (32 Sekunden ohne Hilfe). Der Test mit TP-1 ist nicht aussagekräftig, weil ich geholfen habe. Für eine sichere Aussage wären mehr Testpersonen nötig.

Offen sind nur Verbesserungen der Bedienung, die keine Anforderung verletzen: B-01 und B-02 (fehlender Weg zurück bzw. aus der Lerneinheit heraus), B-03 (verständliche Meldung bei zu alter Python-Version) und B-04 (Wort statt Nummer bei Auswahlaufgaben). B-02 wurde in beiden Usability-Tests genannt und ist deshalb die wichtigste Verbesserung. Die Auswirkungen dieser Änderung sind in `docs/change-request.md` analysiert.
