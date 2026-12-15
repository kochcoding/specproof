# Design

## Grundlage: das Muster

Ein Prototyp setzte am 15.12.2026 drei echte Berichte neu: das Beispiel abnahmefähig, dieses Repository als
Entwurf mit 73 Anforderungen und das Beispiel mit einer nicht erfüllten Anforderung. Dazu kamen Fassungen
mit zwei Logos, einem Logo, ohne Logo und mit eigener Kopf- und Fußzeile. Lukas hat sie gesehen und
freigegeben. Seine Rückmeldungen sind eingearbeitet: Gruppenüberschriften deutlicher, beide Logos, Kopf- und
Fußzeile. Die Umsetzung übernimmt den Prototyp nach `pdf.py`. Technik bleibt nach ADR 0003: ReportLab, A4
hoch, Vera eingebettet, `invariant=1`.

## Aufbau der PDF

**Deckblatt**

1. Logozeile, wenn Logos eingestellt sind (siehe unten).
2. „PRÜFZEUGNIS“, der Projektname groß, darunter die Parteien.
   - Normal: „Auftraggeber X · Auftragnehmer Y“.
   - Bei gleichem Namen: „Auftraggeber und Auftragnehmer: X“.
   - Ohne Angabe: „Auftraggeber und Auftragnehmer nicht angegeben“.
3. **Urteil** in zwei Zeilen, jede mit Symbol, farbiger Fläche und Randstrich:
   - Anforderungen:
     - „Alle 6 Anforderungen abgeschlossen“, wenn nichts offen ist.
     - Sonst „1 von 6 Anforderungen offen“: Kreuz, wenn etwas nicht erfüllt ist; Ring, wenn nur etwas nicht
       geprüft ist.
     - Darunter die Zählung, etwa „4 erfüllt · 1 begründet nicht umgesetzt · 1 optional“.
   - Stand:
     - „Abnahmefähiger Stand“ mit dem Satz „Die Baseline … ist vom Auftraggeber freigegeben, und der geprüfte
       Stand ist vollständig committet.“
     - Oder „Entwurf – nicht abnahmefähig“ mit den Vorbehalten im selben Wortlaut wie im Abnahmeprotokoll.
   - Getrennt, weil das Werkzeug nicht über die Abnahme entscheidet: Ein abnahmefähiger Stand mit offenen
     Anforderungen ist möglich.
4. **Soll · Ist · Geprüft am** in drei Spalten:
   - Soll: Baseline oder „keine Baseline“.
   - Ist: Tags, je eine Zeile, dann „Commit …“; ohne Tag der Zusatz „ohne Tag“.
   - Geprüft am: „15.12.2026, 14:43 Uhr“, darunter „Zeitzone UTC+1 · erzeugt mit nachweis 1.5.0“.
   - Unter Soll und Ist steht je die Erklärzeile aus 1.4.0.
5. **Ergebnis je Anforderung:** fünf Kacheln mit Zahl, Symbol und Wort. Eine Null steht blass.
6. **Offene Punkte:** höchstens acht Zeilen mit Kennung, Titel und Ergebnis, dann „… und n weitere, alle in der
   Übersicht“. Ohne offene Punkte steht ein Satz.
7. **Über dieses Dokument:** ein kurzer Absatz, die Dokument-ID und die volle Prüfsumme.

**Übersicht** (neue Seite)

- Eine Zeile je Anforderung mit Kennung, Titel (mit „(intern)“), Stufe, Zahl der Belege und Ergebnis.
- Mit Legende und `nach_bereich = true` gruppiert nach Bereich, in der Reihenfolge des Berichts. Die Gruppe
  steht als Band mit Kürzel und Bereich, etwa „FNC Funktion“, rechts „3 von 4 abgeschlossen“.
- Über der Tabelle ein Satz zum Testlauf: „Alle automatischen Tests stammen aus einem Lauf auf v1.0.0 ·
  Commit … am 15.12.2026.“

