# pruefzeugnis Specification

## Purpose

Das Prüfzeugnis zeigt Dritten, was ein Release belegt hat: als PDF für Menschen und als Bericht mit Prüfsumme
für Werkzeuge und KI-Assistenten. Es entsteht im selben Lauf wie Nachweismatrix und Abnahmeprotokoll.

## Requirements

### Requirement: Maschinenlesbarer Bericht
`req~pruefzeugnis-bericht~2`

Verbindlichkeit: MUST

Der Befehl `python -m nachweis abnahme` schreibt im selben Lauf wie Nachweismatrix und Abnahmeprotokoll den Bericht `pruefzeugnis.json` in der Formatversion 2 mit Werkzeugversion, Projektangaben, Stand mit Vorbehalten, Zusammenfassung und je Anforderung Kennung, Revision, Titel, Bereich, Stufe, Sichtbarkeit, Ergebnis und Belegen mit Art, Name, Ergebnis und geprüfter Version.

Needs: impl, utest

#### Scenario: Derselbe Stand wie die Matrix
- **WHEN** `python -m nachweis abnahme` läuft
- **THEN** nennen Bericht und Matrix denselben Commit und Zeitpunkt, und der Bericht enthält jede Anforderung der Matrix mit demselben Ergebnis und demselben Bereich

#### Scenario: Bereich
- **WHEN** die Legende `SEC = "Security"` enthält und eine Anforderung den Kurznamen `SEC-0001` trägt
- **THEN** nennt der Bericht bei ihr den Bereich „Security“, und ohne Legende ist der Bereich jeder Anforderung leer

#### Scenario: Interne Anforderung
- **WHEN** eine Anforderung die Zeile `Sichtbarkeit: intern` trägt
- **THEN** steht sie im Bericht und ist dort als intern gekennzeichnet

#### Scenario: Stand mit Vorbehalt
- **WHEN** es keine Baseline gibt, die Baseline keinen gültigen Freigabedatensatz hat oder nicht committete Änderungen bestehen
- **THEN** kennzeichnet der Bericht den Stand als Entwurf und nennt die Gründe mit demselben Wortlaut wie das Abnahmeprotokoll

### Requirement: Format des Berichts beschrieben
`req~pruefzeugnis-format~1`

Verbindlichkeit: MUST

Die Konventionen beschreiben jedes Feld des Berichts mit seiner Bedeutung und das Verfahren der Prüfsumme, und der Bericht enthält genau die dort beschriebenen Felder.

Needs: impl, utest

#### Scenario: Feldliste
- **WHEN** ein Test die Feldnamen aus `docs/konventionen.md` liest und mit den Feldern eines erzeugten Berichts vergleicht
- **THEN** stimmen beide überein, und ein Feld nur im Bericht oder nur in der Beschreibung lässt den Test scheitern

#### Scenario: Konventionen in beiden Fassungen
- **WHEN** die Konventionen im Repository und die Vorlage für `python -m nachweis init` verglichen werden
- **THEN** sind sie byte-gleich

### Requirement: Prüfsumme macht Änderungen erkennbar
`req~pruefzeugnis-pruefsumme~1`

Verbindlichkeit: MUST

Der Bericht trägt eine SHA-256-Prüfsumme über seinen übrigen Inhalt in kanonischer Form, und der Befehl `python -m nachweis sichte` meldet, ob sie zum Inhalt passt.

Needs: impl, utest

#### Scenario: Unveränderter Bericht
- **WHEN** `python -m nachweis sichte` einen unveränderten Bericht liest
- **THEN** meldet er „Prüfsumme: passt“ und endet mit 0

#### Scenario: Wert von Hand geändert
- **WHEN** in einem Bericht ein Wert geändert ist, etwa das Ergebnis einer Anforderung
- **THEN** meldet `python -m nachweis sichte`, dass die Prüfsumme nicht passt, nennt den Wert im Bericht und den berechneten und endet mit 1

#### Scenario: Nur anders formatiert
- **WHEN** ein Bericht mit anderem Einzug oder anderer Reihenfolge der Felder gespeichert ist
- **THEN** passt die Prüfsumme weiter

### Requirement: Bericht sichten
`req~pruefzeugnis-sichten~2`

Verbindlichkeit: MUST

