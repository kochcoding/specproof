## MODIFIED Requirements

### Requirement: Ausgabe als PDF und CSV
`req~MAT-0006~6`

Verbindlichkeit: MUST

Der Generator gibt die Nachweismatrix als PDF im Querformat und als CSV aus, mit je einer Zeile pro Anforderung und den Spalten Kennung, Revision, Titel, Methode, Beleg, geprüfte Version, Datum, Ergebnis, Verbindlichkeit, Verlauf, Mutation, Bereich und Kundenkennung; die Zusammenfassung zählt die Anforderungen je Ergebnis: erfüllt, nicht erfüllt, nicht geprüft, begründet nicht umgesetzt und optional.

Needs: impl, utest

#### Scenario: Beide Formate
- **WHEN** der Generator mit einem Ausgabeordner aufgerufen wird
- **THEN** liegen dort `nachweismatrix.pdf` und `nachweismatrix.csv` mit denselben Anforderungen in derselben Reihenfolge

#### Scenario: Bisherige Spalten bleiben vorn
- **WHEN** ein Programm die CSV einer früheren Version nach Spaltenposition liest
- **THEN** stehen die Spalten Kennung bis Bereich an derselben Stelle wie zuvor, und Kundenkennung folgt dahinter

#### Scenario: Bereich aus der Legende
- **WHEN** die Legende `SEC = "Security"` enthält und eine Anforderung den Kurznamen `SEC-0001` trägt
- **THEN** nennen PDF und CSV bei dieser Anforderung den Bereich „Security“

#### Scenario: Ohne Legende
- **WHEN** `nachweis.toml` keinen Abschnitt `[kuerzel]` hat
- **THEN** ist die Spalte Bereich in der CSV leer, und die PDF hat keine Spalte Bereich

#### Scenario: Kundenkennung
- **WHEN** eine Anforderung die Zeile `Kundenkennung: LH-017, LH-018` trägt
- **THEN** steht in ihrer Zeile der CSV in der Spalte Kundenkennung „LH-017, LH-018“

#### Scenario: Ohne Kundenkennungen
- **WHEN** keine Anforderung eine Zeile `Kundenkennung:` trägt
- **THEN** ist die Spalte Kundenkennung in der CSV leer, und die PDF hat keine Spalte Kundenkennung

#### Scenario: Zusammenfassung
- **WHEN** die Matrix erzeugt ist
- **THEN** nennt sie oben die Anzahl der Anforderungen je Ergebnis, auch „begründet nicht umgesetzt“ und „optional“

#### Scenario: Kennung in der PDF
- **WHEN** die PDF eine Anforderung zeigt
- **THEN** stehen Kennung und Revision in einer Spalte als „SAF-0001 Rev. 1“, und die CSV behält beide Spalten

#### Scenario: Lange Zeilen
- **WHEN** eine Anforderung zwölf Belege und fünf nicht erkannte Mutanten hat
- **THEN** bricht ihre Zeile in der PDF um, ohne Text abzuschneiden, und die Spaltenköpfe stehen auf jeder Seite
