## MODIFIED Requirements

### Requirement: Jede Anforderung trägt genau eine Kennung
`req~kennung-pflicht~1`

Verbindlichkeit: MUST

Die Prüfung meldet jede Anforderung in den Spezifikationen, die keine oder mehr als eine OpenFastTrace-Kennung trägt.

Needs: impl, utest

#### Scenario: Anforderung ohne Kennung
- **WHEN** ein Requirement-Block keine Kennung in Backticks enthält
- **THEN** meldet die Prüfung einen Befund mit Datei, Zeile und Titel der Anforderung

#### Scenario: Anforderung mit zwei Kennungen
- **WHEN** ein Requirement-Block zwei Kennungen enthält
- **THEN** meldet die Prüfung einen Befund, der beide Kennungen nennt

### Requirement: Kennungen sind eindeutig
`req~kennung-eindeutig~1`

Verbindlichkeit: MUST

Die Prüfung meldet eine Kennung, die ohne Revision bei mehr als einer Anforderung vorkommt.

Needs: impl, utest

#### Scenario: Doppelt vergebene Kennung
- **WHEN** zwei Anforderungen dieselbe Kennung tragen, auch mit unterschiedlicher Revision
- **THEN** meldet die Prüfung die Kennung mit allen Fundstellen

### Requirement: Jede Anforderung nennt ihre Nachweisarten
`req~needs-pflicht~1`

Verbindlichkeit: MUST

Die Prüfung meldet jede Anforderung, die keine `Needs:`-Zeile hat.

Needs: impl, utest

#### Scenario: Needs-Zeile fehlt
- **WHEN** ein Requirement-Block keine Zeile `Needs:` enthält
- **THEN** meldet die Prüfung einen Befund

### Requirement: OpenFastTrace in fester Version und mit geprüfter Prüfsumme
`req~oft-fest~1`

Verbindlichkeit: MUST

Das Werkzeug lädt OpenFastTrace in der im Code festgelegten Version und verwirft das Archiv, wenn seine SHA-256-Prüfsumme nicht der festgelegten entspricht.

Needs: impl, utest

#### Scenario: Archiv mit falscher Prüfsumme
- **WHEN** das geladene Archiv eine andere Prüfsumme hat als festgelegt
- **THEN** bricht das Werkzeug ab, ohne das Programm zu entpacken

#### Scenario: Archiv mit richtiger Prüfsumme
- **WHEN** die Prüfsumme stimmt
- **THEN** wird das Programm entpackt und ausführbar abgelegt

### Requirement: OpenFastTrace liest alle Anforderungen
`req~vollstaendig-gelesen~1`

Verbindlichkeit: MUST

Die Prüfung schlägt fehl, wenn OpenFastTrace eine Anforderung aus den Spezifikationen nicht einliest oder eine Kennung einliest, die in keinem Requirement-Block steht.

Needs: impl, utest

#### Scenario: Anforderung still verloren
- **WHEN** eine Kennung in einer Spezifikation steht, OpenFastTrace sie aber nicht meldet
- **THEN** nennt die Prüfung diese Kennung als nicht eingelesen

#### Scenario: Kennung außerhalb eines Requirement-Blocks
- **WHEN** OpenFastTrace aus einer Spezifikation eine Kennung einliest, die zu keiner Anforderung gehört
- **THEN** meldet die Prüfung diese Kennung
