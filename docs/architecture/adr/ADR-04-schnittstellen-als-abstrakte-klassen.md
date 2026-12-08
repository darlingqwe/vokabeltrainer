# ADR-04: Schnittstellen zwischen den Schichten als abstrakte Klassen

## Kontext
- Die Schichten sollen nur über definierte Schnittstellen kommunizieren (ADR-01).
- Die Geschäftslogik soll in Unit-Tests ohne echte Dateien geprüft werden können (NFR-08).
- Python kennt keine Interfaces wie Java. Schnittstellen werden mit abstrakten Basisklassen (Modul `abc`) beschrieben.
- Betrachtete Alternativen: direkte Nutzung konkreter Klassen, abstrakte Basisklassen.

## Entscheidung
Für die Schnittstellen zwischen Geschäftslogik und Datenzugriff (IProfilSpeicher, ILernstandSpeicher, IWortschatz) werden abstrakte Basisklassen definiert. Die Komponenten der Geschäftslogik erhalten ihre Speicher-Objekte beim Erzeugen übergeben, statt sie selbst zu erstellen. Für Tests werden einfache Testimplementierungen mit Daten im Speicher verwendet.

Begründung: lose Kopplung zwischen den Schichten. Die Logik hängt nur von der Schnittstelle ab und ist dadurch isoliert testbar.

## Status
Akzeptiert

## Konsequenzen
+ Unit-Tests der Geschäftslogik laufen schnell und ohne Dateien (NFR-08).
+ Die Speicherung kann ausgetauscht werden (z. B. JSON durch SQLite), ohne die Geschäftslogik zu ändern.
- Zusätzliche Klassen für Schnittstellen und Testimplementierungen.
- Das Zusammensetzen der Objekte (wer erzeugt wen) muss an einer Stelle beim Programmstart erfolgen.
