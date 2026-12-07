# mutation Specification

## Purpose

Der Mutationsvermerk zeigt je Anforderung, wie gut ihre Tests Fehler im Code bemerken. Er liest das Ergebnis
eines Mutationswerkzeugs, das das Projekt selbst startet, ordnet die Mutanten über die Verweise im Code den
Anforderungen zu und legt das Ergebnis ohne mutierten Code als Vermerk im Repository ab. Die Nachweismatrix
zeigt ihn als Hinweis, solange er zum Stand passt; das Ergebnis einer Anforderung ändert er nie.

## Requirements

### Requirement: Mutationsberichte im offenen Format lesen
`req~mutation-bericht~1`

Verbindlichkeit: MUST

Der Befehl `python -m nachweis mutation` liest die Mutationsberichte, die als Argument oder unter `[mutation]` in `nachweis.toml` genannt sind, im offenen Berichtsformat für Mutationstests (`mutation-testing-report-schema`, Schemaversion 1.x).

Needs: impl, utest

#### Scenario: Bericht von StrykerJS
- **WHEN** ein Bericht von StrykerJS mit Schemaversion 1.0 vorliegt
- **THEN** liest der Befehl je Mutant Datei, Ort, Art der Änderung, Status und die Tests, die ihn erreichen und erkennen

#### Scenario: Bericht von Mull
- **WHEN** ein Bericht von Mull mit Schemaversion 1.7 ohne Angaben zu Tests vorliegt
- **THEN** liest der Befehl je Mutant Datei, Ort, Art der Änderung und Status

### Requirement: Unbrauchbarer Bericht wird abgelehnt
`req~mutation-bericht-abgelehnt~1`

Verbindlichkeit: MUST

Einen Bericht, der nicht lesbar ist, eine andere Hauptversion des Schemas nennt, bei einem Mutanten Ort oder Status nicht angibt oder einen Mutanten mit Status `Pending` enthält, lehnt der Befehl mit Datei und Grund ab; er endet dann mit einem Rückgabewert ungleich 0 und schreibt keinen Vermerk.

Needs: impl, utest

#### Scenario: Unvollständiger Bericht
- **WHEN** ein Mutant im Bericht den Status `Pending` hat
- **THEN** endet der Befehl mit einem Rückgabewert ungleich 0, nennt Datei und Mutant und schreibt keinen Vermerk

#### Scenario: Andere Hauptversion
- **WHEN** ein Bericht die Schemaversion 2.0 nennt
- **THEN** lehnt der Befehl ihn ab und nennt die unterstützte Hauptversion 1

### Requirement: Ergebnisse von mutmut lesen
`req~mutation-mutmut~1`

Verbindlichkeit: MUST

Der Befehl liest die Ergebnisse von mutmut 3.10 aus dessen Arbeitsordner (Vorgabe `mutants/`) mit denselben Angaben je Mutant wie aus einem Bericht im offenen Format, ohne Angaben zu den Tests; findet er dort nicht den Aufbau von mutmut 3.10, endet er mit einem Rückgabewert ungleich 0 und einer Meldung, die die unterstützte Version nennt.

Needs: impl, utest

#### Scenario: Ergebnisse eines Laufs
- **WHEN** mutmut für eine Funktion einen erkannten und einen überlebenden Mutanten ergeben hat
- **THEN** liest der Befehl beide mit Datei, Zeile, der geänderten Zeile vorher und nachher und den Status `Killed` und `Survived`

#### Scenario: Fremder Aufbau
- **WHEN** der Ordner die Ergebnisdateien von mutmut nicht im Aufbau der Version 3.10 enthält
- **THEN** endet der Befehl mit einem Rückgabewert ungleich 0, und die Meldung nennt mutmut 3.10

### Requirement: Pfade aus anderen Umgebungen
`req~mutation-pfade~1`

Verbindlichkeit: MUST

Einen Dateipfad aus einem Bericht, der nicht unter dem Projektordner liegt, ordnet der Befehl der Datei im Repository zu, deren Pfad mit dem längsten Endstück des Berichtspfads übereinstimmt; passt keine Datei oder passen mehrere gleich gut, lehnt er den Bericht ab und nennt den Pfad und die Kandidaten.

Needs: impl, utest

#### Scenario: Bericht aus einem Container
- **WHEN** ein Bericht die Datei `/work/src/regler.c` nennt und im Repository `src/regler.c` liegt
- **THEN** zählen die Mutanten dieser Datei zu `src/regler.c`

#### Scenario: Mehrdeutiger Pfad
- **WHEN** ein Bericht `/work/regler.c` nennt und im Repository `a/regler.c` und `b/regler.c` liegen
- **THEN** lehnt der Befehl den Bericht ab und nennt beide Kandidaten

