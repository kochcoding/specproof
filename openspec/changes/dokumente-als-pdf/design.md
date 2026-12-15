# Design

## Grundsatz

Alle Dokumente sind Ansichten derselben Quellen: Anforderungen in Markdown, Nachweisdatensätze und Freigaben in
TOML, Testergebnisse als JUnit-XML, Stand und Tags aus Git. Es gibt vier Dokumente für Menschen, alle als PDF,
alle mit derselben Gestaltung wie das Prüfzeugnis aus 1.5.0. Dazu kommen zwei Dateien für Werkzeuge:
`pruefzeugnis.json` und `nachweismatrix.csv`. Die Entscheidung steht in ADR 0004.

| Dokument | Wann | Datei | Format |
|---|---|---|---|
| Freigabedokument | `freigabe --baseline <name>` | `freigabe-<name>.pdf` | A4 hoch |
| Abnahmeprotokoll | `abnahme`, `ci` | `abnahmeprotokoll.pdf` | A4 hoch |
| Nachweismatrix | `matrix`, `abnahme`, `ci` | `nachweismatrix.pdf`, `nachweismatrix.csv` | A4 quer |
| Prüfzeugnis | `abnahme`, `ci` | `pruefzeugnis.pdf`, `pruefzeugnis.json` | A4 hoch |

## Gemeinsame Bausteine

Die Bausteine des Prüfzeugnisses werden für alle Dokumente nutzbar:

- Schrift Vera, Farben, Symbole und Wörter der Ergebnisse (PRZ-0007), Schreibweise der Kennung, lesbarer
  Zeitpunkt.
- **Erste Seite:** Logos, darunter klein die Art des Dokuments („FREIGABE DES ANFORDERUNGSSTANDS“,
  „ABNAHMEPROTOKOLL“, „NACHWEISMATRIX“, „PRÜFZEUGNIS“), groß das Projekt, darunter die Parteien. Dann eine Zeile
  mit Soll, Ist und Zeitpunkt wie im Prüfzeugnis, mit „erzeugt mit nachweis <Version>“.
- **Ab Seite 2** oben links Art und Projekt, rechts der Stand („abnahmefähiger Stand“ oder „ENTWURF“).
- **Fußzeile jeder Seite:** links bei einem Entwurf „ENTWURF“, dann Tags und Commit, beim Prüfzeugnis die
  Dokument-ID; rechts „Seite n von m“.
- **Gestaltung:** Logos und die eigene Kopf- und Fußzeile gelten für alle vier. `kopfzeile` und `fusszeile`
  stehen deshalb in `[projekt]`. `[pruefzeugnis]` behält `nach_bereich`, `einzelheiten` und bekommt `interne`.
- **Unterschriftsblock** (Freigabe, Abnahme): je Partei Ort und Datum, Name in Druckbuchstaben, Unterschrift,
  je als Linie.

## Freigabedokument

1. **Erste Seite:** Kopf, Soll ist die Baseline, die freigegeben werden soll. Darunter der Satz „Dieses
   Dokument führt 6 Anforderungen des Stands <Commit> im Wortlaut auf. Maßgeblich ist der Text im Repository zu
   diesem Commit.“ Danach die Zählung je Bereich und, wenn es eine vorige Baseline gibt, die Zählung der
   Änderungen.
2. **Änderungen gegenüber <vorige Baseline>** (nur wenn es eine gibt): neu, geändert mit „Rev. 1 → Rev. 2“,
   entfallen, „Text geändert, Revision gleich“, je als Tabelle mit Kennung und Titel. Die unveränderten nur als
   Zahl. Grundlage ist der bestehende Vergleich der Stände, ohne Checkout.
3. **Anforderungen**, nach Bereich gruppiert wie die Übersicht des Prüfzeugnisses. Je Anforderung:
   - Kopfzeile: Kennung, Titel.
   - Bereich, Stufe und gegebenenfalls „intern“.
   - Aussage.
   - „Nachweis: Umsetzung, automatischer Test“.
   - Szenarien als Tabelle: Name, darunter die Schritte mit Schlüsselwort und Text.
