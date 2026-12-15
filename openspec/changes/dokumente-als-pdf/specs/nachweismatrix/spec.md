## MODIFIED Requirements

### Requirement: Jede Matrix nennt ihren Stand
`req~MAT-0005~3`

Verbindlichkeit: MUST

Der Generator versieht jede Nachweismatrix mit dem Namen der Baseline, dem geprüften Commit mit seinen Tags und dem Erstellungszeitpunkt und kennzeichnet sie als „Entwurf – nicht abnahmefähig“, wenn das Arbeitsverzeichnis nicht committete Änderungen enthält.

Needs: impl, utest

#### Scenario: Sauberer Stand
- **WHEN** die Matrix auf einem Commit ohne nicht committete Änderungen erzeugt wird
- **THEN** nennt ihre erste Seite Baseline, Commit und Zeitpunkt ohne Entwurfsvermerk

#### Scenario: Tag am Commit
- **WHEN** der geprüfte Commit den Tag `v1.0.0` trägt
- **THEN** nennt die Matrix ihn neben dem Commit, und ohne Tag steht dort keiner

#### Scenario: Nicht committete Änderungen
- **WHEN** das Arbeitsverzeichnis geänderte Dateien enthält
- **THEN** trägt die Matrix gut sichtbar den Vermerk „Entwurf – nicht abnahmefähig“

### Requirement: Ausgabe als PDF und CSV
`req~MAT-0006~5`

Verbindlichkeit: MUST

Der Generator gibt die Nachweismatrix als PDF im Querformat und als CSV aus, mit je einer Zeile pro Anforderung und den Spalten Kennung, Revision, Titel, Methode, Beleg, geprüfte Version, Datum, Ergebnis, Verbindlichkeit, Verlauf, Mutation und Bereich; die Zusammenfassung zählt die Anforderungen je Ergebnis: erfüllt, nicht erfüllt, nicht geprüft, begründet nicht umgesetzt und optional.

Needs: impl, utest

#### Scenario: Beide Formate
- **WHEN** der Generator mit einem Ausgabeordner aufgerufen wird
- **THEN** liegen dort `nachweismatrix.pdf` und `nachweismatrix.csv` mit denselben Anforderungen in derselben Reihenfolge

#### Scenario: Bisherige Spalten bleiben vorn
- **WHEN** ein Programm die CSV einer früheren Version nach Spaltenposition liest
- **THEN** stehen die Spalten Kennung bis Mutation an derselben Stelle wie zuvor, und Bereich folgt dahinter

#### Scenario: Bereich aus der Legende
- **WHEN** die Legende `SEC = "Security"` enthält und eine Anforderung den Kurznamen `SEC-0001` trägt
- **THEN** nennen PDF und CSV bei dieser Anforderung den Bereich „Security“

#### Scenario: Ohne Legende
- **WHEN** `nachweis.toml` keinen Abschnitt `[kuerzel]` hat
- **THEN** ist die Spalte Bereich in der CSV leer, und die PDF hat keine Spalte Bereich

#### Scenario: Zusammenfassung
- **WHEN** die Matrix erzeugt ist
- **THEN** nennt sie oben die Anzahl der Anforderungen je Ergebnis, auch „begründet nicht umgesetzt“ und „optional“

#### Scenario: Kennung in der PDF
- **WHEN** die PDF eine Anforderung zeigt
- **THEN** stehen Kennung und Revision in einer Spalte als „SAF-0001 Rev. 1“, und die CSV behält beide Spalten

#### Scenario: Lange Zeilen
- **WHEN** eine Anforderung zwölf Belege und fünf nicht erkannte Mutanten hat
- **THEN** bricht ihre Zeile in der PDF um, ohne Text abzuschneiden, und die Spaltenköpfe stehen auf jeder Seite

## RENAMED Requirements

- FROM: `### Requirement: Ausgabe als HTML und CSV`
- TO: `### Requirement: Ausgabe als PDF und CSV`
