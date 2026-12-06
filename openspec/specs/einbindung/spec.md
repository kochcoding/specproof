# einbindung Specification

## Purpose

Die Einbindung macht das Werkzeug in anderen Projekten nutzbar: ein fester Ablauf für jede CI, ein
Baustein für GitHub, eine Grundausstattung für neue Projekte. Sie sorgt dafür, dass manuelle Nachweise
auch in der Prüfung als Beleg zählen.

## Requirements

### Requirement: Manuelle Nachweise zählen in der Prüfung
`req~manuell-im-trace~2`

Verbindlichkeit: MUST

Die Prüfung übergibt jeden manuellen Nachweisdatensatz mit dem Urteil „bestanden“ oder „nicht bestanden“, der die aktuelle Revision einer Anforderung nennt, OpenFastTrace als Beleg seiner Nachweisart; Datensätze zu älteren Revisionen und Datensätze mit dem Urteil „nicht umsetzbar“ übergibt sie nicht.

Needs: impl, utest, itest

#### Scenario: Anforderung nur mit Messprotokoll
- **WHEN** eine Anforderung `Needs: meas` verlangt und ein Datensatz mit Methode „messung“ ihre aktuelle Revision nennt
- **THEN** meldet die Prüfung für diese Anforderung keine Lücke

#### Scenario: Revisionssprung ohne neues Protokoll
- **WHEN** die Anforderung auf Revision 2 steigt und nur ein Datensatz zu Revision 1 vorliegt
- **THEN** meldet die Prüfung die Anforderung als unbelegt

#### Scenario: Altes Protokoll bleibt liegen
- **WHEN** neben dem Datensatz zur aktuellen Revision einer zu einer älteren Revision liegt
- **THEN** meldet die Prüfung deswegen keinen Befund

#### Scenario: Begründung ist kein Beleg für OpenFastTrace
- **WHEN** ein Datensatz mit dem Urteil „nicht umsetzbar“ die aktuelle Revision einer Anforderung nennt
- **THEN** erscheint er nicht unter den Belegen, die OpenFastTrace übergeben werden

### Requirement: Ein Ablauf für jede CI
Der Befehl `python -m nachweis ci` SHALL nacheinander die OpenSpec-Spezifikationen mit fester Version und abgeschalteter Nutzungsdatenübermittlung validieren, die Nachweiskette prüfen und Abnahmeprotokoll und Nachweismatrix schreiben, SHALL alle Schritte auch nach einem Fehlschlag ausführen und SHALL mit einem Rückgabewert ungleich 0 enden, wenn ein Schritt fehlschlägt.

`req~ci-ablauf~1`

Needs: impl, utest

#### Scenario: Alles in Ordnung
- **WHEN** Validierung und Prüfung bestehen und jede Anforderung erfüllt ist
- **THEN** endet der Befehl mit 0 und Abnahmeprotokoll und Matrix liegen im Ausgabeordner

#### Scenario: Prüfung schlägt fehl
- **WHEN** die Prüfung eine Lücke meldet
- **THEN** werden Abnahmeprotokoll und Matrix trotzdem geschrieben, und der Befehl endet mit einem Wert ungleich 0

#### Scenario: Keine Nutzungsdaten
- **WHEN** der Befehl OpenSpec aufruft
- **THEN** sind in dessen Umgebung `DO_NOT_TRACK=1` und `OPENSPEC_TELEMETRY=0` gesetzt

### Requirement: Flacher Klon wird abgelehnt
Der Befehl `python -m nachweis ci` SHALL mit Rückgabewert 2 und einer Meldung abbrechen, die Grund und Abhilfe nennt, wenn das Repository ohne vollständige Historie geklont ist.

`req~flacher-checkout~1`

Needs: impl, utest

#### Scenario: CI klont nur den letzten Commit
- **WHEN** das Repository flach geklont ist
- **THEN** bricht der Befehl ab, bevor er etwas prüft, und die Meldung nennt `fetch-depth: 0`

### Requirement: GitHub-Baustein in fester Version
Der GitHub-Baustein SHALL das Werkzeug in genau der Version installieren, in der er eingebunden ist, SHALL `python -m nachweis ci` ausführen und SHALL die erzeugten Dokumente als Artefakt ablegen, auch wenn ein Schritt fehlschlägt.

`req~ci-baustein~1`

Needs: impl, utest

#### Scenario: Eingebunden mit Versionsangabe
- **WHEN** ein Projekt den Baustein mit `@v1.0.0` einbindet
- **THEN** installiert der Baustein das Werkzeug aus seinem eigenen Ordner in dieser Version

#### Scenario: Fehlschlag
- **WHEN** `python -m nachweis ci` fehlschlägt
- **THEN** liegen die Dokumente trotzdem als Artefakt am CI-Lauf

### Requirement: Grundausstattung ohne Überschreiben
Der Befehl `python -m nachweis init` SHALL in einem Projekt `nachweis.toml`, die Ordner `nachweise/` und `freigaben/`, die Konventionen mit Werkzeugversion und die OpenSpec-Regeln anlegen und SHALL keine vorhandene Datei verändern.

