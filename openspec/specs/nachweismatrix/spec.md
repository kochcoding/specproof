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
