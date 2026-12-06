# Proposal

## Why

Ein grüner Test sagt, dass der Code tut, was der Test prüft, aber nicht, ob der Test einen Fehler im Code
bemerken würde. Mutationstests messen das: Ein Werkzeug baut kleine Fehler (Mutanten) in den Code ein und
schaut, ob die Tests sie erkennen. Für die Abnahme ist die Frage konkret: Bemerken die Tests einer Anforderung,
wenn man den Code dieser Anforderung kaputt macht?

Entschieden ist bereits:

- **Sprachen:** Python, JavaScript/TypeScript und C/C++.
- **Wirkung:** Ein nicht erkannter Mutant ist ein Hinweis in der Matrix und ändert das Ergebnis der Anforderung
  nicht.
- **Zeitpunkt:** Mutationstests laufen in einem eigenen Befehl, nächtlich oder vor der Abnahme. `ci` liest nur
  den gespeicherten Vermerk.
- **Ablage:** Es wird kein mutierter Code gespeichert, nur ein Vermerk.

## What Changes

- **Neuer Befehl `python -m nachweis mutation`.** Er liest die Ergebnisse der Mutationswerkzeuge, ordnet jeden
  Mutanten dem Code einer Anforderung zu und schreibt einen Vermerk nach `nachweise/mutation.json`. Die
  Werkzeuge selbst startet er nicht; das bleibt beim Projekt, so wie die Tests, deren JUnit-XML `nachweis`
  heute liest.
- **Eingaben:**
  - Berichte im offenen Format für Mutationstests (`mutation-testing-report-schema`), wie StrykerJS
    (JavaScript/TypeScript) und Mull (C/C++) sie schreiben.
  - Der Arbeitsordner von mutmut 3.10 (Python). mutmut kennt das offene Format nicht, `nachweis` übersetzt.
  - Pfade aus Containern (Mull läuft nur unter Linux und macOS) werden den Dateien im Repository zugeordnet.
  - Ein Bericht, dessen Quelltext nicht mehr zum Stand passt, zählt für die betroffene Datei nicht.
- **Umfang einer Anforderung im Code.** Zum Code einer Anforderung gehört der Block direkt unter ihrem
  Umsetzungsverweis: die Python-Funktion bis zum Ende ihrer Einrückung, in C, C++, JavaScript und TypeScript
  bis zur schließenden Klammer. Die Tests einer Anforderung werden genauso abgegrenzt.
- **Zählung.** Erkannt ist ein Mutant, wenn ein Test der Anforderung ihn erkennt. Nur StrykerJS (mit
  `disableBail`) sagt verlässlich, welcher Test einen Mutanten erkannt hat. Bei Mull und mutmut zählt deshalb
  die gesamte Testsuite, und der Vermerk sagt das.
- **Vermerk:** je Anforderung „13 von 14 erkannt“, die nicht erkannten Mutanten mit Datei, Zeile, Grund und einer
  Beschreibung von einer Zeile, dazu Prüfsummen von Code und Tests. Ändert sich Code, Test oder Revision, steht
  der Vermerk als „veraltet“ da. Verschobener, sonst unveränderter Code lässt ihn gelten.
- **Matrix:** neue Spalte Mutation, hinten angehängt. Das Ergebnis der Anforderung ändert sich nicht.
- **Stellen ohne Mutanten** nennt der Befehl gesondert. Sie sind die Eingabe für 1.3.0: KI-Vorschläge für
  Mutanten, die ein Mensch prüft.
- **Arbeitskopien:** Testergebnisse aus Arbeitskopien der Werkzeuge (`.stryker-tmp/`, `mutants/`) zählen nicht
  mehr. Eine liegengebliebene Kopie hätte sonst Tests mehrdeutig gemacht.
- **Beispielprojekt** mit Mutationslauf durch mutmut; der Integrationstest spielt ihn durch.

## Capabilities

### New Capabilities

- `mutation`: Mutationsberichte lesen, Mutanten Anforderungen zuordnen, Vermerk schreiben und in der Matrix
  zeigen.

### Modified Capabilities

- `nachweismatrix`: Spalte Mutation (Revision 3 von `matrix-ausgabe`); Testergebnisse aus Arbeitskopien der
  Mutationswerkzeuge zählen nicht.
- `einbindung`: Das Beispielprojekt spielt einen Mutationslauf durch (Revision 3 von `beispielprojekt`).

## Impact

- **Neues Modul** für Mutationsberichte, Umfangsbestimmung und Vermerk. Der Befehl `mutation` und `[mutation]`
  in `nachweis.toml` kommen hinzu.
- **Bestehende Teile:**
  - Matrix (HTML und CSV): eine Spalte hinten.
  - Der aspec-Leser liest zusätzlich die Quellzeile der Verweise.
  - Die Testzuordnung übergeht Arbeitskopien.
- **Abhängigkeiten:** Laufzeit bleibt ohne neue Pakete. Das Test-Extra bekommt `mutmut==3.10.0` für den
  Integrationstest.
- **Versionen:** Unterstützt sind mutmut 3.10, StrykerJS ab 10 mit vitest ab 5 und Mull ab 0.39. Die Gründe stehen
  in `design.md`.
- **Nicht in 1.2.0:**
  - Ausführen der Werkzeuge durch `nachweis`.
  - Testgenaue Zuordnung bei Mull und mutmut, dafür bräuchte es einen Lauf je Test.
  - Der Vermerk in Export und Abnahmeprotokoll.
  - KI-Mutanten (1.3.0).
