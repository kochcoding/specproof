## MODIFIED Requirements

### Requirement: Jede Matrix nennt ihren Stand
`req~MAT-0005~2`

Verbindlichkeit: MUST

Der Generator versieht jede Nachweismatrix mit dem Namen der Baseline, dem geprüften Commit mit seinen Tags und dem Erstellungszeitpunkt und kennzeichnet sie als „Entwurf – nicht abnahmefähig“, wenn das Arbeitsverzeichnis nicht committete Änderungen enthält.

Needs: impl, utest

#### Scenario: Sauberer Stand
- **WHEN** die Matrix auf einem Commit ohne nicht committete Änderungen erzeugt wird
- **THEN** nennt ihr Kopf Baseline, Commit und Zeitpunkt ohne Entwurfsvermerk

#### Scenario: Tag am Commit
- **WHEN** der geprüfte Commit den Tag `v1.0.0` trägt
- **THEN** nennt der Kopf der Matrix als HTML ihn neben dem Commit, und ohne Tag steht dort keiner

#### Scenario: Nicht committete Änderungen
- **WHEN** das Arbeitsverzeichnis geänderte Dateien enthält
- **THEN** trägt die Matrix gut sichtbar den Vermerk „Entwurf – nicht abnahmefähig“
