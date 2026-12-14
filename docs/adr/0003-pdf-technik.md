# ADR 0003 – PDF mit ReportLab

- **Status:** vorgeschlagen (angenommen mit dem Merge des Vorschlags `pruefzeugnis`)
- **Datum:** 14.12.2026

## Kontext

Ab 1.4.0 schreibt `nachweis` ein Prüfzeugnis als PDF (Vorschlag `openspec/changes/pruefzeugnis/`). Bisher
erzeugt das Werkzeug nur HTML, das man im Browser als PDF drucken kann, und es hat keine Abhängigkeit zur
Laufzeit: `pyproject.toml` nennt `dependencies = []`. Die PDF soll ohne Browser und ohne Handarbeit
entstehen, auch in der CI, unter Linux, Windows und macOS mit Python ab 3.11 – so wie die übrigen Tests.

Der Inhalt ist schlicht: Überschriften, Absätze, Tabellen, Seitenumbrüche, eine Kopf- und Fußzeile. Die Texte
sind deutsch, mit Umlauten, „Anführungszeichen“, Gedankenstrichen und Zeichen wie °, ± und →. In den
Spezifikationen dieses Repositorys liegt nur ein Zeichen außerhalb von Windows-1252: → (U+2192), zweimal.

Gemessen am 14.12.2026 unter Windows 11 mit Python 3.13, in einer eigenen venv:

| Paket | Version | Lizenz | Abhängigkeiten | Rad |
|---|---|---|---|---|
| ReportLab | 5.1.3 | BSD-3-Clause | Pillow, charset-normalizer | `py3-none-any`, Python ≥ 3.10 |
| Pillow | 13.0.0 | MIT-CMU | – | je System, Python ≥ 3.11 |
| charset-normalizer | 3.5.3 | MIT | – | Python ≥ 3.7 |
| fpdf2 | 2.9.0 | LGPL-3.0-only | fontTools, Pillow | – |
| pypdf (nur Tests) | 7.4.0 | BSD-3-Clause | – | – |

- ReportLab erzeugte eine Seite mit Absatz und Tabelle. Mit `invariant=1` waren zwei Läufe byte-gleich
  (22 351 Bytes).
- Die mitgelieferte Schrift Bitstream Vera, eingebettet, stellt Umlaute, „“, –, ° und ± dar, aber nicht
  → und ✓. Dort steht in der PDF ein leeres Zeichen.
- pypdf las den Text der Seite zurück, Umlaute und Anführungszeichen unverändert. Ein Test kann so prüfen,
  was in der PDF steht.

**Nicht gemessen:** Linux und macOS. ReportLab ist reines Python, und Pillow liefert Räder für alle drei
Systeme. Den Beleg liefert die Testmatrix der CI im PR der Umsetzung (#28).

## Entscheidung

1. **ReportLab** erzeugt die PDF, mit der Schrift Vera aus dem Paket, eingebettet.
2. **Zeichen ohne Glyphe** werden vor dem Satz nach einer festen Tabelle ersetzt, → durch „->“. Ein Test
   prüft, dass jedes Zeichen der Spezifikationen dieses Repositorys und des Beispiels nach der Ersetzung
   darstellbar ist.
3. **Abhängigkeit:** `dependencies = ["reportlab>=5.1,<6"]`. Damit kommen Pillow und charset-normalizer mit,
   zusammen rund 25 MB. Die Untergrenze ist die gemessene Version; die Obergrenze schützt vor einem Bruch
   mit der nächsten Hauptversion. Was die CI installiert, legt die eingebundene Version des Werkzeugs fest.
4. **Tests:** pypdf kommt zu den Abhängigkeiten der Tests (`[test]`), nicht zur Laufzeit.
5. **Byte-gleich ist kein Versprechen.** Die PDF wird mit `invariant=1` erzeugt, weil das Tests und
   Vergleiche erleichtert. Eine andere ReportLab-Version darf andere Bytes liefern. Die Prüfsumme des
   Prüfzeugnisses steht deshalb im maschinenlesbaren Bericht, nicht auf der PDF-Datei.

## Betrachtete Alternativen

- **fpdf2:** gleich leicht zu benutzen, aber LGPL-3.0-only. Neben Apache-2.0 verlangt das von jedem, der
  `nachweis` weitergibt, eine Prüfung der Pflichten der LGPL. ReportLab steht unter BSD-3-Clause und
  verlangt nur den Copyright-Vermerk.
- **HTML nach PDF mit WeasyPrint:** Die vorhandenen HTML-Dokumente ließen sich wiederverwenden. WeasyPrint
  braucht aber Pango und weitere Bibliotheken des Systems; unter Windows sind sie von Hand zu installieren.
  Das bricht das Versprechen „läuft mit `pip install`“.
- **Browser im Kopflos-Betrieb (Chromium, Playwright):** druckt das HTML genau, braucht aber einen Browser
  von mehreren hundert MB in jeder CI und auf jedem Rechner.
- **Eigener PDF-Schreiber ohne Abhängigkeit:** PDF 1.4 mit den Standardschriften lässt sich in einigen hundert
  Zeilen schreiben, und `dependencies = []` bliebe. Zeilenumbruch, Tabellen über Seitengrenzen und
  Schrifteinbettung wären aber eigener Code, den dieses Projekt prüfen und pflegen müsste – für eine Aufgabe,
  die eine verbreitete Bibliothek seit über zwanzig Jahren löst.
- **PDF als optionales Extra (`pip install nachweis[pdf]`):** hielte die Grundinstallation klein. Fehlt das
  Extra, fehlte aber die PDF im Release, ohne dass es jemand bemerkt. Das Prüfzeugnis ist Teil der Abnahme,
  nicht Zubehör.

## Folgen

- `nachweis` hat ab 1.4.0 eine Abhängigkeit zur Laufzeit. README und Changelog nennen sie.
- Das Werkzeug bleibt unter Apache-2.0. ReportLab und seine Abhängigkeiten werden nicht mitgeliefert,
  sondern von `pip` installiert; ihre Lizenzen (BSD-3-Clause, MIT-CMU, MIT) verlangen beim Weitergeben des
  Werkzeugs nichts Zusätzliches.
- Die eingebettete Schrift Vera steht unter der Bitstream-Vera-Lizenz, die das Einbetten erlaubt.
- Ein Zeichen, das Vera nicht kennt und die Tabelle nicht ersetzt, erscheint als leeres Zeichen. Der Test
  aus Punkt 2 fängt das für die eigenen Spezifikationen ab, nicht für fremde Projekte. Taucht so ein Fall
  auf, wächst die Tabelle.