Der Befehl `python -m nachweis sichte <datei>` gibt Projekt, Werkzeugversion, Formatversion, Prüfsumme, Stand, Abnahmefähigkeit mit Vorbehalten, Zusammenfassung, offene Anforderungen, begründete Abweichungen und Hinweise eines Berichts der Formatversion 1 oder 2 in fester Reihenfolge aus und endet mit 2, wenn die Datei kein Bericht in einer dieser Formatversionen ist.

Needs: impl, utest

#### Scenario: Offene Anforderung
- **WHEN** ein Bericht eine nicht erfüllte Anforderung enthält
- **THEN** nennt die Ausgabe sie unter „Offen“ mit Kennung, Revision, Titel und Ergebnis

#### Scenario: Begründete Abweichung
- **WHEN** ein Bericht eine Anforderung mit dem Ergebnis „begründet nicht umgesetzt“ enthält
- **THEN** nennt die Ausgabe sie unter „Begründete Abweichungen“ mit Begründung, Methode, Prüfer und Datum

#### Scenario: Bericht der Formatversion 1
- **WHEN** der Befehl einen unveränderten Bericht der Formatversion 1 liest, der je Anforderung kein Feld `bereich` hat
- **THEN** prüft er ihn nach den Feldern der Formatversion 1, meldet „Prüfsumme: passt“ und endet mit 0

#### Scenario: Feld der Formatversion 2 fehlt
- **WHEN** ein Bericht die Formatversion 2 nennt und einer Anforderung das Feld `bereich` fehlt
- **THEN** endet der Befehl mit 2 und nennt das fehlende Feld

#### Scenario: Unbekannte Formatversion
- **WHEN** die Formatversion des Berichts größer ist als die höchste, die das Werkzeug kennt
- **THEN** endet der Befehl mit 2, und die Meldung nennt beide Versionen

#### Scenario: Kein Bericht
- **WHEN** die Datei fehlt, kein JSON enthält oder ein Pflichtfeld fehlt
- **THEN** endet der Befehl mit 2 und nennt Datei und Grund

### Requirement: Prüfzeugnis als PDF
`req~pruefzeugnis-pdf~2`

Verbindlichkeit: MUST

Der Befehl `python -m nachweis abnahme` schreibt im selben Lauf die PDF `pruefzeugnis.pdf` mit Deckblatt, Zusammenfassung, offenen Punkten, begründeten Abweichungen und je Anforderung Bereich, Ergebnis und Belegen; das Deckblatt nennt Projekt, Baseline, Commit, Zeitpunkt, Werkzeugversion und die Prüfsumme des Berichts aus demselben Lauf.

Needs: impl, utest

#### Scenario: Entwurf
- **WHEN** der Stand einen Vorbehalt hat
- **THEN** steht auf dem Deckblatt „Entwurf – nicht abnahmefähig“ mit den Gründen und auf jeder Seite der Vermerk „Entwurf“, und bei einem Stand ohne Vorbehalt steht keiner der beiden Vermerke in der PDF

#### Scenario: Offenes zuerst
- **WHEN** eine Anforderung offen ist
- **THEN** steht sie unter den offenen Punkten vor dem Teil mit den einzelnen Anforderungen

#### Scenario: Bereich je Anforderung
- **WHEN** der Bericht bei einer Anforderung den Bereich „Security“ nennt
- **THEN** steht „Security“ in der PDF bei dieser Anforderung, und bei leerem Bereich steht dort keine Angabe zum Bereich

#### Scenario: Prüfsumme auf dem Deckblatt
- **WHEN** Bericht und PDF im selben Lauf entstehen
- **THEN** enthält der Text der PDF die Prüfsumme des Berichts

#### Scenario: Deutsche Zeichen
- **WHEN** eine Anforderung Umlaute, „Anführungszeichen“ oder das Zeichen → enthält
- **THEN** gibt der Text der PDF Umlaute und Anführungszeichen unverändert wieder und → als „->“

### Requirement: Prüfzeugnis für Menschen lesbar
`req~pruefzeugnis-lesbar~1`

Verbindlichkeit: MUST

Ein Mensch ohne Kenntnis des Werkzeugs entnimmt der PDF, für welchen Stand sie gilt, ob dieser abnahmefähig ist und warum nicht, was offen ist und womit jede Anforderung belegt ist.

Needs: insp

#### Scenario: Sichtung durch einen Menschen
- **WHEN** ein Mensch die PDF dieses Repositorys aus der CI und die des Beispielprojekts sichtet
- **THEN** findet er diese Angaben ohne Erklärung, kein Text ist abgeschnitten, und Umlaute stehen richtig