**Begründete Abweichungen:** je Abweichung Kennung und Titel, die Begründung, dann Methode, Datei, Prüfer,
Datum und geprüfte Version. Danach der Satz zu den optionalen Anforderungen.

**Anforderungen im Einzelnen** (neue Seite, nur mit `einzelheiten = true`)

- Je Anforderung eine Kopfzeile mit Kennung, Titel und Ergebnis.
- Darunter Bereich, Stufe und „intern“.
- Dann zwei Tabellen:
  - Automatische Tests (`utest`, `itest`, `negtest`): Art und Name, Ergebnis.
  - Manuelle Nachweise: Art und Datei, Ergebnis, geprüfte Version, Datum, Prüfer.
- Ohne Belege steht ein Satz.

**Hinweise**, wenn der Bericht welche hat.

**Kopf- und Fußzeile**

| Bereich | Inhalt |
|---|---|
| Kopfzeile (ab Seite 2) | links „Prüfzeugnis <Projekt>“, rechts „abnahmefähiger Stand“ oder rot „ENTWURF – nicht abnahmefähig“ |
| Fußzeile (jede Seite) | links bei Entwurf rot „ENTWURF“, dann Tags, Commit und Dokument-ID; rechts „Seite n von m“ |
| Eigene Kopfzeile | eine Zeile darüber, mittig, auf jeder Seite |
| Eigene Fußzeile | eine Zeile darunter, mittig, auf jeder Seite |

**Schreibweisen**

- **Kennung:** `<Kurzname> Rev. <Revision>`, ohne `req~`, etwa „SAF-0001 Rev. 1“ oder „alarm Rev. 1“. Überall
  gleich: Deckblatt, Übersicht, Abweichungen, Einzelheiten.
- **Zeitpunkt:** aus dem ISO-Wert des Berichts, `TT.MM.JJJJ, HH:MM Uhr`. Die Zeitzone steht als „UTC“ oder
  „UTC+1“, mit Minuten nur, wenn es welche gibt. Ein Wert, der sich nicht lesen lässt, steht unverändert.
- **Dokument-ID:** die ersten zwölf Hexadezimalzeichen der Prüfsumme, ohne `sha256:`. Sie lassen sich in der
  vollen Prüfsumme wiederfinden.

**Symbole:** Vera hat keine Zeichen dafür, deshalb zeichnet die PDF Formen.

| Ergebnis | Form | Farbe |
|---|---|---|
| erfüllt, bestanden | Haken im vollen Kreis | Grün |
| nicht erfüllt, nicht bestanden | Kreuz im vollen Kreis | Rot |
| nicht geprüft, kein Ergebnis, übersprungen, veraltet | Ring | Ocker |
| begründet nicht umgesetzt, nicht umsetzbar | Strich im vollen Kreis | Blaugrau |
| optional | gestrichelter Ring | Hellgrau |

Ein Ergebnis, das die Tabelle nicht kennt, bekommt das Kreuz. Das Wort steht immer daneben.

## Einstellungen

```toml
[projekt]
logo_auftraggeber  = "docs/logos/muster-gmbh.png"   # PNG oder JPG, Pfad ab der Wurzel; leer = kein Logo
logo_auftragnehmer = "docs/logos/beispiel.png"

[pruefzeugnis]
kopfzeile    = ""      # eine Zeile Klartext auf jeder Seite, etwa „Vertraulich“; höchstens 100 Zeichen
fusszeile    = ""      # etwa eine Auftrags- oder Bestellnummer
nach_bereich = true    # Übersicht nach Bereich gruppieren; wirkt nur mit Legende [kuerzel]
einzelheiten = true    # Teil „Anforderungen im Einzelnen“; false = Deckblatt, Übersicht, Abweichungen
```

- Fehlt eine Einstellung, gilt die Vorgabe aus dem Beispiel oben. Ein Projekt ohne die neuen Einstellungen
  bekommt die neue PDF ohne Logos und ohne eigene Zeilen.
