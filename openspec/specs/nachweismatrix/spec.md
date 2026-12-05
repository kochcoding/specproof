# nachweismatrix Specification

## Purpose

Die Nachweismatrix belegt für einen benannten Stand, welche Anforderung womit, wann und mit welchem Ergebnis
nachgewiesen ist. Sie ist das Dokument, das dem Kunden zur Abnahme vorgelegt wird.

## Requirements

### Requirement: Durchgefallener Test macht die Anforderung unerfüllt
Der Generator SHALL eine Anforderung als „nicht erfüllt“ ausweisen, wenn mindestens ein mit ihr verknüpfter Test im Testergebnis als fehlgeschlagen oder als Fehler steht.

`req~ergebnis-durchgefallen~1`

Needs: impl, utest

#### Scenario: Ein Test von zweien schlägt fehl
- **WHEN** eine Anforderung zwei verknüpfte Tests hat und einer davon fehlschlägt
- **THEN** steht die Anforderung als „nicht erfüllt“ in der Matrix und der fehlgeschlagene Test ist genannt

### Requirement: Fehlendes Ergebnis gilt nie als bestanden
Der Generator SHALL eine Anforderung als „nicht geprüft“ ausweisen, wenn für einen verknüpften Test kein Ergebnis vorliegt oder der Test übersprungen wurde.

`req~ergebnis-fehlt~1`

Needs: impl, utest

#### Scenario: Test ohne Ergebnis
- **WHEN** ein Test mit der Anforderung verknüpft ist, im Testergebnis aber nicht vorkommt
- **THEN** steht die Anforderung als „nicht geprüft“ in der Matrix

#### Scenario: Übersprungener Test
- **WHEN** der verknüpfte Test im Testergebnis als übersprungen steht
- **THEN** steht die Anforderung als „nicht geprüft“ in der Matrix

### Requirement: Manuelle Nachweise zählen gleichwertig
Der Generator SHALL manuelle Nachweise aus Nachweisdatensätzen lesen und SHALL einen Datensatz ablehnen, dem Kennung mit Revision, Methode, geprüfte Version, Datum, Prüfer oder Urteil fehlt.

`req~manueller-nachweis~1`

Needs: impl, utest

#### Scenario: Vollständiges Messprotokoll
- **WHEN** ein Datensatz mit Methode „Messung“, Urteil „bestanden“ und allen Pflichtangaben vorliegt
- **THEN** steht die Anforderung mit diesem Beleg, Prüfer und Datum als „erfüllt“ in der Matrix

#### Scenario: Unvollständiger Datensatz
- **WHEN** einem Datensatz der Prüfer fehlt
- **THEN** bricht der Generator mit einer Meldung ab, die Datei und fehlende Angabe nennt

### Requirement: Beleg zu einer alten Revision ist veraltet
Der Generator SHALL einen Beleg, der auf eine ältere Revision der Anforderung verweist, nicht als Nachweis werten und ihn als „veraltet“ ausweisen.

`req~veraltete-revision~1`

Needs: impl, utest

#### Scenario: Anforderung wurde geändert
- **WHEN** die Anforderung auf Revision 2 steht und ein Messprotokoll auf Revision 1 verweist
- **THEN** steht die Anforderung als „nicht geprüft“ und der Beleg als „veraltet“ in der Matrix

### Requirement: Jede Matrix nennt ihren Stand
Der Generator SHALL jede Nachweismatrix mit dem Namen der Baseline, dem geprüften Commit und dem Erstellungszeitpunkt versehen und SHALL sie als „Entwurf – nicht abnahmefähig“ kennzeichnen, wenn das Arbeitsverzeichnis nicht committete Änderungen enthält.

`req~versionsstempel~1`

Needs: impl, utest

#### Scenario: Sauberer Stand
- **WHEN** die Matrix auf einem Commit ohne nicht committete Änderungen erzeugt wird
- **THEN** nennt ihr Kopf Baseline, Commit und Zeitpunkt ohne Entwurfsvermerk

#### Scenario: Nicht committete Änderungen
- **WHEN** das Arbeitsverzeichnis geänderte Dateien enthält
- **THEN** trägt die Matrix gut sichtbar den Vermerk „Entwurf – nicht abnahmefähig“

### Requirement: Ausgabe als HTML und CSV
Der Generator SHALL die Nachweismatrix als druckfertiges HTML und als CSV ausgeben, mit je einer Zeile pro Anforderung und den Spalten Kennung, Revision, Titel, Methode, Beleg, geprüfte Version, Datum und Ergebnis.

`req~matrix-ausgabe~1`

Needs: impl, utest

#### Scenario: Beide Formate
- **WHEN** der Generator mit einem Ausgabeordner aufgerufen wird
- **THEN** liegen dort eine HTML- und eine CSV-Datei mit denselben Zeilen

#### Scenario: Zusammenfassung
- **WHEN** die Matrix erzeugt ist
- **THEN** nennt sie oben die Anzahl der Anforderungen je Ergebnis (erfüllt, nicht erfüllt, nicht geprüft)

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
