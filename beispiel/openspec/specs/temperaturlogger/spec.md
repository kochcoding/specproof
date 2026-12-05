# temperaturlogger Specification

## Purpose

Ein Temperaturlogger misst die Umgebungstemperatur und warnt bei Übertemperatur. Das Beispiel zeigt je
eine Anforderung, die durch einen automatischen Test, durch eine Messung und durch eine Inspektion
nachgewiesen wird.

## Requirements

### Requirement: Alarm bei Übertemperatur
Wenn die gemessene Temperatur 28 °C überschreitet, SHALL das Gerät einen Alarm auslösen.

`req~alarm~1`

Needs: impl, utest

#### Scenario: Über der Grenze
- **WHEN** die gemessene Temperatur 28,5 °C beträgt
- **THEN** ist der Alarm aktiv

#### Scenario: Genau an der Grenze
- **WHEN** die gemessene Temperatur 28,0 °C beträgt
- **THEN** ist der Alarm nicht aktiv

### Requirement: Messgenauigkeit
Das Gerät SHALL die Temperatur im Bereich 0 °C bis 40 °C auf ±0,5 K genau messen.

`req~messgenauigkeit~1`

Needs: meas

#### Scenario: Vergleich mit einem Referenzthermometer
- **WHEN** das Gerät neben einem kalibrierten Referenzthermometer misst
- **THEN** weicht sein Messwert höchstens 0,5 K vom Referenzwert ab

### Requirement: Typenschild
Das Gerät SHALL ein dauerhaft angebrachtes Typenschild mit Hersteller, Typ und Seriennummer tragen.

`req~typenschild~1`

Needs: insp

#### Scenario: Sichtprüfung
- **WHEN** ein Prüfer das Gerät von außen ansieht
- **THEN** sind Hersteller, Typ und Seriennummer lesbar
