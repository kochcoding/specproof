# Spec Delta

## ADDED Requirements

### Requirement: Entwurfsvermerk nennt seine Ursache
Falls nicht committete Änderungen einen Stand zum Entwurf machen, dann SHALL das Werkzeug in der Konsolenausgabe, in der Nachweismatrix, im Freigabedokument und im Abnahmeprotokoll die betroffenen Pfade nennen, höchstens zehn in sortierter Reihenfolge, und die übrigen zählen.

`req~entwurf-begruendet~1`

Needs: impl, utest

#### Scenario: Liegengebliebene Testdateien
- **WHEN** nach dem Testlauf der nicht versionierte Ordner `__pycache__/` im Arbeitsverzeichnis liegt
- **THEN** nennt der Entwurfsvermerk den Pfad `__pycache__/`

#### Scenario: Viele Pfade
- **WHEN** 24 Pfade geändert oder nicht versioniert sind
- **THEN** nennt der Vermerk die ersten zehn und „und 14 weitere“

#### Scenario: Sauberer Stand
- **WHEN** das Arbeitsverzeichnis keine Änderungen hat
- **THEN** gibt es keinen Entwurfsvermerk und keine Pfadliste
