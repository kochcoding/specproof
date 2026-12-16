## MODIFIED Requirements

### Requirement: Prüfzeugnis am Release
`req~EIN-0014~4`

Verbindlichkeit: MUST

Mit der Option `--release-anhang <datei>` schreibt `python -m nachweis ci` die Pfade aller Dokumente des Laufs in die Datei, wenn jeder Schritt bestanden ist, der Stand keinen Vorbehalt hat und nichts offen ist, weder eine Anforderung noch eine Kennung des Kundendokuments, und sonst eine leere Datei und die Gründe in die Ausgabe; der GitHub-Baustein hängt bei einem Release die genannten Dateien an und bei jedem anderen Ereignis nichts.

Needs: impl, utest

#### Scenario: Abnahmefähiger Stand
- **WHEN** jeder Schritt bestanden ist, die Baseline einen gültigen Freigabedatensatz hat, das Arbeitsverzeichnis keine Änderungen enthält und keine Anforderung offen ist
- **THEN** nennt die Datei `pruefzeugnis.pdf`, `pruefzeugnis.json`, `abnahmeprotokoll.pdf`, `nachweismatrix.pdf` und `nachweismatrix.csv` in dieser Reihenfolge

#### Scenario: Ein Lauf, ein Stand
- **WHEN** die Datei Dokumente nennt und der geprüfte Commit den Tag `v1.0.0` trägt
- **THEN** stammen alle aus demselben Lauf, und Bericht, Prüfzeugnis, Abnahmeprotokoll und Matrix nennen denselben Commit und den Tag `v1.0.0`

#### Scenario: Keine Baseline
- **WHEN** es keine Baseline gibt
- **THEN** bleibt die Datei leer, und die Ausgabe nennt als Grund, dass es keine Baseline gibt

#### Scenario: Geänderte Dateien
- **WHEN** das Arbeitsverzeichnis nicht committete Änderungen enthält
- **THEN** bleibt die Datei leer, und der Grund nennt die geänderten Pfade

#### Scenario: Offene Anforderung
- **WHEN** eine Anforderung offen ist
- **THEN** bleibt die Datei leer, und der Grund nennt ihre Kennung

#### Scenario: Nicht aufgegriffene Kennung
- **WHEN** jede Anforderung erfüllt ist und die Kennung `LH-002` des Kundendokuments nicht aufgegriffen ist
- **THEN** bleibt die Datei leer, und der Grund nennt `LH-002`

#### Scenario: Fehlgeschlagener Schritt
- **WHEN** die Validierung oder die Prüfung der Nachweiskette fehlschlägt
- **THEN** bleibt die Datei leer, und der Grund nennt den Schritt

#### Scenario: Rückgabewert
- **WHEN** nichts angehängt wird, weil der Stand einen Vorbehalt hat, und jeder Schritt bestanden ist
- **THEN** endet `python -m nachweis ci` mit 0

#### Scenario: Kein Release
- **WHEN** der Baustein bei einem Pull Request oder einem Push läuft
- **THEN** ruft er `ci` ohne `--release-anhang` auf und hängt nichts an
