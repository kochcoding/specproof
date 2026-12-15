## MODIFIED Requirements

### Requirement: Dokumente nennen die Werkzeugversion
`req~EIN-0006~2`

Verbindlichkeit: MUST

Freigabedokument, Abnahmeprotokoll, Nachweismatrix und Prüfzeugnis nennen die Version des Werkzeugs, mit der sie erzeugt wurden.

Needs: impl, utest

#### Scenario: Version im Kopf
- **WHEN** eines der vier Dokumente erzeugt wird
- **THEN** steht auf seiner ersten Seite „erzeugt mit nachweis“ und die Version aus dem Paket

### Requirement: Beispielprojekt belegt die Anleitung
`req~EIN-0007~6`

Verbindlichkeit: MUST

Das Repository enthält ein Beispielprojekt im Format mit Zeile `Verbindlichkeit:` mit je einer Anforderung mit automatischem Test, Messung, Inspektion, begründeter Abweichung, ohne Umsetzung und zu einem Bestandteil aus einem anderen Repository, und ein Integrationstest spielt damit den Ablauf aus dem README in einem frischen Git-Repository durch, einschließlich Mutationslauf und Prüfzeugnis.

Needs: itest

#### Scenario: Inhalt des Beispiels
- **WHEN** die Spezifikation des Beispiels gelesen wird
- **THEN** enthält sie vier Anforderungen der Stufe `MUST` (Test, Messung, Inspektion, Bestandteil), eine der Stufe `SHOULD` mit Begründungsdatensatz und eine der Stufe `MAY` ohne Umsetzung

#### Scenario: Kennungen mit Kürzel
- **WHEN** die Spezifikation und `nachweis.toml` des Beispiels gelesen werden
- **THEN** enthält `nachweis.toml` die Standardlegende, und jede Anforderung trägt eine Kennung im Format `<KÜRZEL>-<NNNN>` mit einem Kürzel daraus

#### Scenario: Bestandteil
- **WHEN** das Beispiel gelesen wird
- **THEN** enthält es eine Stückliste mit dem Bestandteil und einen Inspektionsdatensatz zur Anforderung des Bestandteils, der Bericht und PDF des Prüfzeugnisses als Anhang nennt, der Bericht des Bestandteils hat die Formatversion 1, und `python -m nachweis sichte` endet für ihn mit 0

#### Scenario: Ablauf bis zur Abnahme
- **WHEN** der Integrationstest das Beispiel mit Tests, `python -m nachweis ci`, Freigabedokument als PDF, Freigabedatensatz und Tag `baseline/1.0` durchspielt
- **THEN** endet `python -m nachweis ci` mit 0, das Abnahmeprotokoll zur Baseline `baseline/1.0` trägt keinen Entwurfsvermerk und nennt vier erfüllte Anforderungen, eine begründete Abweichung und eine optionale Anforderung, und `python -m nachweis sichte` meldet für den Bericht dieses Laufs „Abnahmefähig: ja“

#### Scenario: Mutationslauf
- **WHEN** der Integrationstest im Beispiel mutmut und danach `python -m nachweis mutation` aufruft und den Vermerk committet
- **THEN** endet der Befehl mit 0, und die Matrix des nächsten Laufs von `python -m nachweis ci` nennt bei der Anforderung mit automatischem Test einen gültigen Vermerk mit der Zuordnung „gesamte Testsuite“

#### Scenario: Export
- **WHEN** der Integrationstest nach der Abnahme die Dokumente im Ausgabeordner liest
- **THEN** liegen dort Freigabedokument, Abnahmeprotokoll, Nachweismatrix und Prüfzeugnis als PDF und keine Datei auf `.html`, und das Prüfzeugnis enthält die Aussage jeder der sechs Anforderungen

#### Scenario: Beispiel bleibt außerhalb der eigenen Nachweiskette
- **WHEN** die Nachweiskette dieses Repositorys geprüft wird
- **THEN** erscheinen die Kennungen des Beispiels darin nicht

### Requirement: Prüfzeugnis am Release
`req~EIN-0014~3`

Verbindlichkeit: MUST

Mit der Option `--release-anhang <datei>` schreibt `python -m nachweis ci` die Pfade aller Dokumente des Laufs in die Datei, wenn jeder Schritt bestanden ist, der Stand keinen Vorbehalt hat und keine Anforderung offen ist, und sonst eine leere Datei und die Gründe in die Ausgabe; der GitHub-Baustein hängt bei einem Release die genannten Dateien an und bei jedem anderen Ereignis nichts.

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

#### Scenario: Fehlgeschlagener Schritt
- **WHEN** die Validierung oder die Prüfung der Nachweiskette fehlschlägt
- **THEN** bleibt die Datei leer, und der Grund nennt den Schritt

#### Scenario: Rückgabewert
- **WHEN** nichts angehängt wird, weil der Stand einen Vorbehalt hat, und jeder Schritt bestanden ist
- **THEN** endet `python -m nachweis ci` mit 0

#### Scenario: Kein Release
- **WHEN** der Baustein bei einem Pull Request oder einem Push läuft
- **THEN** ruft er `ci` ohne `--release-anhang` auf und hängt nichts an
