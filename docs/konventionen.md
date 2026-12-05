# Konventionen

Verbindlich für jedes Projekt, das dieses Werkzeug nutzt. `python -m nachweis pruefen` setzt Kennung,
`Needs:`-Zeile und Eindeutigkeit (Abschnitt 2), die Verknüpfungen (Abschnitte 4 und 5) und die
Baseline-Regel (Abschnitt 7) durch; die Struktur aus Abschnitt 1 prüft `openspec validate --strict`.
`python -m nachweis ci` führt beides aus.

## 1. Anforderungen schreiben (OpenSpec)

- Anforderungen stehen in `openspec/specs/<faehigkeit>/spec.md`, dem **gültigen Stand**. Änderungen laufen
  als Vorschlag unter `openspec/changes/<name>/` und gehen beim Archivieren in den gültigen Stand über.
- Text auf Deutsch. Die Überschriften der Struktur und das Schlüsselwort **SHALL** bleiben englisch, weil
  OpenSpec sie prüft. `SHALL` heißt „muss“.
- Satzmuster nach EARS: immer gültig („Das System SHALL …“), ereignisgesteuert („Wenn …, SHALL …“),
  zustandsgesteuert („Solange …, SHALL …“), unerwünschtes Verhalten („Falls …, dann SHALL …“).
