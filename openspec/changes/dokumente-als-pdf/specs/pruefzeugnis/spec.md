## ADDED Requirements

### Requirement: Wortlaut im Prüfzeugnis
`req~PRZ-0010~1`

Verbindlichkeit: MUST

Der Bericht `pruefzeugnis.json` nennt je Anforderung ihre Aussage, die verlangten Nachweisarten und die Szenarien mit ihren Schritten, und die PDF zeigt sie in den Einzelheiten jeder Anforderung vor den Belegen; fehlen diese Angaben im Bericht, steht dort „Wortlaut nicht im Bericht“.

Needs: impl, utest

#### Scenario: Wortlaut in den Einzelheiten
- **WHEN** eine Anforderung mit Aussage, `Needs: impl, utest` und einem Szenario im Bericht steht
- **THEN** zeigen ihre Einzelheiten in der PDF die Aussage, „Umsetzung, automatischer Test“ und das Szenario mit `WHEN` und `THEN`, danach die Belege

#### Scenario: Wortlaut im Bericht
- **WHEN** `python -m nachweis abnahme` läuft
- **THEN** nennt der Bericht bei jeder Anforderung Aussage, Nachweisarten und Szenarien, und die Prüfsumme deckt sie ab

#### Scenario: Bericht der Formatversion 1
- **WHEN** die PDF aus einem Bericht der Formatversion 1 entsteht
- **THEN** steht in den Einzelheiten jeder Anforderung „Wortlaut nicht im Bericht“

#### Scenario: Ohne Einzelheiten
- **WHEN** `einzelheiten = false` gesetzt ist
- **THEN** enthält die PDF keinen Wortlaut, und der Bericht enthält ihn weiterhin

### Requirement: Auszug ohne interne Anforderungen
`req~PRZ-0011~1`

Verbindlichkeit: MUST

Mit `interne = false` im Abschnitt `[pruefzeugnis]` lassen Bericht und PDF des Prüfzeugnisses jede Anforderung mit `Sichtbarkeit: intern` weg, zählen nur die übrigen und vermerken „Auszug ohne interne Anforderungen“ ohne deren Anzahl; Freigabedokument, Abnahmeprotokoll und Nachweismatrix bleiben vollständig.

Needs: impl, utest

#### Scenario: Auszug für den Kunden
- **WHEN** von fünf Anforderungen eine die Zeile `Sichtbarkeit: intern` trägt und `interne = false` gesetzt ist
- **THEN** nennen Bericht und PDF vier Anforderungen, die Zusammenfassung zählt vier, und das Deckblatt trägt den Vermerk ohne Anzahl

#### Scenario: Ohne Einstellung
- **WHEN** `interne` fehlt oder `true` ist
- **THEN** enthalten Bericht und PDF alle fünf Anforderungen, die interne gekennzeichnet, und keinen Vermerk

#### Scenario: Übrige Dokumente vollständig
- **WHEN** `interne = false` gesetzt ist
- **THEN** enthalten Freigabedokument, Abnahmeprotokoll und Nachweismatrix alle fünf Anforderungen

#### Scenario: Auszug im Bericht erkennbar
- **WHEN** ein Bericht als Auszug entstanden ist
- **THEN** kennzeichnet er sich selbst als Auszug, und `python -m nachweis sichte` nennt „Auszug ohne interne Anforderungen“

## MODIFIED Requirements

### Requirement: Prüfzeugnis für Menschen lesbar
`req~PRZ-0006~3`

Verbindlichkeit: MUST

Ein Mensch ohne Kenntnis des Werkzeugs erkennt an jedem der vier Dokumente, was es ist und für welchen Stand es gilt, und entnimmt dem Prüfzeugnis, ob die Anforderungen abgeschlossen sind, ob der Stand abnahmefähig ist und warum nicht, was offen ist und was jede Anforderung verlangt und womit sie belegt ist.

Needs: insp

#### Scenario: Sichtung durch einen Menschen
- **WHEN** ein Mensch die vier Dokumente des Beispielprojekts, das Prüfzeugnis dieses Repositorys aus der CI und ein Dokument mit beiden Logos und eigener Kopf- und Fußzeile sichtet
- **THEN** findet er diese Angaben ohne Erklärung, kein Text ist abgeschnitten oder überdeckt, und Umlaute stehen richtig

### Requirement: Gestaltung einstellbar
`req~PRZ-0008~2`

Verbindlichkeit: MUST

