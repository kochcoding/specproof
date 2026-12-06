## ADDED Requirements

### Requirement: Begründete Abweichungen im Abnahmeprotokoll
`req~abweichungen-im-protokoll~1`

Verbindlichkeit: MUST

Das Abnahmeprotokoll führt jede Anforderung, die „begründet nicht umgesetzt“ ist, in einem eigenen Abschnitt „Begründete Abweichungen“ mit Kennung, Titel, Begründung, Methode, Prüfer und Datum auf und nennt die Anforderungen mit dem Ergebnis „optional“ nur als Anzahl.

Needs: impl, utest

#### Scenario: Eine begründete Abweichung
- **WHEN** die Matrix eine Anforderung als „begründet nicht umgesetzt“ ausweist
- **THEN** steht sie mit Kennung, Titel, Begründung, Methode, Prüfer und Datum im Abschnitt „Begründete Abweichungen“ und nicht unter den offenen Punkten

#### Scenario: Optionale Anforderungen
- **WHEN** die Matrix zwei Anforderungen als „optional“ ausweist
- **THEN** nennt das Protokoll „2 optionale Anforderungen nicht umgesetzt“ und führt sie nicht einzeln auf

### Requirement: Anforderungen erscheinen ohne Markdown
`req~lesbare-anforderung~1`

Verbindlichkeit: MUST

Freigabedokument und Export zeigen jede Anforderung ohne Markdown-Zeichen, mit Verbindlichkeit, Aussage und verlangten Nachweisarten als eigene Angaben, die Nachweisarten in Worten und die Szenarien als Schritte mit Schlüsselwort und Text.

Needs: impl, utest

#### Scenario: Feldformat
- **WHEN** eine Anforderung mit `Verbindlichkeit: MUST`, Aussage, `Needs: impl, utest` und einem Szenario im Freigabedokument erscheint
- **THEN** zeigt es „MUST“, die Aussage, „Umsetzung, automatischer Test“ und das Szenario als Tabelle mit den Schlüsselwörtern `WHEN` und `THEN`, ohne `**`, Backticks oder die Zeile `Needs:`

#### Scenario: Alte Schreibweise
- **WHEN** eine Anforderung ohne Zeile `Verbindlichkeit:` mit `SHALL` im Satz erscheint
- **THEN** zeigt das Dokument die Stufe „MUST“ und den Satz unverändert

### Requirement: Export als zusammenhängendes Dokument
`req~export~1`

Verbindlichkeit: MUST

Der Befehl `python -m nachweis export` schreibt im selben Lauf die Nachweismatrix und ein druckfertiges HTML-Dokument aus Deckblatt, Übersicht je Fähigkeit, Tabelle aller Anforderungen und Anhang je Anforderung.

Needs: impl, utest

#### Scenario: Aufbau
- **WHEN** der Export für ein Projekt mit zwei Fähigkeiten und fünf Anforderungen erzeugt wird
- **THEN** enthält das Dokument Deckblatt, eine Übersicht mit zwei Zeilen, eine Tabelle mit fünf Zeilen und einen Anhang mit fünf Einträgen in dieser Reihenfolge

#### Scenario: Inhalt der Teile
- **WHEN** der Export erzeugt ist
- **THEN** nennt das Deckblatt Projekt, Auftraggeber, Auftragnehmer, Baseline, Commit, Zeitpunkt und Werkzeugversion, die Übersicht je Fähigkeit die Anzahl je Ergebnis, die Tabelle Kennung, Titel, Verbindlichkeit, Aussage, Nachweis und Ergebnis und der Anhang Szenarien, Belege, Verlauf und Begründung

#### Scenario: Gleicher Stand wie die Matrix
- **WHEN** der Export erzeugt wird
- **THEN** nennen Export und Nachweismatrix denselben Commit und Zeitpunkt

#### Scenario: Entwurf
- **WHEN** das Arbeitsverzeichnis nicht committete Änderungen hat
- **THEN** trägt das Deckblatt den Vermerk „Entwurf – nicht abnahmefähig“ mit seiner Ursache

### Requirement: Export ohne interne Anforderungen
`req~export-filter~1`

Verbindlichkeit: MUST

Mit der Option `--ohne-intern` lässt der Export jede Anforderung mit der Zeile `Sichtbarkeit: intern` aus Übersicht, Tabelle und Anhang weg und vermerkt auf dem Deckblatt „Auszug ohne interne Anforderungen“, ohne deren Anzahl zu nennen; Nachweismatrix, Freigabedokument und Abnahmeprotokoll bleiben vollständig.

Needs: impl, utest

#### Scenario: Auszug für den Kunden
- **WHEN** von fünf Anforderungen eine die Zeile `Sichtbarkeit: intern` trägt und der Export mit `--ohne-intern` läuft
- **THEN** enthalten Übersicht, Tabelle und Anhang vier Anforderungen, und das Deckblatt trägt den Vermerk ohne Anzahl

#### Scenario: Ohne Option
- **WHEN** der Export ohne `--ohne-intern` läuft
- **THEN** enthält er alle fünf Anforderungen und keinen Vermerk

#### Scenario: Matrix bleibt vollständig
- **WHEN** der Export mit `--ohne-intern` läuft
- **THEN** enthält die im selben Lauf geschriebene Nachweismatrix alle fünf Anforderungen