- Jede Anforderung hat mindestens ein Szenario (`#### Scenario:` mit **WHEN**/**THEN**). Das Szenario ist
  das Abnahmekriterium.

## 2. Kennung und Nachweisarten

Direkt unter dem SHALL-Satz, jeweils auf eigener Zeile:

    ### Requirement: Alarm bei Übertemperatur
    Wenn die gemessene Temperatur 28 °C überschreitet, SHALL das Gerät einen Alarm auslösen.

    `req~alarm~1`

    Needs: impl, utest

- **Kennung** = `typ~kurzname~revision`. Typ ist `req`. Kurzname klein, ohne Umlaute, mit Bindestrichen,
  im ganzen Repository eindeutig. Die Kennung steht in Backticks, sonst stellt Markdown die Tilden als
  Durchstreichung dar.
- **Genau eine** Kennung je Anforderung. Eine Kennung wird nie wiederverwendet, auch nicht nach dem Streichen.
- **Needs** nennt, welche Belege verlangt sind:

| Art | Bedeutung | Beleg |
|---|---|---|
| `impl` | Umsetzung | Tag im Code |
| `utest` | automatischer Test | Tag über der Testfunktion, Ergebnis aus JUnit-XML |
| `itest` | Integrations- oder Systemtest | wie `utest` |
| `negtest` | Negativtest: schlägt an, wenn der Schutz fehlt | wie `utest` |
| `insp` | Inspektion (Sichtprüfung, Review, Checkliste) | Nachweisdatensatz |
| `meas` | Messung | Nachweisdatensatz, optional mit Messwert und Grenzen |
| `demo` | Demonstration im Gebrauch | Nachweisdatensatz |
| `anal` | Analyse (Berechnung, Simulation, Modell) | Nachweisdatensatz |

Projekte ohne Software verlangen typischerweise nur `insp`, `meas`, `demo` und `anal`.

## 3. Revision

- Ändert sich die **Bedeutung** einer Anforderung, steigt die Revision: `~1` → `~2`. Damit gelten alle
  Belege zu `~1` als veraltet, bis sie nachgezogen sind. Das ist gewollt: Jede Änderung erzwingt eine
  Nachprüfung.
- Reine Umformulierung ohne Bedeutungsänderung behält die Revision. Im Zweifel erhöhen.
- Umbenennen der Überschrift ändert die Kennung **nicht**.

## 4. Verweise im Code und in Tests (OpenFastTrace-Tags)

- Umsetzung, als Kommentar über der Stelle:

      # [impl->req~alarm~1]

- Test, als Kommentar **direkt über der Testfunktion**, in der langen Form mit dem Testnamen:

      # [utest~test_alarm_ueber_28_grad~1->req~alarm~1]
      def test_alarm_ueber_28_grad(): ...

  Der Name im Tag muss dem Testnamen entsprechen, den der Testrahmen ins JUnit-XML schreibt. Daran ordnet
  der Nachweisgenerator das Ergebnis zu.
- Das Kommentarzeichen richtet sich nach der Sprache (`//` in C, C++, TypeScript).

### Testnamen und Zuordnung

- Der Name im Tag nennt den Test (`name` im JUnit-XML) oder seine Gruppe und den Test (`classname.name`).
  Bei GoogleTest ist die Gruppe die Testgruppe:

      // [utest~Zaehler.Init~1->req~zaehler~1]
      TEST(Zaehler, Init) { … }

- Gleichnamige Tests ohne Verweis stören nicht. Nennt ein Verweis ohne Gruppe einen Namen, der in mehreren
  Gruppen vorkommt, steht der Beleg als **„mehrdeutig“** mit den Gruppen in der Matrix, und die Anforderung
  ist „nicht geprüft“. Abhilfe: die Gruppe mitnennen. Bei pytest ist die Gruppe der Modulpfad, etwa
  `tests.test_alarm.test_init`.
- Varianten eines Tests zählen als ein Test; das schlechteste Ergebnis zählt. Das gilt für pytest-Parameter
  (`test_x[a]` → `test_x`), parametrisierte GoogleTest-Tests (`Inst/FooTest.DoesBlah/0` →
  `FooTest.DoesBlah`) und typisierte (`FooTest/0` → `FooTest`). Grenze: Typisierte GoogleTest-Tests mit selbst
  vergebenem Typnamen (`FooTest/Int`) erscheinen unter der Gruppe `Int`.
- Ein Testname, auf den ein Verweis zielt, besteht aus Buchstaben, Ziffern, Unterstrich, Bindestrich und
  Punkt. Schreibt ein Testrahmen Freitext-Namen mit Leerzeichen ins JUnit-XML, braucht der belegende Test
  einen Namen in dieser Form. Was der Testrahmen schreibt, steht im JUnit-XML.

## 5. Manuelle Nachweise

Inspektion, Messung, Demonstration und Analyse werden als je eine TOML-Datei unter `nachweise/` abgelegt
und im Git versioniert. Beispiel: [`tests/daten/mp-01-messgenauigkeit.toml`](../tests/daten/mp-01-messgenauigkeit.toml).

    kennung = "req~messgenauigkeit~1"   # Pflicht: Kennung MIT Revision
    methode = "messung"                 # Pflicht: inspektion | messung | demonstration | analyse
    version = "v1.1 (a3f9c2e)"          # Pflicht: geprüfter Stand (Version, Commit, Seriennummer …)
    datum   = 2026-12-03                # Pflicht
    pruefer = "M. Muster"               # Pflicht
    urteil  = "bestanden"               # Pflicht: bestanden | nicht bestanden
    beschreibung = "…"                  # optional: Aufbau, Messmittel, Abweichungen
    anhaenge = ["mp-01-messwerte.csv"]  # optional: Dateien neben dem Datensatz

    [messwert]                          # optional
    wert = 0.3
    einheit = "K"
    min = -0.5
    max = 0.5

- Fehlt eine Pflichtangabe, bricht `python -m nachweis matrix` mit Datei und fehlender Angabe ab.
- `beschreibung`, `anhaenge` und `[messwert]` dienen der Nachvollziehbarkeit. Das Werkzeug wertet nur das
  `urteil` aus und vergleicht den Messwert nicht mit den Grenzen.
- Ein Datensatz zu einer älteren Revision gilt als **veraltet** und zählt nicht.
- Die Methode bestimmt die Nachweisart: inspektion → `insp`, messung → `meas`, demonstration → `demo`,
  analyse → `anal`.
- Auch die Prüfung zählt einen Datensatz zur **aktuellen** Revision als Beleg seiner Nachweisart: Eine
  Anforderung mit `Needs: meas` ist mit einem passenden Messprotokoll verknüpft, ohne Code und Tests.
  (OpenFastTrace sieht die Datensätze nicht; `python -m nachweis` gibt ihm dafür erzeugte Verweise mit.)

## 6. Nachweismatrix

    python -m nachweis matrix [--junit ausgabe/junit.xml] [--baseline baseline/1.0] [--streng]

Erzeugt `ausgabe/nachweismatrix.html` (druckfertig, „Drucken als PDF“ im Browser) und
`ausgabe/nachweismatrix.csv` (Semikolon, UTF-8 mit BOM – öffnet in Excel direkt richtig).
Voreinstellungen stehen in `nachweis.toml` unter `[matrix]`.

Ergebnis je Anforderung:

| Ergebnis | Wann |
|---|---|
| **nicht erfüllt** | ein gültiger Beleg ist durchgefallen (Test fehlgeschlagen oder Fehler, Urteil „nicht bestanden“) |
| **nicht geprüft** | ein verknüpfter Test hat kein Ergebnis, wurde übersprungen oder sein Verweis ist mehrdeutig (auch wenn ein anderer bestanden hat); oder für eine verlangte Nachweisart fehlt ein bestandener, gültiger Beleg; oder es ist gar keine Nachweisart außer `impl` verlangt |
| **erfüllt** | sonst |

Die Matrix nennt Baseline, geprüften Commit und Erstellungszeitpunkt. Hat das Arbeitsverzeichnis
nicht committete Änderungen, trägt sie den Vermerk **„Entwurf – nicht abnahmefähig“** und nennt bis zu zehn
betroffene Pfade. Auch nicht versionierte Dateien zählen, denn ein nicht eingechecktes Messprotokoll ändert
das Ergebnis. Was der Testlauf liegen lässt (etwa `__pycache__/` oder `build/`), gehört deshalb in die
`.gitignore` des Projekts.

Veraltete Belege (zu einer älteren Revision) zählen nicht, blockieren aber auch nicht: Alte Messprotokolle
dürfen im Repository bleiben. Veraltete Test-Tags meldet ohnehin `python -m nachweis pruefen`.

## 7. Stände und Freigaben

Eine **Baseline** ist ein vereinbarter, eingefrorener Stand der Anforderungen: Git-Tag `baseline/<x.y>`
auf dem Commit, den der Auftraggeber freigegeben hat. **Ein Tag ohne Freigabe ist keine Baseline** – das prüft
`python -m nachweis pruefen`.

### Ablauf einer Freigabe

1. Auf einem committeten Stand das Freigabedokument erzeugen:

       python -m nachweis freigabe --baseline baseline/1.0

   Es steht in `ausgabe/freigabe-baseline-1.0.html` und führt alle Anforderungen im Wortlaut auf, mit
   Commit und Unterschriftsfeld. Ab der zweiten Baseline enthält es die Änderungen gegenüber der letzten
   freigegebenen. Bei nicht committeten Änderungen trägt es den Vermerk „Entwurf – nicht freigabefähig“.
2. Der Auftraggeber unterschreibt. Das unterschriebene Dokument (PDF oder Freigabe-Mail) und ein
   **Freigabedatensatz** kommen per PR nach `freigaben/`.
3. Ein Mensch setzt den Tag `baseline/1.0` auf den Commit, den Dokument und Datensatz nennen.
   Das Werkzeug setzt nie Tags.

Freigabedatensatz `freigaben/baseline-1.0.toml` (Beispiel:
[`tests/daten/freigaben/baseline-1.0.toml`](../tests/daten/freigaben/baseline-1.0.toml)):

    baseline        = "baseline/1.0"                     # Pflicht
    commit          = "a3f9c2e81b07"                     # Pflicht: freigegebener Commit, mind. 7 Zeichen
    datum           = 2026-12-10                         # Pflicht
    freigegeben_von = "M. Muster, Muster GmbH"           # Pflicht
    dokument        = "baseline-1.0-unterschrieben.pdf"  # Pflicht: liegt neben dem Datensatz

Die Prüfung meldet jeden Tag `baseline/*`, zu dem kein Datensatz vorliegt, dessen Datensatz einen anderen
Commit nennt (verschobener Tag) oder dessen Dokument fehlt. Ein Datensatz ohne Tag ist kein Befund – das
ist der Zustand zwischen Unterschrift und Tag.

**Lesezugriff:** `freigaben/` enthält vom Auftraggeber unterschriebene Dokumente. Wer das Repository
lesen darf, sieht sie. Kundenprojekte sind deshalb private Repositories.

### Änderungen nach einer Baseline

    python -m nachweis aenderungen --von baseline/1.0 [--bis HEAD]

Erzeugt `ausgabe/aenderungen.html` und `.csv`: neue, geänderte (Revision alt → neu) und entfallene
Anforderungen. Gesondert steht **„Text geändert bei gleicher Revision“**: erlaubt bei reiner Umformulierung,
aber vor der nächsten Freigabe bewusst ansehen. Zeilenumbrüche und Leerzeichen allein zählen nicht als
Änderung. Das Arbeitsverzeichnis bleibt dabei unberührt.

## 8. Abnahme

    python -m nachweis abnahme [--baseline baseline/1.0] [--streng]

Schreibt `ausgabe/abnahmeprotokoll.html` und im selben Lauf die Nachweismatrix – beide nennen denselben
Commit und Zeitpunkt. Das Protokoll enthält die Zusammenfassung der Matrix, jede nicht erfüllte oder nicht
geprüfte Anforderung als offenen Punkt, eine Tabelle für weitere Mängel (wesentlich / unwesentlich, Frist),
die Abnahmeerklärung zum Ankreuzen und die Unterschriften beider Seiten.

Es trägt den Vermerk **„Entwurf – nicht abnahmefähig“** mit Grund, wenn nicht committete Änderungen bestehen
oder die Baseline keinen gültigen Freigabedatensatz hat. Für die Abnahme gilt das Protokoll aus der CI
(Artefakt des Laufs auf dem abzunehmenden Commit).

Die Abnahmeerklärung ist ein Formulierungsvorschlag, keine Rechtsberatung; sie ist gegen den jeweiligen
Vertrag zu prüfen.

Projektangaben für die Dokumente stehen in `nachweis.toml`:

    [projekt]
    name          = "Temperaturlogger"
    auftraggeber  = "Muster GmbH"
    auftragnehmer = "…"
    freigaben     = "freigaben"   # Ordner der Freigabedatensätze (Vorgabe)

Fehlt eine Angabe, steht im Dokument eine Leerzeile zum Ausfüllen.

## 9. Werkzeuge

- Der ganze Prüfablauf ist ein Befehl: `python -m nachweis ci` (OpenSpec validieren, Nachweiskette
  prüfen, Abnahmeprotokoll und Nachweismatrix). Er braucht die volle Git-Historie und Node.js (`npx`).
- OpenSpec wird mit fester Version aufgerufen: `npx @fission-ai/openspec@2.3.0 …`. OpenSpec sendet sonst
  anonyme Nutzungsdaten (Befehlsname, Version); abschalten mit `DO_NOT_TRACK=1`. `python -m nachweis ci`
  setzt das selbst.
- `python -m nachweis` lädt OpenFastTrace beim ersten Aufruf selbst herunter, in der im Code festgelegten
  Version und mit geprüfter Prüfsumme. Fertige Pakete gibt es für Windows x64, Linux x64 und macOS arm64;
  auf anderen Plattformen zeigt die Umgebungsvariable `NACHWEIS_OFT` auf ein vorhandenes
  OpenFastTrace-Programm. `NACHWEIS_CACHE` legt den Ablageort fest (Vorgabe: `.cache/` im Projekt).
  Direkter Aufruf: `python -m nachweis oft trace …`.