Ein Projekt legt in `nachweis.toml` für alle Dokumente die Logos von Auftraggeber und Auftragnehmer und je eine eigene Kopf- und Fußzeile fest und für das Prüfzeugnis die Gruppierung der Übersicht nach Bereich und den Teil mit den Einzelheiten; die festen Angaben von Kopf- und Fußzeile bleiben, und keine dieser Einstellungen ändert den Bericht.

Needs: impl, utest

#### Scenario: Ohne Einstellungen
- **WHEN** `nachweis.toml` keine dieser Einstellungen enthält
- **THEN** entstehen die Dokumente ohne Logos und ohne eigene Zeilen, und das Prüfzeugnis hat eine gruppierte Übersicht und Einzelheiten

#### Scenario: Zwei Logos
- **WHEN** `logo_auftraggeber` und `logo_auftragnehmer` im Abschnitt `[projekt]` auf zwei verschiedene Bilder zeigen
- **THEN** zeigt die erste Seite jedes Dokuments beide, das des Auftraggebers links und das des Auftragnehmers rechts, je mit der Rolle darunter, und keine andere Seite zeigt ein Logo

#### Scenario: Dasselbe Logo
- **WHEN** beide Einstellungen auf Bilder mit gleichem Inhalt zeigen, auch unter verschiedenen Pfaden
- **THEN** zeigt die erste Seite das Bild einmal und ohne Rolle

#### Scenario: Gleicher Name
- **WHEN** Auftraggeber und Auftragnehmer denselben Namen haben
- **THEN** nennt die erste Seite jedes Dokuments „Auftraggeber und Auftragnehmer:“ mit diesem Namen

#### Scenario: Eigene Kopf- und Fußzeile
- **WHEN** `kopfzeile` und `fusszeile` im Abschnitt `[projekt]` gesetzt sind
- **THEN** stehen beide auf jeder Seite jedes Dokuments, und Stand, Seitenzahl, beim Prüfzeugnis die Dokument-ID und bei einem Entwurf der Vermerk stehen weiter in Kopf- und Fußzeile

#### Scenario: Ohne Einzelheiten
- **WHEN** `einzelheiten = false` gesetzt ist
- **THEN** fehlt im Prüfzeugnis der Teil „Anforderungen im Einzelnen“, und Deckblatt, Übersicht und begründete Abweichungen bleiben

#### Scenario: Ohne Gruppierung
- **WHEN** `nach_bereich = false` gesetzt ist und die Anforderungen Bereiche haben
- **THEN** steht die Übersicht des Prüfzeugnisses als eine Tabelle ohne Gruppenüberschriften

#### Scenario: Bericht unverändert
- **WHEN** derselbe Stand einmal mit und einmal ohne diese Einstellungen erzeugt wird
- **THEN** haben beide Berichte dieselbe Prüfsumme

### Requirement: Einstellungen der PDF geprüft
`req~PRZ-0009~2`

Verbindlichkeit: MUST

Der Befehl `python -m nachweis pruefen` meldet mit Datei und Zeile eine Logodatei, die fehlt oder kein PNG oder JPG ist, eine eigene Kopf- oder Fußzeile, die kein Text ist, mehr als 100 Zeichen oder einen Zeilenumbruch hat, und einen Schalter des Prüfzeugnisses, der kein Wahrheitswert ist; `abnahme` und `freigabe` setzen die Dokumente dann ohne die fehlerhafte Angabe und nennen den Grund.

Needs: impl, utest

#### Scenario: Logo fehlt
- **WHEN** `logo_auftraggeber` auf eine Datei zeigt, die es nicht gibt
- **THEN** meldet die Prüfung einen Befund mit dem Pfad

#### Scenario: Kein Bild
- **WHEN** ein Logo auf eine Datei zeigt, die weder mit der Kennung von PNG noch mit der von JPG beginnt
- **THEN** meldet die Prüfung einen Befund „ist kein PNG oder JPG“

#### Scenario: Zu lange Zeile
- **WHEN** `fusszeile` 101 Zeichen hat oder einen Zeilenumbruch enthält
- **THEN** meldet die Prüfung einen Befund, und mit 100 Zeichen ohne Umbruch keinen

#### Scenario: Schalter kein Wahrheitswert
- **WHEN** `einzelheiten = "nein"` oder `interne = "nein"` gesetzt ist
- **THEN** meldet die Prüfung einen Befund, der `true` oder `false` verlangt

#### Scenario: Abnahme trotz fehlerhafter Einstellung
- **WHEN** ein Logo fehlt und `python -m nachweis abnahme` läuft
- **THEN** entstehen die Dokumente ohne dieses Logo, und die Ausgabe nennt den Grund
