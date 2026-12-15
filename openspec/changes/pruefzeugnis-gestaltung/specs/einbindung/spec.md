## MODIFIED Requirements

### Requirement: Prüfzeugnis am Release
`req~EIN-0014~2`

Verbindlichkeit: MUST

Mit der Option `--release-anhang <datei>` schreibt `python -m nachweis ci` die Pfade aller Dokumente des Laufs in die Datei, wenn jeder Schritt bestanden ist, der Stand keinen Vorbehalt hat und keine Anforderung offen ist, und sonst eine leere Datei und die Gründe in die Ausgabe; der GitHub-Baustein hängt bei einem Release die genannten Dateien an und bei jedem anderen Ereignis nichts.

Needs: impl, utest

#### Scenario: Abnahmefähiger Stand
- **WHEN** jeder Schritt bestanden ist, die Baseline einen gültigen Freigabedatensatz hat, das Arbeitsverzeichnis keine Änderungen enthält und keine Anforderung offen ist
- **THEN** nennt die Datei `pruefzeugnis.pdf`, `pruefzeugnis.json`, `abnahmeprotokoll.html`, `nachweismatrix.html` und `nachweismatrix.csv` in dieser Reihenfolge

#### Scenario: Ein Lauf, ein Stand
- **WHEN** die Datei Dokumente nennt und der geprüfte Commit den Tag `v1.0.0` trägt
- **THEN** stammen alle aus demselben Lauf, und Bericht, PDF, Abnahmeprotokoll und Matrix als HTML nennen denselben Commit und den Tag `v1.0.0`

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
`req~EIN-0015~2`

Verbindlichkeit: MUST

Der Skill `nachweis` beschreibt den Ablauf, das Prüfzeugnis eines Bestandteils mit `python -m nachweis sichte` zu prüfen, seine Prüfsumme mit der Stückliste und die Version der Stückliste mit dem Tag im Bericht zu vergleichen und eine Zusammenfassung in fester Form zu schreiben, und verbietet, dafür einen Nachweisdatensatz anzulegen.

Needs: impl, utest

#### Scenario: Feste Form
- **WHEN** der Skill gelesen wird
- **THEN** nennt er die Zeilen der Zusammenfassung: Bestandteil mit Version, Commit und Tag, Prüfsumme, Abgleich mit der Stückliste, Abnahmefähigkeit, offene Anforderungen, begründete Abweichungen und Auffälligkeiten

#### Scenario: Version und Tag
- **WHEN** der Skill den Abgleich mit der Stückliste beschreibt
- **THEN** gilt die Version als übereinstimmend, wenn ein Tag im Bericht gleich der Version ist, mit oder ohne vorangestelltes „v“

#### Scenario: Kein Tag im Bericht
- **WHEN** der Bericht keinen Tag nennt oder die Formatversion 1 hat
- **THEN** verlangt der Skill, die Version als nicht belegt zu nennen und das Fehlen des Tags unter Auffälligkeiten aufzuführen

#### Scenario: Vorschlag statt Datensatz
- **WHEN** der Skill den Ablauf beschreibt
- **THEN** verlangt er, den Inspektionsdatensatz als Text vorzuschlagen, statt ihn anzulegen

## ADDED Requirements

### Requirement: Skill erklärt die Einstellungen
`req~EIN-0017~1`

Verbindlichkeit: MUST

Der Skill `nachweis` nennt jede Einstellung aus `nachweis.toml` mit Abschnitt, Bedeutung und Beispiel und beschreibt, dass ein KI-Assistent eine Einstellung auf Zuruf in der Datei ändert und danach `python -m nachweis pruefen` aufruft.

Needs: impl, utest

#### Scenario: Jede Einstellung der Vorlagen
- **WHEN** ein Test die Schlüssel aus den Vorlagen `nachweis.toml` und `nachweis-ohne-code.toml` liest, auch auskommentierte
- **THEN** steht jeder davon mit seinem Abschnitt im Skill, die Einträge des Abschnitts `[kuerzel]` als eine Einstellung

#### Scenario: Ändern auf Zuruf
- **WHEN** der Skill gelesen wird
- **THEN** beschreibt er, eine Einstellung in `nachweis.toml` zu ändern, danach `python -m nachweis pruefen` aufzurufen und die Änderung zu committen
