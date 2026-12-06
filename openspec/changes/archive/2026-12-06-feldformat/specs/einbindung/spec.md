## MODIFIED Requirements

### Requirement: Ein Ablauf für jede CI
`req~ci-ablauf~1`

Verbindlichkeit: MUST

Der Befehl `python -m nachweis ci` validiert nacheinander die OpenSpec-Spezifikationen mit fester Version und abgeschalteter Nutzungsdatenübermittlung, prüft die Nachweiskette und schreibt Abnahmeprotokoll und Nachweismatrix; er führt alle Schritte auch nach einem Fehlschlag aus und endet mit einem Rückgabewert ungleich 0, wenn ein Schritt fehlschlägt.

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
`req~flacher-checkout~1`

Verbindlichkeit: MUST

Der Befehl `python -m nachweis ci` bricht mit Rückgabewert 2 und einer Meldung ab, die Grund und Abhilfe nennt, wenn das Repository ohne vollständige Historie geklont ist.

Needs: impl, utest

#### Scenario: CI klont nur den letzten Commit
- **WHEN** das Repository flach geklont ist
- **THEN** bricht der Befehl ab, bevor er etwas prüft, und die Meldung nennt `fetch-depth: 0`

### Requirement: GitHub-Baustein in fester Version
`req~ci-baustein~1`

Verbindlichkeit: MUST

Der GitHub-Baustein installiert das Werkzeug in genau der Version, in der er eingebunden ist, führt `python -m nachweis ci` aus und legt die erzeugten Dokumente als Artefakt ab, auch wenn ein Schritt fehlschlägt.

Needs: impl, utest

#### Scenario: Eingebunden mit Versionsangabe
- **WHEN** ein Projekt den Baustein mit `@v1.0.0` einbindet
- **THEN** installiert der Baustein das Werkzeug aus seinem eigenen Ordner in dieser Version

#### Scenario: Fehlschlag
- **WHEN** `python -m nachweis ci` fehlschlägt
- **THEN** liegen die Dokumente trotzdem als Artefakt am CI-Lauf

### Requirement: Grundausstattung ohne Überschreiben
`req~init-grundausstattung~1`

Verbindlichkeit: MUST

Der Befehl `python -m nachweis init` legt in einem Projekt `nachweis.toml`, die Ordner `nachweise/` und `freigaben/`, die Konventionen mit Werkzeugversion und die OpenSpec-Regeln an und verändert keine vorhandene Datei.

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
`req~werkzeugversion-im-dokument~1`

Verbindlichkeit: MUST

Nachweismatrix, Freigabedokument, Änderungsprotokoll und Abnahmeprotokoll nennen die Version des Werkzeugs, mit der sie erzeugt wurden.

Needs: impl, utest

#### Scenario: Version im Kopf
- **WHEN** eines der vier Dokumente erzeugt wird
- **THEN** steht im Kopf „erzeugt mit nachweis“ und die Version aus dem Paket
