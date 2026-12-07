# Proposal

## Why

Der erste Mutationslauf über dieses Repository (mutmut 3.10.0, 6033 Mutanten, 19 Minuten) hat gezeigt, dass die
Spalte Mutation bei echtem Code nicht lesbar bleibt. Sie nennt jeden nicht erkannten Mutanten einer Anforderung:

- **Median 25, höchstens 208 Einträge** je Anforderung; 16 von 54 Anforderungen hätten mehr als 50.
- **Die längste Zelle hätte rund 33.500 Zeichen.** Das ist mehr, als eine Zelle in Excel fassen kann
  (32.767 Zeichen). Im HTML stünde eine Seite voller Zeilen in einer Zelle.

Die vollständige Liste gehört in den Vermerk, die Matrix braucht einen Auszug.

## What Changes

- **Spalte Mutation:** höchstens fünf nicht erkannte Mutanten je Anforderung, dahinter die Zahl der übrigen mit
  dem Pfad der Vermerkdatei, etwa „… und 203 weitere nicht erkannt, vollständig in nachweise/mutation.json“.
- **Reihenfolge der fünf:** zuerst „von keinem Test erreicht“ (Code, den kein Test ausführt), dann „überlebt“,
  dann „nur von anderen Tests erkannt“, jeweils nach Datei und Zeile.
- **Ausgabe des Befehls `mutation`:** ebenso höchstens fünf je Anforderung. Die Ausgabe ist an keine Anforderung
  gebunden; sie folgt der Matrix, damit beide dasselbe zeigen.
- **Vermerk unverändert:** Format 1 mit allen nicht erkannten Mutanten. Bestehende Vermerke gelten weiter.
- **Version 1.2.1.**

Bewusst nicht:

- **Vermerk entdoppeln.** Steht ein Mutant im Umfang mehrerer Anforderungen, steht er im Vermerk mehrfach. Im
  Probelauf waren das 1969 Einträge für 700 Mutanten, 573 KB. Entdoppelt wären es 315 KB, in Git gepackt 33 statt
  48 KB je Stand. Dafür bräuchte es ein neues Format, das jeder Leser von Format 1 verstehen müsste. Das lohnt
  nicht.
- **Einstellbare Zahl.** Fünf passen in eine gedruckte Zelle; eine Einstellung mehr wäre eine Stelle mehr, die
  zwei Matrizen unvergleichbar macht.

## Capabilities

### New Capabilities

Keine.

### Modified Capabilities

- `mutation`: Revision 2 von `mutation-in-matrix` – höchstens fünf nicht erkannte Mutanten je Anforderung in der
  Matrix, mit Reihenfolge und Zahl der übrigen.

## Impact

- **Code:** Text der Spalte Mutation und Ausgabe des Befehls `mutation`; der Generator gibt den Pfad der
  Vermerkdatei mit. Die Verweise auf die Anforderung steigen auf Revision 2.
- **Dokumente:** Konventionen Abschnitt 9 (ein Satz), Changelog 1.2.1.
- **Folge:** Danach bekommt dieses Repository seinen eigenen Mutationsvermerk, in einem eigenen PR. Der braucht
  keine neue Anforderung, nur Einstellungen für mutmut und den eingecheckten Vermerk.
