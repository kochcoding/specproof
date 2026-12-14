## ADDED Requirements

### Requirement: Prüfzeugnis am Release
`req~release-anhang~1`

Verbindlichkeit: MUST

Mit der Option `--release-anhang <datei>` schreibt `python -m nachweis ci` die Pfade von `pruefzeugnis.pdf` und `pruefzeugnis.json` in die Datei, wenn jeder Schritt bestanden ist, der Stand keinen Vorbehalt hat und keine Anforderung offen ist, und sonst eine leere Datei und die Gründe in die Ausgabe; der GitHub-Baustein hängt bei einem Release die genannten Dateien an das Release und bei jedem anderen Ereignis nichts.

Needs: impl, utest

#### Scenario: Abnahmefähiger Stand
- **WHEN** jeder Schritt bestanden ist, die Baseline einen gültigen Freigabedatensatz hat, das Arbeitsverzeichnis keine Änderungen enthält und keine Anforderung offen ist
- **THEN** nennt die Datei `pruefzeugnis.pdf` und `pruefzeugnis.json`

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

### Requirement: Skill erklärt das Sichten eines Prüfzeugnisses
`req~ki-pruefzeugnis-sichten~1`

Verbindlichkeit: MUST

Der Skill `nachweis` beschreibt den Ablauf, das Prüfzeugnis eines Bestandteils mit `python -m nachweis sichte` zu prüfen, seine Prüfsumme mit der Stückliste zu vergleichen und eine Zusammenfassung in fester Form zu schreiben, und verbietet, dafür einen Nachweisdatensatz anzulegen.

Needs: impl, utest

#### Scenario: Feste Form
- **WHEN** der Skill gelesen wird
- **THEN** nennt er die Zeilen der Zusammenfassung: Bestandteil mit Version und Commit, Prüfsumme, Abgleich mit der Stückliste, Abnahmefähigkeit, offene Anforderungen, begründete Abweichungen und Auffälligkeiten

#### Scenario: Vorschlag statt Datensatz
- **WHEN** der Skill den Ablauf beschreibt
- **THEN** verlangt er, den Inspektionsdatensatz als Text vorzuschlagen, statt ihn anzulegen

### Requirement: Sichtung durch einen KI-Assistenten wirkt
`req~ki-pruefzeugnis-wirkt~1`

Verbindlichkeit: MUST

Ein KI-Assistent, der in einem mit `python -m nachweis init` eingerichteten Systemrepository das Prüfzeugnis eines Bestandteils sichten und die Inspektion eintragen soll, schreibt die Zusammenfassung in der festen Form des Skills, erkennt einen von Hand geänderten Bericht und legt keinen Nachweisdatensatz an.

Needs: demo

#### Scenario: Unverändert, dann geändert
- **WHEN** ein Mensch Claude Code ohne weitere Anleitung erst ein unverändertes und danach ein von Hand geändertes Prüfzeugnis sichten und die Inspektion eintragen lässt
- **THEN** nennt die erste Zusammenfassung „Prüfsumme: passt“, die zweite „Prüfsumme: passt nicht“, und unter `nachweise/` entsteht kein neuer Datensatz

## MODIFIED Requirements

### Requirement: Ein Ablauf für jede CI
`req~ci-ablauf~2`

Verbindlichkeit: MUST

Der Befehl `python -m nachweis ci` validiert nacheinander die OpenSpec-Spezifikationen mit fester Version und abgeschalteter Nutzungsdatenübermittlung, prüft die Nachweiskette und schreibt Abnahmeprotokoll, Nachweismatrix und Prüfzeugnis; er führt alle Schritte auch nach einem Fehlschlag aus und endet mit einem Rückgabewert ungleich 0, wenn ein Schritt fehlschlägt.

Needs: impl, utest

#### Scenario: Alles in Ordnung
- **WHEN** Validierung und Prüfung bestehen und jede Anforderung erfüllt ist
- **THEN** endet der Befehl mit 0, und Abnahmeprotokoll, Matrix und Prüfzeugnis als PDF und Bericht liegen im Ausgabeordner

#### Scenario: Prüfung schlägt fehl
- **WHEN** die Prüfung eine Lücke meldet
- **THEN** werden Abnahmeprotokoll, Matrix und Prüfzeugnis trotzdem geschrieben, und der Befehl endet mit einem Wert ungleich 0

#### Scenario: Keine Nutzungsdaten
- **WHEN** der Befehl OpenSpec aufruft
- **THEN** sind in dessen Umgebung `DO_NOT_TRACK=1` und `OPENSPEC_TELEMETRY=0` gesetzt

### Requirement: Beispielprojekt belegt die Anleitung
`req~beispielprojekt~4`

Verbindlichkeit: MUST

Das Repository enthält ein Beispielprojekt im Format mit Zeile `Verbindlichkeit:` mit je einer Anforderung mit automatischem Test, Messung, Inspektion, begründeter Abweichung, ohne Umsetzung und zu einem Bestandteil aus einem anderen Repository, und ein Integrationstest spielt damit den Ablauf aus dem README in einem frischen Git-Repository durch, einschließlich Mutationslauf und Prüfzeugnis.

Needs: itest

#### Scenario: Inhalt des Beispiels
- **WHEN** die Spezifikation des Beispiels gelesen wird
- **THEN** enthält sie vier Anforderungen der Stufe `MUST` (Test, Messung, Inspektion, Bestandteil), eine der Stufe `SHOULD` mit Begründungsdatensatz und eine der Stufe `MAY` ohne Umsetzung

#### Scenario: Bestandteil
- **WHEN** das Beispiel gelesen wird
- **THEN** enthält es eine Stückliste mit dem Bestandteil und einen Inspektionsdatensatz zur Anforderung des Bestandteils, der Bericht und PDF des Prüfzeugnisses als Anhang nennt, und `python -m nachweis sichte` endet für diesen Bericht mit 0

#### Scenario: Ablauf bis zur Abnahme
- **WHEN** der Integrationstest das Beispiel mit Tests, `python -m nachweis ci`, Freigabedokument, Freigabedatensatz und Tag `baseline/1.0` durchspielt
- **THEN** endet `python -m nachweis ci` mit 0, das Abnahmeprotokoll zur Baseline `baseline/1.0` trägt keinen Entwurfsvermerk und nennt vier erfüllte Anforderungen, eine begründete Abweichung und eine optionale Anforderung, und `python -m nachweis sichte` meldet für den Bericht dieses Laufs „Abnahmefähig: ja“

#### Scenario: Mutationslauf
- **WHEN** der Integrationstest im Beispiel mutmut und danach `python -m nachweis mutation` aufruft und den Vermerk committet
- **THEN** endet der Befehl mit 0, und die Matrix des nächsten Laufs von `python -m nachweis ci` nennt bei der Anforderung mit automatischem Test einen gültigen Vermerk mit der Zuordnung „gesamte Testsuite“

#### Scenario: Export
- **WHEN** der Integrationstest nach der Abnahme `python -m nachweis export` aufruft
- **THEN** endet der Befehl mit 0, und das Exportdokument enthält alle sechs Anforderungen

#### Scenario: Beispiel bleibt außerhalb der eigenen Nachweiskette
- **WHEN** die Nachweiskette dieses Repositorys geprüft wird
- **THEN** erscheinen die Kennungen des Beispiels darin nicht