4. **Freigabe** auf eigener Seite: „Der Auftraggeber gibt den oben aufgeführten Anforderungsstand
   (6 Anforderungen, Commit <Commit>) als Baseline <Name> frei.“ Darunter der Unterschriftsblock des
   Auftraggebers.

Entwurf: Vermerk „Entwurf – nicht freigabefähig“ mit Ursache (ABN-0007) auf der ersten Seite, „ENTWURF“ in jeder
Fußzeile.

**Änderungen zwischen beliebigen Ständen** fallen weg. Wer vor einer neuen Baseline sehen will, was sich
geändert hat, ruft `freigabe --baseline baseline/1.1` auf. Ohne den Tag ist das Dokument der Entwurf der
kommenden Freigabe.

## Abnahmeprotokoll

Inhalt wie heute, als PDF:

1. **Erste Seite:** Kopf, Urteil in zwei Aussagen wie im Prüfzeugnis, Zählung je Ergebnis. Satz zur Grundlage:
   „Grundlage ist die Nachweismatrix aus demselben Lauf (Commit …, 15.12.2026, 14:43 Uhr).“
2. **Offene Punkte:** alle, ohne Obergrenze, mit Kennung, Titel und Ergebnis.
3. **Begründete Abweichungen** mit Begründung, Methode, Prüfer und Datum, danach die Zahl der optionalen
   Anforderungen.
4. **Weitere Mängel:** Tabelle mit fünf leeren Zeilen. Spalten: Nr., Beschreibung, Einstufung (☐ wesentlich
   ☐ unwesentlich), Frist zur Nachbesserung.
5. **Abnahmeerklärung:** die drei Erklärungen zum Ankreuzen, darunter die Unterschriftsblöcke von Auftraggeber
   und Auftragnehmer nebeneinander.

Die Kästchen zum Ankreuzen zeichnet die PDF als Rahmen. Vera hat kein Zeichen dafür.

## Nachweismatrix

- A4 quer. Erste Seite mit dem Kopf in knapper Form: Titel aus `[matrix] titel`, sonst „Nachweismatrix
  <Projekt>“. Dann die Zählung je Ergebnis als Kacheln.
- Danach eine Tabelle mit einer Zeile je Anforderung, in derselben Reihenfolge wie die CSV.
  - Spalten: Kennung („SAF-0001 Rev. 1“), Titel, Methode, Beleg, geprüfte Version, Datum, Ergebnis (Wort und
    Symbol), Verbindlichkeit, Verlauf, Mutation und, mit Legende, Bereich.
  - Schrift 7 pt. Lange Zellen brechen um.
  - Die Spaltenköpfe wiederholen sich auf jeder Seite.
- Die CSV bleibt unverändert.

## Prüfzeugnis

- **Übersicht** – jede Zeile sagt, wie die Anforderung belegt ist und wo sie im Einzelnen steht:

  | Kennung | Anforderung | Stufe | Nachweis | Seite | Ergebnis |
  |---|---|---|---|---|---|
  | SAF-0001 Rev. 1 | Alarm bei Übertemperatur | MUST | 2 Tests | 3 | erfüllt |
  | FNC-0001 Rev. 1 | Messgenauigkeit | MUST | Messung | 3 | erfüllt |

  - **Nachweis:** die Arten der Belege in Worten mit Anzahl, in der Reihenfolge Test, Messung, Inspektion,
    Demonstration, Analyse, etwa „2 Tests, Messung“. Ohne Beleg „–“. Die Spalte ersetzt die bisherige Zahl der
    Belege.
  - **Seite:** die Seite, auf der die Einzelheiten der Anforderung beginnen, als Verweis innerhalb der PDF.
    ReportLab ermittelt sie beim Satz in einem zweiten Durchlauf.
  - Mit `einzelheiten = false` fehlt die Spalte Seite. Über der Übersicht steht dann „Wortlaut im
    Freigabedokument der Baseline“.