- **Logos:**
  - Nur auf dem Deckblatt, je in einem Feld von 50 × 16 mm, ohne Verzerrung.
  - Zwei verschiedene: Auftraggeber links, Auftragnehmer rechts, darunter klein die Rolle.
  - Dasselbe Bild: einmal, rechts, ohne Rolle. Verglichen wird der Inhalt der Dateien, nicht der Pfad.
  - Nur eines: rechts, mit Rolle.
- **Nicht im Bericht:** Logos, Kopf- und Fußzeile und die Schalter sind Gestaltung. Mit und ohne
  Einstellungen hat der Bericht dieselbe Prüfsumme. Die PDF entsteht damit aus dem Bericht und der Gestaltung
  aus `nachweis.toml`.
- **Prüfung** in `python -m nachweis pruefen`, je ein Befund mit Datei und Zeile:
  - Logodatei fehlt: „Logo … nicht gefunden“.
  - Datei ist kein PNG oder JPG, erkannt an den ersten Bytes: „Logo … ist kein PNG oder JPG“.
  - `kopfzeile` oder `fusszeile` ist kein Text, hat mehr als 100 Zeichen oder einen Zeilenumbruch.
  - `nach_bereich` oder `einzelheiten` ist kein Wahrheitswert.
- **Zur Laufzeit von `abnahme`:** Ein Fehler in einer Einstellung lässt die PDF nicht scheitern. Sie entsteht
  ohne die fehlerhafte Angabe, und `abnahme` nennt den Grund. Die Prüfung ist der Ort für den Befund.

## Tags

- **Ermitteln:** `git tag --points-at HEAD`, ohne Tags `baseline/*`, sortiert. Ohne Git oder ohne Tag ist die
  Liste leer.
- **In `Stand`:** neues Feld `tags: tuple[str, ...]`.
- **CI:** Die CI holt mit `fetch-depth: 0` alle Tags (EIN-0003). Beim Ereignis `release` ist `HEAD` der Commit
  des Tags.
- **Bericht:** `stand.tags`, Liste von Texten, Pflichtfeld der Formatversion 2.
  - Formatversion 2 ist noch nicht veröffentlicht, deshalb kein Sprung auf 3. Ein Bericht, den `main` zwischen
    #41 und diesem Vorschlag erzeugt hat, ist nach der Umsetzung nicht mehr lesbar. Er ist nie an einem
    Release erschienen.
  - Die Konventionen sagen künftig: „Formatversion 1 (bis 1.4.0) hat dieselben Felder ohne
    `anforderungen[].bereich` und `stand.tags`.“
- **`sichte`:**
  - Die Zeile Stand heißt „Stand: Baseline baseline/1.0 · Commit 4c1da1885630 (v1.0.0) · …“, mehrere Tags
    durch Komma getrennt.
  - Ohne Tag: „· Commit … (kein Tag) · …“.
  - Bei Formatversion 1: „· Commit … (Tag nicht im Bericht, Formatversion 1) · …“.
- **Matrix (HTML) und Abnahmeprotokoll:** im Kopf „Commit 4c1da1885630 (v1.0.0)“. Die CSV hat keinen Kopf mit
  dem Stand und bleibt, wie sie ist.

## Release-Anhang

`ci --release-anhang` nennt bei abnahmefähigem Stand fünf Dateien in fester Reihenfolge: `pruefzeugnis.pdf`,
`pruefzeugnis.json`, `abnahmeprotokoll.html`, `nachweismatrix.html`, `nachweismatrix.csv`. Der Baustein lädt
die Liste unverändert hoch. Die Bedingungen und Gründe aus EIN-0014 bleiben.

## Sichtung eines Bestandteils (Skill)

- **Abgleich:** Die Version der Stückliste stimmt mit dem Bericht überein, wenn ein Tag gleich der Version
  ist, mit oder ohne vorangestelltes „v“.
