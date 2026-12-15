## ADDED Requirements

### Requirement: Legende der Bereichskürzel
`req~kuerzel-legende~1`

Verbindlichkeit: MUST

Steht in `nachweis.toml` der Abschnitt `[kuerzel]`, ordnet jede seiner Zeilen einem Kürzel aus genau drei Großbuchstaben einen Bereich zu, und die Prüfung meldet jeden Eintrag mit einem anders geformten Kürzel oder ohne Bereich sowie einen Abschnitt ohne Eintrag.

Needs: impl, utest

#### Scenario: Gültige Legende
- **WHEN** der Abschnitt `[kuerzel]` die Zeilen `SEC = "Security"` und `SAF = "Safety"` enthält
- **THEN** meldet die Prüfung zur Legende keinen Befund

#### Scenario: Kürzel anders geformt
- **WHEN** die Legende das Kürzel `SECU` oder `sec` enthält
- **THEN** meldet die Prüfung einen Befund, der das Kürzel und die Form aus drei Großbuchstaben nennt

#### Scenario: Bereich fehlt
- **WHEN** ein Kürzel als Wert einen leeren Text oder keinen Text hat
- **THEN** meldet die Prüfung einen Befund mit dem Kürzel

#### Scenario: Legende ohne Eintrag
- **WHEN** `nachweis.toml` den Abschnitt `[kuerzel]` ohne eine Zeile darunter enthält
- **THEN** meldet die Prüfung einen Befund

### Requirement: Kennungen folgen der Legende
`req~kuerzel-format~1`

Verbindlichkeit: MUST

Hat `nachweis.toml` eine Legende der Bereichskürzel, meldet die Prüfung jede Anforderung, deren Kurzname nicht aus einem Kürzel der Legende, einem Bindestrich und einer vierstelligen Nummer von `0001` bis `9999` besteht; ohne Legende prüft sie das Format der Kurznamen nicht.

Needs: impl, utest

#### Scenario: Passende Kennung
- **WHEN** die Legende das Kürzel `SEC` enthält und eine Anforderung den Kurznamen `SEC-0001` trägt
- **THEN** meldet die Prüfung zu dieser Kennung keinen Befund

#### Scenario: Kürzel nicht in der Legende
- **WHEN** eine Anforderung den Kurznamen `XYZ-0001` trägt und `XYZ` nicht in der Legende steht
- **THEN** meldet die Prüfung einen Befund mit Datei, Zeile, Kennung und den Kürzeln der Legende

#### Scenario: Sprechender Kurzname neben der Legende
- **WHEN** die Legende besteht und eine Anforderung den Kurznamen `alarm` trägt
- **THEN** meldet die Prüfung einen Befund, der das erwartete Format `<KÜRZEL>-<NNNN>` nennt

#### Scenario: Nummer anders geformt
- **WHEN** eine Anforderung den Kurznamen `SEC-1` oder `SEC-0000` trägt
- **THEN** meldet die Prüfung einen Befund

#### Scenario: Ohne Legende
- **WHEN** `nachweis.toml` keinen Abschnitt `[kuerzel]` hat
- **THEN** meldet die Prüfung weder zum Kurznamen `alarm` noch zu `SEC-0001` einen Befund über das Format

### Requirement: Nächste freie Kennung
`req~kuerzel-naechste~1`

Verbindlichkeit: MUST

Der Befehl `python -m nachweis kennung <KÜRZEL>` gibt die Kennung mit Revision 1 und der Nummer aus, die um eins über der höchsten Nummer dieses Kürzels in den Spezifikationen und in den Änderungsvorschlägen einschließlich der archivierten liegt, und endet mit 2, wenn es keine Legende gibt oder das Kürzel nicht darin steht.

Needs: impl, utest

#### Scenario: Nummer aus dem Archiv zählt
- **WHEN** `SEC-0001` in den Spezifikationen vorkommt und `SEC-0003` nur in einem archivierten Änderungsvorschlag
- **THEN** gibt der Befehl die Kennung mit dem Kurznamen `SEC-0004` und der Revision 1 aus und endet mit 0

#### Scenario: Erste Kennung eines Kürzels
- **WHEN** die Legende das Kürzel `SAF` enthält und noch kein Kurzname mit diesem Kürzel vorkommt
- **THEN** gibt der Befehl die Kennung mit dem Kurznamen `SAF-0001` und der Revision 1 aus

#### Scenario: Kürzel nicht in der Legende
- **WHEN** das angegebene Kürzel nicht in der Legende steht
- **THEN** endet der Befehl mit 2, und die Meldung nennt die Kürzel der Legende

#### Scenario: Ohne Legende
- **WHEN** `nachweis.toml` keinen Abschnitt `[kuerzel]` hat
- **THEN** endet der Befehl mit 2, und die Meldung nennt den Abschnitt `[kuerzel]`