### Requirement: Bericht passt zum Stand
`req~mutation-stand~1`

Verbindlichkeit: MUST

Enthält ein Bericht den Quelltext einer Datei und weicht dieser vom aktuellen Inhalt der Datei ab, wobei Zeilenenden nicht zählen, dann verwirft der Befehl die Mutanten dieser Datei und nennt die Datei; ihre Stellen gelten als nicht untersucht.

Needs: impl, utest

#### Scenario: Datei nach dem Lauf geändert
- **WHEN** eine Datei nach dem Lauf des Werkzeugs geändert wurde und der Bericht noch den alten Quelltext enthält
- **THEN** zählt keiner ihrer Mutanten, und die Ausgabe nennt die Datei

#### Scenario: Nur andere Zeilenenden
- **WHEN** der Bericht den Quelltext mit LF enthält und die Datei mit CRLF ausgecheckt ist
- **THEN** zählen die Mutanten der Datei

### Requirement: Umfang einer Stelle im Code
`req~mutation-umfang~1`

Verbindlichkeit: MUST

Als Umfang eines Verweises im Code gilt die erste Definition oder Anweisung, die in der Zeile des Verweises oder danach beginnt, mit ihrem ganzen Block; in Python reicht er einschließlich Dekoratoren bis zum Ende ihrer Einrückung, und in anderen Dateitypen als Python, C, C++, JavaScript und TypeScript ist er nicht bestimmt.

Needs: impl, utest

#### Scenario: Python-Funktion
- **WHEN** über einer Python-Funktion mit Dekorator ein Umsetzungsverweis steht
- **THEN** reicht der Umfang vom Dekorator bis zur letzten Zeile der Funktion

#### Scenario: Anderer Dateityp
- **WHEN** ein Umsetzungsverweis in einer Assemblerdatei steht
- **THEN** ist sein Umfang nicht bestimmt, und die Matrix nennt das bei der Anforderung

### Requirement: Umfang in Sprachen mit geschweiften Klammern
`req~mutation-umfang-klammern~1`

Verbindlichkeit: MUST

In C, C++, JavaScript und TypeScript reicht der Umfang eines Verweises bis zur passenden schließenden geschweiften Klammer oder, wenn die Anweisung keinen Block hat, bis zum abschließenden Semikolon; Klammern und Semikolons in Kommentaren, Zeichenketten und Zeichenkonstanten zählen nicht.

Needs: impl, utest

#### Scenario: C-Funktion
- **WHEN** über einer C-Funktion ein Umsetzungsverweis steht und die Funktion geschweifte Klammern in Zeichenketten und Kommentaren enthält
- **THEN** reicht der Umfang bis zur schließenden Klammer der Funktion

#### Scenario: Pfeilfunktion ohne Block
- **WHEN** über der Zeile `const alarm = (t) => t > 28;` ein Umsetzungsverweis steht
- **THEN** umfasst der Umfang genau diese Anweisung

### Requirement: Zählung je Anforderung
`req~mutation-zaehlung~1`

Verbindlichkeit: MUST

Der Befehl zählt je Anforderung die gültigen Mutanten im Umfang ihrer Umsetzungsverweise; erkannt ist ein Mutant mit Status `Killed`, den ein Test der Anforderung erkennt, oder mit `Timeout`, den ein solcher Test erreicht, jeder andere ist nicht erkannt, mit dem Grund „überlebt“, „von keinem Test erreicht“ oder „nur von anderen Tests erkannt“, und `CompileError`, `RuntimeError` und `Ignored` sind nicht gültig.

Needs: impl, utest

#### Scenario: Erkannt nur von fremden Tests
- **WHEN** ein Bericht von StrykerJS mit `disableBail` vorliegt und ein Mutant im Code der Anforderung nur von einem Test erkannt wird, der mit einer anderen Anforderung verknüpft ist
- **THEN** zählt er bei dieser Anforderung als nicht erkannt mit dem Grund „nur von anderen Tests erkannt“

#### Scenario: Ungültiger Mutant
- **WHEN** ein Mutant den Status `CompileError` hat
- **THEN** zählt er weder als erkannt noch als nicht erkannt

### Requirement: Tests der Anforderung im Bericht
`req~mutation-zuordnung~1`

Verbindlichkeit: MUST

Nur wenn ein Bericht zu jedem Mutanten alle erkennenden Tests nennt, wie StrykerJS mit `disableBail`, sind die Tests der Anforderung allein die mit ihr verknüpften, zugeordnet über Testdatei und Testname nach denselben Regeln wie Testergebnisse; sonst gilt jeder Test als Test der Anforderung, und der Vermerk nennt die Zuordnung „gesamte Testsuite“.

