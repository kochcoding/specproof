## ADDED Requirements

### Requirement: Arbeitskopien von Mutationswerkzeugen zählen nicht
`req~arbeitskopien-ausgenommen~1`

Verbindlichkeit: MUST

Der Generator lässt Testergebnisse außer Betracht, deren Gruppe mit `.stryker-tmp/`, `mutants/` oder `mutants.` beginnt, und nennt ihre Zahl in der Konsole.

Needs: impl, utest

#### Scenario: Liegengebliebene Arbeitskopie von StrykerJS
- **WHEN** das Testergebnis neben der Gruppe `test/klima.test.js` dieselben Tests unter der Gruppe `.stryker-tmp/sandbox-A95eZ4/test/klima.test.js` enthält
- **THEN** zählen nur die Tests unter `test/klima.test.js`, und die Konsole nennt die Zahl der übergangenen Testergebnisse

#### Scenario: Mitgesammelte Kopie von mutmut
- **WHEN** das Testergebnis einen Test unter der Gruppe `tests.test_logger` und denselben Test unter `mutants.tests.test_logger` enthält
- **THEN** ist ein Verweis auf den Testnamen nicht mehrdeutig und zählt das Ergebnis aus `tests.test_logger`

## MODIFIED Requirements

### Requirement: Ausgabe als HTML und CSV
`req~matrix-ausgabe~3`

Verbindlichkeit: MUST

Der Generator gibt die Nachweismatrix als druckfertiges HTML und als CSV aus, mit je einer Zeile pro Anforderung und den Spalten Kennung, Revision, Titel, Methode, Beleg, geprüfte Version, Datum, Ergebnis, Verbindlichkeit, Verlauf und Mutation; die Zusammenfassung zählt die Anforderungen je Ergebnis: erfüllt, nicht erfüllt, nicht geprüft, begründet nicht umgesetzt und optional.

Needs: impl, utest

#### Scenario: Beide Formate
- **WHEN** der Generator mit einem Ausgabeordner aufgerufen wird
- **THEN** liegen dort eine HTML- und eine CSV-Datei mit denselben Zeilen

#### Scenario: Bisherige Spalten bleiben vorn
- **WHEN** ein Programm die CSV einer früheren Version nach Spaltenposition liest
- **THEN** stehen die Spalten Kennung bis Verlauf an derselben Stelle wie zuvor, und Mutation folgt dahinter

#### Scenario: Zusammenfassung
- **WHEN** die Matrix erzeugt ist
- **THEN** nennt sie oben die Anzahl der Anforderungen je Ergebnis, auch „begründet nicht umgesetzt“ und „optional“