- **Zeilen der Zusammenfassung:**
  - `Bestandteil: <name> <version> (Commit <commit>, Tag <tags | kein Tag>)`
  - `Stückliste: stimmt überein | weicht ab: <was> | kein Eintrag`
- **Ohne Tag** oder bei Formatversion 1:
  - Die Zeile Stückliste lautet „weicht ab: Version nicht belegt“.
  - Unter Auffälligkeiten steht „Bericht nennt keinen Tag“.
- **Beispiel im Skill:** Das Sensormodul (Formatversion 1, kein Tag) zeigt genau diesen Fall. Der Test, dass
  das Beispiel zum Bericht passt, bleibt.

## Skill: Einstellungen

- **Neuer Abschnitt „Einstellungen“:**
  - Eine Tabelle mit jeder Einstellung aus den Vorlagen: Abschnitt, Name, Bedeutung, Beispiel.
  - Dazu die Regel: Einstellungen ändert der Assistent in `nachweis.toml` und committet sie.
  - Danach `python -m nachweis pruefen`.
- **Test:** Jeder Schlüssel aus `nachweis.toml.vorlage` und `nachweis-ohne-code.toml.vorlage`, auch
  auskommentierte, steht in dieser Tabelle. Die Einträge von `[kuerzel]` zählen als eine Einstellung.
- **Vorlagen:** Beide bekommen `[pruefzeugnis]` mit den Vorgaben und in `[projekt]` die beiden Logozeilen,
  leer, mit Kommentar.

## Tests

- **PDF-Text** wie bisher mit pypdf: Urteil, Soll und Ist mit Tag, Zeitpunkt, Kennung in einer Schreibweise,
  Dokument-ID auf jeder Seite, eigene Zeilen auf jeder Seite.
- **Gegenproben:**
  - Ohne Tag steht „ohne Tag“.
  - Ein Stand ohne Vorbehalt zeigt keinen Entwurfsvermerk.
  - Mit `einzelheiten = false` fehlt „Anforderungen im Einzelnen“.
- **Logos:** Bilder je Seite über pypdf (`page.images`).
  - Zwei verschiedene Logos: zwei Bilder auf Seite 1.
  - Dasselbe Bild unter zwei Pfaden: eines.
  - Ohne Logo: keines.
  - Ab Seite 2: kein Bild.
- **Symbole:** Die Zuordnung Ergebnis → Form ist eine Tabelle im Code. Der Test verlangt fünf verschiedene
  Formen für die fünf Ergebnisse einer Anforderung, und jedes Wort steht im Text.
- **Bericht unverändert:** Die Prüfsumme ist mit und ohne Gestaltung gleich.
- **Formatversion 1:** Die PDF des Beispiel-Bestandteils entsteht ohne Fehler, ohne Bereich und mit „Tag nicht
  im Bericht“.

## Reihenfolge in der Umsetzung

1. Tags in Stand, Bericht, `sichte`, Matrix und Protokoll.
2. Release-Anhang.
3. Einstellungen lesen und prüfen.
4. PDF.
5. Skill, Vorlagen, Konventionen und README.
6. Beispiel-PDF neu setzen.

Version, Changelog und Mutationsvermerk kommen in den PR, der 1.5.0 abschließt, nach #43.

## Nachweise durch einen Menschen

PRZ-0006 Revision 2 verlangt eine neue Inspektion (`insp`). Bis sie vorliegt, meldet `pruefen` eine Lücke,
und die CI des PR der Umsetzung ist rot. Wie bei 1.4.0 sichtet Lukas deshalb im offenen PR:

- die PDF dieses Repositorys aus dem CI-Artefakt des PR,
- die des Beispielprojekts,
- eine mit beiden Logos und eigener Kopf- und Fußzeile.

Danach legt er den Datensatz `nachweise/in-02-pruefzeugnis-gestaltung.toml` in diesem PR an, vor dem Merge.
