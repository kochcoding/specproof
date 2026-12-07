## MODIFIED Requirements

### Requirement: Vermerk als Hinweis in der Matrix
`req~mutation-in-matrix~2`

Verbindlichkeit: MUST

Liegt eine Vermerkdatei vor, dann zeigt die Nachweismatrix je Anforderung in der Spalte Mutation die Zahl der erkannten von den gültigen Mutanten, Zuordnung und Datum des Laufs und höchstens fünf nicht erkannte Mutanten mit Datei, Zeile, Beschreibung und Grund samt der Zahl der übrigen, oder „nicht untersucht“, wenn keine ihrer Stellen untersucht ist; das Ergebnis der Anforderung bleibt unberührt.

Needs: impl, utest

#### Scenario: Überlebender Mutant
- **WHEN** bei einer erfüllten Anforderung ein Mutant überlebt hat
- **THEN** bleibt sie erfüllt, und die Spalte Mutation nennt den Mutanten mit Datei, Zeile und „überlebt“

#### Scenario: Viele nicht erkannte Mutanten
- **WHEN** der Vermerk zu einer Anforderung 208 nicht erkannte Mutanten nennt, drei davon „von keinem Test erreicht“
- **THEN** nennt die Spalte Mutation fünf: zuerst die drei von keinem Test erreichten, dann zwei überlebende, jeweils nach Datei und Zeile, und dahinter „… und 203 weitere nicht erkannt, vollständig in nachweise/mutation.json“

#### Scenario: Anforderung ohne Untersuchung
- **WHEN** keine Umsetzungsstelle einer Anforderung in einer untersuchten Datei liegt
- **THEN** steht in der Spalte Mutation „nicht untersucht“

#### Scenario: Ohne Vermerkdatei
- **WHEN** das Projekt keine Vermerkdatei hat
- **THEN** bleibt die Spalte Mutation bei allen Anforderungen leer