- **Wortlaut in den Einzelheiten** jeder Anforderung, vor den Belegen: Aussage, „Nachweis: …“ und Szenarien,
  wie im Freigabedokument.
- **Neue Felder im Bericht**, Formatversion bleibt 2 (erscheint erst mit 1.5.0):

  | Feld | Inhalt |
  |---|---|
  | `auszug` | `true`, wenn interne Anforderungen weggelassen sind |
  | `anforderungen[].aussage` | Aussage ohne Markdown, wie im Freigabedokument |
  | `anforderungen[].nachweisarten` | verlangte Nachweisarten als Kürzel, etwa `["impl", "utest"]` |
  | `anforderungen[].szenarien` | Liste aus `name` und `schritte`, jeder Schritt mit `wort` (`WHEN`, `THEN`, `AND`) und `text` |

  Die Prüfsumme deckt die neuen Felder ab. `sichte` prüft sie wie die übrigen Pflichtfelder.
- **Formatversion 1:** In den Einzelheiten steht „Wortlaut nicht im Bericht“.
- **Auszug** (`interne = false`):
  - Bericht und PDF lassen die internen Anforderungen weg, und die Zusammenfassung zählt nur die übrigen.
  - Unter dem Projekt auf dem Deckblatt steht „Auszug ohne interne Anforderungen“, ohne Anzahl. `sichte` nennt
    es in einer eigenen Zeile.
  - Ob der Stand abnahmefähig ist, hängt am Stand und bleibt gleich.
  - Das Anhängen an das Release prüft weiter alle Anforderungen: Eine offene interne verhindert es.

## Wegfall

- Befehl `aenderungen` mit `aenderungen.html` und `aenderungen.csv`.
- Befehl `export` mit `export.html` und `export-ohne-intern.html`.
- Option `pruefen --html` und `trace.html` im Ausgabeordner von `ci`. OpenFastTrace gibt seinen Bericht
  weiter als Text in der Ausgabe aus.
- Sämtlicher HTML-Code der Dokumente.

## Freigabe als PDF

Der Auftraggeber unterschreibt die PDF, auf Papier oder digital. Abgelegt wird sie unter `freigaben/`, etwa
als `baseline-1.0-unterschrieben.pdf`. Der Freigabedatensatz nennt sie unter `dokument`. Die Prüfung
(ABN-0002) verlangt nur, dass die genannte Datei existiert. Das Werkzeug signiert nichts.

## Tests

Die Tests lesen die PDFs mit pypdf: Text und Bilder je Seite, wie bei den Tests des Prüfzeugnisses. Eine
Hilfsfunktion liefert den Text einer PDF je Seite. Die Tests der HTML-Dokumente werden auf die PDF umgestellt,
nicht gelöscht. Was sie über Inhalte prüfen, gilt weiter.

## Szenario „Export“ im Beispiel

OpenSpec lässt in einer geänderten Anforderung kein Szenario fallen. EIN-0007 behält deshalb den Namen
„Export“. Der Inhalt prüft jetzt, dass das Beispiel alle Dokumente als PDF und kein HTML erzeugt.

## Risiken

- **Umfang:** drei Dokumente neu als PDF und viele Tests umstellen. Vermutlich mehrere Sitzungen.
- **Breite Matrix:** zwölf Spalten auf A4 quer mit 7 pt. Ob das lesbar ist, zeigt die Inspektion. Zum
  Filtern bleibt die CSV.
- **Laufzeit:** Die Angaben im README (2000 Anforderungen) werden neu gemessen.

## Nachweis durch einen Menschen

PRZ-0006 Revision 3 verlangt eine neue Inspektion. Lukas sichtet im PR der Umsetzung:

- die vier Dokumente des Beispielprojekts mit beiden Logos,
- das Prüfzeugnis dieses Repositorys aus der CI,
- ein Dokument mit eigener Kopf- und Fußzeile.