Needs: impl, utest

#### Scenario: Bericht ohne vollständige Testangaben
- **WHEN** ein Bericht von Mull, ein Ergebnis von mutmut oder ein Bericht von StrykerJS ohne `disableBail` vorliegt
- **THEN** zählt jeder Mutant mit Status `Killed` als erkannt, und der Vermerk nennt die Zuordnung „gesamte Testsuite“

#### Scenario: Wechselnde Testnummern
- **WHEN** derselbe Test in zwei Berichten von StrykerJS unterschiedliche Nummern trägt
- **THEN** ordnet der Befehl ihn in beiden über Testdatei und Testname derselben Anforderung zu

### Requirement: Vermerk des Laufs
`req~mutation-vermerk~1`

Verbindlichkeit: MUST

Der Befehl schreibt das Ergebnis in eine Vermerkdatei im JSON-Format (Vorgabe `nachweise/mutation.json`) mit Zeitpunkt, Commit und Werkzeugen des Laufs und je untersuchter Anforderung Kennung mit Revision, Art der Zuordnung, Zahl der erkannten und der gültigen Mutanten, den nicht erkannten Mutanten und je Umsetzungs- und Testverweis einer Prüfsumme seines Umfangs; nicht erkannte Mutanten ändern seinen Rückgabewert nicht.

Needs: impl, utest

#### Scenario: Vermerk nach einem Lauf
- **WHEN** der Befehl mit einem gültigen Bericht läuft
- **THEN** liegt die Vermerkdatei vor und nennt zu jeder untersuchten Anforderung die Angaben oben

#### Scenario: Überlebende Mutanten
- **WHEN** bei mehreren Anforderungen Mutanten nicht erkannt sind
- **THEN** endet der Befehl mit 0

### Requirement: Vermerk ohne mutierten Code
`req~mutation-kein-code~1`

Verbindlichkeit: MUST

Zu einem nicht erkannten Mutanten legt der Vermerk nur Datei, Zeile, Grund und eine Beschreibung der Änderung von höchstens 120 Zeichen ab, keinen mutierten Quelltext und keine Testausgaben.

Needs: impl, utest

#### Scenario: Lange Zeile
- **WHEN** ein überlebender Mutant eine Zeile mit 200 Zeichen verändert
- **THEN** enthält der Vermerk zu ihm Datei, Zeile, Grund und eine auf 120 Zeichen gekürzte Beschreibung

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

### Requirement: Veralteter Vermerk
`req~mutation-veraltet~1`

Verbindlichkeit: MUST

Die Nachweismatrix weist den Vermerk einer Anforderung als „veraltet“ aus, wenn sich seit dem Lauf ihre Revision geändert hat, ein Umsetzungs- oder Testverweis hinzugekommen oder entfallen ist oder die Prüfsumme eines Umfangs nicht mehr stimmt; verschobener, sonst unveränderter Code lässt den Vermerk gelten.

Needs: impl, utest

#### Scenario: Funktion geändert
- **WHEN** die umsetzende Funktion einer Anforderung nach dem Lauf geändert wurde
- **THEN** steht ihr Vermerk in der Matrix als „veraltet“

#### Scenario: Test geändert
- **WHEN** ein mit der Anforderung verknüpfter Test nach dem Lauf geändert wurde
- **THEN** steht ihr Vermerk in der Matrix als „veraltet“

#### Scenario: Funktion verschoben
- **WHEN** über der umsetzenden Funktion Zeilen eingefügt wurden, die Funktion selbst aber unverändert ist
- **THEN** gilt der Vermerk weiter

### Requirement: Stellen ohne Mutanten
`req~mutation-ohne-mutanten~1`

Verbindlichkeit: MUST

Der Befehl nennt jede Umsetzungsstelle, deren Datei in einem Bericht steht, in deren Umfang das Werkzeug aber keinen Mutanten gebildet hat, und die Matrix vermerkt sie bei der Anforderung als „keine Mutanten“; Stellen in Dateien, die in keinem Bericht stehen, vermerkt sie als „nicht untersucht“.

Needs: impl, utest

#### Scenario: Funktion ohne mutierbaren Ausdruck
- **WHEN** das Werkzeug in einer umsetzenden Funktion keinen Mutanten gebildet hat, in anderen Funktionen derselben Datei aber schon
- **THEN** nennt der Befehl die Stelle mit Datei und Zeile, und die Matrix vermerkt bei der Anforderung „keine Mutanten“
