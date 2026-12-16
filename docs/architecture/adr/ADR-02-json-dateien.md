# ADR-02: Speicherung in lokalen JSON-Dateien mit atomarem Schreiben

## Kontext
- Profile und Lernstand müssen dauerhaft gespeichert werden (REQ-07, REQ-08).
- Wird das Programm während einer Lerneinheit beendet, muss der zuvor gespeicherte Lernstand lesbar bleiben (NFR-04).
- Keine Netzwerkverbindung, nur lokale Daten (NFR-05), keine zusätzlichen Pakete (NFR-06, RB-02).
- Die Datenmenge ist klein: wenige Profile, je Profil der Lernstand einiger Hundert Wörter.
- Betrachtete Alternativen: SQLite-Datenbank (Standardbibliothek `sqlite3`), JSON-Dateien.

## Entscheidung
Profile und Lernstand werden in lokalen JSON-Dateien (UTF-8) im Benutzerverzeichnis gespeichert (`~/.vokabeltrainer/profile/`), eine Datei je Profil. Geschrieben wird atomar: Die Daten werden zuerst in eine temporäre Datei geschrieben, die anschließend die alte Datei ersetzt.

Begründung: Für die kleine Datenmenge genügt JSON. Die Dateien sind lesbar und leicht zu prüfen. Das atomare Ersetzen verhindert beschädigte Dateien bei einem Abbruch. SQLite wäre robuster bei großen Datenmengen, bringt hier aber zusätzlichen Aufwand (Schema, SQL) ohne Nutzen.

## Status
Akzeptiert

## Konsequenzen
+ Keine zusätzlichen Pakete. Läuft unter Windows und macOS (NFR-06).
+ Ein Abbruch hinterlässt keine halb geschriebene Datei (NFR-04).
+ Dateien sind für Tests und Fehlersuche direkt lesbar.
- Bei jedem Speichern wird die ganze Profildatei neu geschrieben. Bei großen Datenmengen wäre das langsam.
- Gleichzeitiger Zugriff mehrerer Programminstanzen auf dasselbe Profil wird nicht unterstützt.