`req~init-grundausstattung~1`

Needs: impl, utest

#### Scenario: Leeres Projekt
- **WHEN** `init` in einem Ordner ohne diese Dateien läuft
- **THEN** sind alle angelegt, und die Ausgabe nennt jede als „angelegt“

#### Scenario: Vorhandene Datei
- **WHEN** `nachweis.toml` oder `openspec/config.yaml` schon existiert
- **THEN** bleibt die Datei unverändert, die Ausgabe nennt sie als „vorhanden, unverändert“, und für `openspec/config.yaml` werden die Regeln zum Übernehmen ausgegeben

#### Scenario: Projekt ohne Software
- **WHEN** `init --ohne-code` läuft
- **THEN** nennt `nachweis.toml` als Quellen nur die Spezifikationen und keine JUnit-Dateien, und eine Beispielanforderung verlangt `Needs: meas`

### Requirement: Dokumente nennen die Werkzeugversion
Nachweismatrix, Freigabedokument, Änderungsprotokoll und Abnahmeprotokoll SHALL die Version des Werkzeugs nennen, mit der sie erzeugt wurden.

`req~werkzeugversion-im-dokument~1`

Needs: impl, utest

#### Scenario: Version im Kopf
- **WHEN** eines der vier Dokumente erzeugt wird
- **THEN** steht im Kopf „erzeugt mit nachweis“ und die Version aus dem Paket

### Requirement: Beispielprojekt belegt die Anleitung
`req~beispielprojekt~2`

Verbindlichkeit: MUST

Das Repository enthält ein Beispielprojekt im Format mit Zeile `Verbindlichkeit:` mit je einer Anforderung mit automatischem Test, Messung, Inspektion, begründeter Abweichung und ohne Umsetzung, und ein Integrationstest spielt damit den Ablauf aus dem README in einem frischen Git-Repository durch.

Needs: itest

#### Scenario: Inhalt des Beispiels
- **WHEN** die Spezifikation des Beispiels gelesen wird
- **THEN** enthält sie drei Anforderungen der Stufe `MUST` (Test, Messung, Inspektion), eine der Stufe `SHOULD` mit Begründungsdatensatz und eine der Stufe `MAY` ohne Umsetzung

#### Scenario: Ablauf bis zur Abnahme
- **WHEN** der Integrationstest das Beispiel mit Tests, `python -m nachweis ci`, Freigabedokument, Freigabedatensatz und Tag `baseline/1.0` durchspielt
- **THEN** endet `python -m nachweis ci` mit 0, und das Abnahmeprotokoll zur Baseline `baseline/1.0` trägt keinen Entwurfsvermerk und nennt drei erfüllte Anforderungen, eine begründete Abweichung und eine optionale Anforderung

#### Scenario: Export
- **WHEN** der Integrationstest nach der Abnahme `python -m nachweis export` aufruft
- **THEN** endet der Befehl mit 0, und das Exportdokument enthält alle fünf Anforderungen

#### Scenario: Beispiel bleibt außerhalb der eigenen Nachweiskette
- **WHEN** die Nachweiskette dieses Repositorys geprüft wird
- **THEN** erscheinen die Kennungen des Beispiels darin nicht

### Requirement: OpenSpec-Validierung kennt die Stufen
`req~openspec-stufen~1`

Verbindlichkeit: MUST

Die Validierung in `python -m nachweis ci` und im Befehl `python -m nachweis validiere` ruft OpenSpec in fester Version, im strengen Modus und ohne Nutzungsdatenübermittlung auf und übergeht nur die Warnung, dass eine Anforderung kein `SHALL` oder `MUST` enthält, und diese nur bei Anforderungen der Stufen `SHOULD`, `SHOULD NOT` und `MAY`; jeder andere Befund lässt die Validierung mit einem Rückgabewert ungleich 0 scheitern.

Needs: impl, utest

#### Scenario: Sollte-Anforderung
- **WHEN** eine Spezifikation eine Anforderung mit `Verbindlichkeit: SHOULD` enthält und sonst keinen Befund hat
- **THEN** endet `python -m nachweis validiere` mit 0

#### Scenario: Anforderung ohne Stufe und ohne Schlüsselwort
- **WHEN** eine Anforderung weder eine Zeile `Verbindlichkeit:` noch `SHALL` oder `MUST` enthält
- **THEN** endet die Validierung mit einem Wert ungleich 0 und gibt die Warnung von OpenSpec aus

#### Scenario: Anderer Befund
- **WHEN** OpenSpec einen anderen Befund meldet, etwa einen zu kurzen Abschnitt `## Purpose`
- **THEN** endet die Validierung mit einem Wert ungleich 0 und gibt den Befund aus

#### Scenario: Änderungsvorschlag
- **WHEN** ein Änderungsvorschlag eine Anforderung der Stufe `MAY` hinzufügt
- **THEN** übergeht die Validierung die Warnung zu dieser Anforderung
