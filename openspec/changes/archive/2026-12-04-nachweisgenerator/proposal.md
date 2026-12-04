# Proposal

## Why

Die Prüfung sagt heute nur, ob jede Anforderung mit Umsetzung und Test **verknüpft** ist. Einem Kunden genügt
das nicht: Er braucht den Beleg „Anforderung X, Test Y, bestanden am Datum Z mit Version V“ – auch für
Nachweise ohne automatischen Test (Inspektion, Messung). Kein untersuchtes Werkzeug liefert das ohne eigenen
Code (siehe `docs/adr/0001-basis-openspec-openfasttrace.md`), deshalb bauen wir den Nachweisgenerator selbst.

## What Changes

- Neuer Befehl `python -m nachweis matrix`, der eine **Nachweismatrix** erzeugt: je Anforderung Kennung,
  Revision, Titel, Methode, Beleg, geprüfte Version, Datum und Ergebnis.
- Automatische Belege kommen aus JUnit-XML (pytest, Unity/Ceedling, GoogleTest, Vitest und andere).
- Manuelle Belege (Inspektion, Messung, Demonstration) kommen aus Nachweisdatensätzen im Repository.
- Ein fehlendes Ergebnis gilt nie als bestanden. Ein Beleg zu einer alten Revision gilt als veraltet.
- Jede Matrix trägt Baseline, geprüften Commit und Erstellungszeitpunkt. Bei nicht committeten Änderungen
  ist sie als Entwurf gekennzeichnet.
- Ausgabe als druckfertiges HTML und als CSV (öffnet in Excel).

## Capabilities

### New Capabilities
- `nachweismatrix`: Erzeugt aus Anforderungen, Testergebnissen und manuellen Nachweisen die Nachweismatrix
  für einen benannten Stand.

### Modified Capabilities

## Impact

- Neuer Code im Paket `nachweis` (Lesen von JUnit-XML und Nachweisdatensätzen, Ausgabe HTML/CSV).
- Konvention: Tests tragen den Tag in der langen Form `[utest~<testname>~1->req~<kennung>~<rev>]`
  (in diesem Repository bereits so umgesetzt).
- Neues Verzeichnis `nachweise/` für manuelle Nachweisdatensätze.
- Keine neue Laufzeitabhängigkeit; die Datensätze sind TOML (Python-Standardbibliothek).
- Nicht Teil dieser Änderung: echtes PDF (vorerst „Drucken als PDF“ aus dem Browser), Vorlagen für
  Baseline-Freigabe, Änderungs- und Abnahmeprotokoll (eigener Änderungsvorschlag).
