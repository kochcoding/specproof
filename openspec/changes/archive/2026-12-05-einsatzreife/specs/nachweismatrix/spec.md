# Spec Delta

## ADDED Requirements

### Requirement: Testverweis nur auf eindeutige Testergebnisse
Der Generator SHALL einen Testverweis den Testergebnissen zuordnen, deren Gruppe und Name zusammen (`Gruppe.Name`) oder, wenn es solche nicht gibt, deren Name dem Namensteil des Verweises entspricht, SHALL gleichnamige Tests, auf die kein Verweis zielt, nicht beanstanden und SHALL einen Verweis, dessen Testergebnisse in mehr als einer Gruppe liegen, als „mehrdeutig“ mit den Gruppen ausweisen und nicht als bestanden werten.

`req~test-zuordnung~1`

Needs: impl, utest

#### Scenario: Gleichnamige Tests ohne Verweis
- **WHEN** zwei Tests `test_init` in den Gruppen `tests.a` und `tests.b` vorkommen und kein Verweis auf `test_init` zielt
- **THEN** entsteht die Matrix ohne Fehler, und keine Anforderung ist davon betroffen

#### Scenario: Mehrdeutiger Verweis
- **WHEN** ein Verweis `test_init` nennt und Tests dieses Namens in den Gruppen `tests.a` und `tests.b` vorkommen
- **THEN** steht der Beleg als „mehrdeutig“ mit beiden Gruppen in der Matrix, und die Anforderung ist „nicht geprüft“

#### Scenario: Verweis mit Gruppe
- **WHEN** ein Verweis `Zaehler.Init` nennt und Tests `Init` in den Gruppen `Zaehler` und `Alarm` vorkommen
- **THEN** zählt nur das Ergebnis des Tests `Init` in der Gruppe `Zaehler`

#### Scenario: Gruppe mit Instanzteil
- **WHEN** ein Verweis `FooTest.DoesBlah` nennt und der Test `DoesBlah` in der Gruppe `Inst/FooTest` vorkommt
- **THEN** zählt das Ergebnis dieses Tests

### Requirement: Varianten eines Tests zählen gemeinsam
Der Generator SHALL vor der Zuordnung im Testnamen einen Parameterteil in eckigen Klammern am Ende und alles ab dem ersten Schrägstrich entfernen, SHALL von einer Gruppe mit Schrägstrichen nur den letzten Teil verwenden, der nicht nur aus Ziffern besteht, und SHALL für die so zusammengefassten Varianten eines Tests das schlechteste Ergebnis werten.

`req~test-varianten~1`

Needs: impl, utest

#### Scenario: pytest-Parameter
- **WHEN** die Varianten `test_x[a]` und `test_x[b]` vorliegen und `test_x[b]` fehlschlägt
- **THEN** gilt der Test `test_x` als fehlgeschlagen

#### Scenario: Parametrisierter GoogleTest
- **WHEN** die Tests `DoesBlah/0` und `DoesBlah/kalt` in der Gruppe `Inst/FooTest` bestanden sind
- **THEN** gilt ein Verweis auf `DoesBlah` oder `FooTest.DoesBlah` als bestanden

#### Scenario: Typisierter GoogleTest
- **WHEN** der Test `Init` in den Gruppen `FooTest/0` und `FooTest/1` vorliegt
- **THEN** sind beide Varianten desselben Tests in der Gruppe `FooTest`, und ein Verweis auf `Init` ist nicht mehrdeutig
