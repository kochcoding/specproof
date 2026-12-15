# ADR 0004 – Alle Dokumente als PDF, verdichtet auf vier

- **Status:** angenommen (Vorschlag `dokumente-als-pdf`, PR #53, gemergt am 15.12.2026)
- **Datum:** 15.12.2026

## Kontext

Bis 1.5.0 entstanden sechs Dokumente für Menschen:

- als HTML: Freigabedokument, Änderungsprotokoll, Abnahmeprotokoll, Nachweismatrix und Export;
- als PDF: nur das Prüfzeugnis (ADR 0003).

HTML war gewählt, weil es ohne Abhängigkeit auskam. Als PDF ließ es sich nur über „Drucken“ im Browser
speichern, und je nach Browser sah es anders aus.

Bei der Sichtung des neuen Prüfzeugnisses am 15.12.2026 suchte Lukas den Wortlaut einer Anforderung in der PDF
und fand ihn nur im Export, einem HTML-Dokument. Zwei der sechs Dokumente sind im Kern Doppelungen:

- Das Änderungsprotokoll zeigt, was das Freigabedokument der nächsten Baseline ohnehin aufführt.
- Der Export zeigt Wortlaut und Belege, das Prüfzeugnis die Belege.

## Entscheidung

Lukas am 15.12.2026 (#52):

1. **Jedes Dokument für Menschen ist eine PDF, keines ist HTML,** auch die Nachweismatrix. Leser kennen PDF,
   und es sieht überall gleich aus. Wer filtern will, nimmt die CSV der Matrix.
2. **Vier Dokumente:**
   - Freigabedokument, mit den Änderungen seit der vorigen Baseline;
   - Abnahmeprotokoll;
   - Nachweismatrix;
   - Prüfzeugnis, mit dem Wortlaut je Anforderung.

   Änderungsprotokoll und Export entfallen. Der Auszug ohne interne Anforderungen wird eine Einstellung des
   Prüfzeugnisses.
3. **Eine Gestaltung für alle,** die des Prüfzeugnisses: Schrift, Symbole, Schreibweise der Kennung, erste
   Seite, Kopf- und Fußzeile, Logos.
4. **Noch in 1.5.0,** vor der Veröffentlichung. Danach wäre der Wegfall von Befehlen und Dateien ein Bruch für
   jeden Nutzer.

## Betrachtete Alternativen

- **Alle sechs Dokumente eins zu eins als PDF:** weniger Umbau, aber die Doppelungen blieben. Leser bekämen
  denselben Inhalt in zwei Dokumenten.
- **Auf drei verdichten, die Abnahme ins Prüfzeugnis:** Das Prüfzeugnis geht an Dritte weiter, etwa an das
  System, das einen Bestandteil übernimmt. Unterschriften und Mängelliste der Abnahme zwischen zwei Parteien
  gehören nicht dorthin.
- **HTML behalten und im Browser drucken:** kein Aufwand. Das Ergebnis hinge aber vom Browser ab, und HTML
  wirkt auf Leser nicht wie ein Dokument.
- **HTML und PDF nebeneinander:** zwei Formate je Dokument, die gleich bleiben und getestet werden müssten.

## Folgen

- Die Befehle `aenderungen` und `export` und die Option `pruefen --html` entfallen. Im Ausgabeordner liegt kein
  HTML mehr.
- Der Freigabedatensatz nennt die unterschriebene PDF.
- `kopfzeile` und `fusszeile` stehen in `[projekt]`, weil sie für alle Dokumente gelten.
- Der Bericht `pruefzeugnis.json` enthält den Wortlaut. Er wird größer, und die Prüfsumme deckt den Wortlaut ab.
- Keine neue Abhängigkeit: ReportLab ist seit 1.4.0 da.
- Alle vier Dokumente teilen sich die Bausteine für erste Seite, Kopf- und Fußzeile, Symbole und Tabellen. Eine
  Änderung am Satz wirkt in allen gleich.
- Ein Lauf dauert länger. Gemessen mit 1.5.0: Mit 500 Anforderungen braucht `ci` rund 5 statt 3,5 Sekunden, mit
  2000 rund 17 statt 7,5; das Prüfzeugnis hat dann knapp 500 Seiten.
- Wer bisher das HTML maschinell ausgewertet hat, nimmt die CSV der Matrix oder den Bericht `pruefzeugnis.json`.
