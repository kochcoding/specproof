# abnahmeunterlagen Specification

## Purpose

Die Abnahmeunterlagen begleiten ein Kundenprojekt an seinen drei formalen Zeitpunkten: Freigabe des
Anforderungsstands, Änderung danach und Abnahme der Lieferung. Sie entstehen aus dem Repository, damit
Kennungen, Texte, Commit und Ergebnisse im Dokument immer zum Repository passen.

## Requirements

### Requirement: Freigabedokument mit vollständigem Anforderungsstand
Der Generator SHALL ein Freigabedokument erzeugen, das jede gültige Anforderung mit Kennung, Revision, Titel, Text und Szenarien aufführt und Projekt, Baseline-Bezeichnung, Commit, Erstellungszeitpunkt sowie ein Unterschriftsfeld für den Auftraggeber enthält.

`req~freigabe-dokument~1`

Needs: impl, utest

#### Scenario: Vollständiger Stand
- **WHEN** das Freigabedokument für einen Stand mit drei gültigen Anforderungen erzeugt wird
- **THEN** enthält es alle drei mit Kennung, Revision, Titel, Text und Szenarien sowie Baseline-Bezeichnung, Commit und Unterschriftsfeld

#### Scenario: Änderungen gegenüber der vorigen Baseline
- **WHEN** es eine frühere Baseline mit gültigem Freigabedatensatz gibt
- **THEN** enthält das Dokument zusätzlich die Änderungen gegenüber dieser Baseline

#### Scenario: Nicht committete Änderungen
- **WHEN** das Arbeitsverzeichnis nicht committete Änderungen hat
- **THEN** trägt das Dokument sichtbar den Vermerk „Entwurf – nicht freigabefähig“

### Requirement: Baseline nur mit belegter Freigabe
Die Prüfung SHALL jeden Git-Tag `baseline/*` als Befund melden, zu dem unter `freigaben/` kein Freigabedatensatz vorliegt, dessen Freigabedatensatz einen anderen Commit nennt als den, auf den der Tag zeigt, oder dessen genanntes Freigabedokument fehlt.

`req~baseline-belegt~1`

Needs: impl, utest, itest

#### Scenario: Tag ohne Freigabedatensatz
- **WHEN** der Tag `baseline/1.0` existiert und kein Freigabedatensatz ihn nennt
- **THEN** meldet die Prüfung einen Befund mit dem Namen des Tags und endet mit Rückgabewert 1

#### Scenario: Verschobener Tag
- **WHEN** der Freigabedatensatz einen anderen Commit nennt als den, auf den der Tag zeigt
- **THEN** meldet die Prüfung einen Befund, der beide Commits nennt

#### Scenario: Fehlendes Freigabedokument
- **WHEN** die im Freigabedatensatz genannte Datei nicht neben dem Datensatz liegt
- **THEN** meldet die Prüfung einen Befund, der Datensatz und Datei nennt

#### Scenario: Belegte Baseline
- **WHEN** Tag, Freigabedatensatz und Dokument zusammenpassen
- **THEN** meldet die Prüfung zu dieser Baseline keinen Befund

### Requirement: Änderungsprotokoll zwischen zwei Ständen
Der Generator SHALL für zwei Git-Stände ein Änderungsprotokoll als HTML und CSV erzeugen, das jede Anforderung als neu, geändert (mit alter und neuer Revision) oder entfallen ausweist und unveränderte Anforderungen nur zählt.

`req~aenderungen-zwischen-staenden~1`

Needs: impl, utest, itest

#### Scenario: Neue, geänderte und entfallene Anforderung
- **WHEN** zwischen `baseline/1.0` und dem aktuellen Stand eine Anforderung hinzukam, eine von Revision 1 auf 2 stieg und eine entfiel
- **THEN** führt das Protokoll sie als neu, geändert (1 → 2) und entfallen auf und zählt die übrigen als unverändert

#### Scenario: Arbeitsverzeichnis bleibt unberührt
- **WHEN** das Protokoll gegen einen älteren Stand erzeugt wird
- **THEN** sind danach im Arbeitsverzeichnis keine Dateien verändert

### Requirement: Textänderung ohne Revisionssprung wird sichtbar
Der Generator SHALL eine Anforderung, deren Titel, Text, Needs-Zeile oder Szenarien sich zwischen zwei Ständen geändert haben, deren Revision aber gleich geblieben ist, im Änderungsprotokoll gesondert als „Text geändert, Revision gleich“ ausweisen.

`req~revision-ohne-sprung~1`

Needs: impl, utest

#### Scenario: Umformulierung
- **WHEN** der Text einer Anforderung geändert wurde und die Revision gleich blieb
- **THEN** steht die Anforderung im Protokoll unter „Text geändert, Revision gleich“

#### Scenario: Nur Leerraum geändert
- **WHEN** sich nur Zeilenumbrüche oder Leerzeichen geändert haben
- **THEN** gilt die Anforderung als unverändert

### Requirement: Abnahmeprotokoll aus demselben Lauf wie die Matrix
Der Generator SHALL ein Abnahmeprotokoll erzeugen, das Projekt, Baseline, Commit und die Zusammenfassung der im selben Lauf erzeugten Nachweismatrix nennt, jede nicht erfüllte oder nicht geprüfte Anforderung als offenen Punkt aufführt und Felder für weitere Mängel, die Abnahmeerklärung und die Unterschriften beider Seiten enthält.

`req~abnahmeprotokoll~1`

Needs: impl, utest

#### Scenario: Offene Punkte
- **WHEN** die Matrix eine Anforderung als „nicht erfüllt“ und eine als „nicht geprüft“ ausweist
- **THEN** stehen beide mit Kennung, Titel und Ergebnis als offene Punkte im Protokoll

#### Scenario: Gleicher Stand wie die Matrix
- **WHEN** das Abnahmeprotokoll erzeugt wird
- **THEN** wird im selben Lauf die Nachweismatrix geschrieben, und beide nennen denselben Commit und Zeitpunkt

### Requirement: Kein abnahmefähiges Protokoll ohne sauberen, freigegebenen Stand
Das Abnahmeprotokoll SHALL sichtbar den Vermerk „Entwurf – nicht abnahmefähig“ tragen, wenn das Arbeitsverzeichnis nicht committete Änderungen hat oder die genannte Baseline keinen gültigen Freigabedatensatz hat.

`req~abnahme-vorbehalt~1`

Needs: impl, utest

#### Scenario: Baseline ohne Freigabe
- **WHEN** das Protokoll für eine Baseline erzeugt wird, zu der kein gültiger Freigabedatensatz vorliegt
- **THEN** trägt es den Vermerk und nennt den Grund

#### Scenario: Sauberer, freigegebener Stand
- **WHEN** alles committet ist und die Baseline einen gültigen Freigabedatensatz hat
- **THEN** trägt das Protokoll keinen Entwurfsvermerk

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
