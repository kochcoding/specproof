# nachweiskette Specification

## Purpose

Die Prüfung `python -m nachweis pruefen` stellt sicher, dass jede Anforderung eine eindeutige
OpenFastTrace-Kennung trägt, dass OpenFastTrace alle Anforderungen tatsächlich einliest und dass
jede Lücke in der Kette Anforderung → Umsetzung → Test den Lauf scheitern lässt.

## Requirements

### Requirement: Jede Anforderung trägt genau eine Kennung
Die Prüfung SHALL jede Anforderung in den Spezifikationen melden, die keine oder mehr als eine OpenFastTrace-Kennung trägt.

`req~kennung-pflicht~1`

Needs: impl, utest

#### Scenario: Anforderung ohne Kennung
- **WHEN** ein Requirement-Block keine Kennung in Backticks enthält
- **THEN** meldet die Prüfung einen Befund mit Datei, Zeile und Titel der Anforderung

#### Scenario: Anforderung mit zwei Kennungen
- **WHEN** ein Requirement-Block zwei Kennungen enthält
- **THEN** meldet die Prüfung einen Befund, der beide Kennungen nennt

### Requirement: Kennungen sind eindeutig
Die Prüfung SHALL eine Kennung melden, die ohne Revision bei mehr als einer Anforderung vorkommt.

`req~kennung-eindeutig~1`

Needs: impl, utest

#### Scenario: Doppelt vergebene Kennung
- **WHEN** zwei Anforderungen dieselbe Kennung tragen, auch mit unterschiedlicher Revision
- **THEN** meldet die Prüfung die Kennung mit allen Fundstellen

### Requirement: Jede Anforderung nennt ihre Nachweisarten
Die Prüfung SHALL jede Anforderung melden, die keine `Needs:`-Zeile hat.

`req~needs-pflicht~1`

Needs: impl, utest

#### Scenario: Needs-Zeile fehlt
- **WHEN** ein Requirement-Block keine Zeile `Needs:` enthält
- **THEN** meldet die Prüfung einen Befund

### Requirement: OpenFastTrace in fester Version und mit geprüfter Prüfsumme
Das Werkzeug SHALL OpenFastTrace in der im Code festgelegten Version laden und das Archiv verwerfen, wenn seine SHA-256-Prüfsumme nicht der festgelegten entspricht.

`req~oft-fest~1`

Needs: impl, utest

#### Scenario: Archiv mit falscher Prüfsumme
- **WHEN** das geladene Archiv eine andere Prüfsumme hat als festgelegt
- **THEN** bricht das Werkzeug ab, ohne das Programm zu entpacken

#### Scenario: Archiv mit richtiger Prüfsumme
- **WHEN** die Prüfsumme stimmt
- **THEN** wird das Programm entpackt und ausführbar abgelegt

### Requirement: OpenFastTrace liest alle Anforderungen
Die Prüfung SHALL fehlschlagen, wenn OpenFastTrace eine Anforderung aus den Spezifikationen nicht einliest oder eine Kennung einliest, die in keinem Requirement-Block steht.

`req~vollstaendig-gelesen~1`

Needs: impl, utest

#### Scenario: Anforderung still verloren
- **WHEN** eine Kennung in einer Spezifikation steht, OpenFastTrace sie aber nicht meldet
- **THEN** nennt die Prüfung diese Kennung als nicht eingelesen

#### Scenario: Kennung außerhalb eines Requirement-Blocks
- **WHEN** OpenFastTrace aus einer Spezifikation eine Kennung einliest, die zu keiner Anforderung gehört
- **THEN** meldet die Prüfung diese Kennung

### Requirement: Eine Lücke lässt die Prüfung scheitern
Die Prüfung SHALL mit einem Fehler enden, wenn OpenFastTrace eine Lücke in der Nachweiskette meldet, und SHALL abbrechen, wenn OpenFastTrace kein Ergebnis liefert.

`req~luecke-bricht-ab~1`

Needs: impl, utest

#### Scenario: Fehlender Nachweis
- **WHEN** OpenFastTrace „not ok“ meldet
- **THEN** endet die Prüfung mit Befunden und zeigt den Bericht von OpenFastTrace

#### Scenario: Kein Ergebnis
- **WHEN** die Ausgabe von OpenFastTrace keine Zusammenfassung enthält
- **THEN** bricht die Prüfung mit einem Werkzeugfehler ab
