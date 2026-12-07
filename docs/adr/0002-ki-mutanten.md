# ADR 0002 – KI-Mutanten: vorgesehen, gebaut mit dem ersten Anwendungsfall

- **Status:** angenommen
- **Datum:** 07.12.2026

## Kontext

Seit 1.2.0 liest `nachweis` die Ergebnisse von Mutationswerkzeugen und zeigt je Anforderung, wie viele
Mutanten ihre Tests erkennen. Werkzeuge gibt es für Python (mutmut), JavaScript und TypeScript (StrykerJS)
sowie C und C++ (Mull, nur Linux und macOS). Für Assembler, VHDL, Linkerskripte, CMake oder PowerShell gibt es
keines; Verweise aus diesen Dateien liest `nachweis` seit 1.1.0.

Eine KI kann Mutanten vorschlagen, auch für diese Sprachen, und sie aus der Aussage und den Szenarien einer
Anforderung ableiten: „Grenze 28 statt 28,5“ statt „`>` wird `>=`“. Das ist näher an der Frage der Abnahme,
ob die Tests einen Verstoß gegen die Anforderung bemerken.

Dagegen spricht der eigene Befund: Der Mutationslauf über dieses Repository (mutmut 3.10.0, 6077 Mutanten)
fand keine einzige Stelle ohne Mutanten. Bei Sprachen mit Werkzeug fehlen keine Mutanten; dort liegt die
Lücke bei den 1772 überlebenden. Ein Bedarf besteht also nur bei Code in Sprachen ohne Werkzeug, und den hat
dieses Repository nicht.

## Entscheidung

1. **Vorgesehen, aber erst mit einem Anwendungsfall gebaut.** Umgesetzt wird, sobald ein Projekt mit Code in
   einer Sprache ohne Mutationswerkzeug den Bedarf hat. Es dient dann als Prüfstein, wie dieses Repository für
   1.2.0. Bis dahin bleibt es bei dieser Entscheidung.
2. **`nachweis` ruft keine KI auf.** Es schreibt je Stelle eine Aufgabe: Anforderung mit Aussage und
   Szenarien, Code im Umfang des Verweises, Zahl der gewünschten Vorschläge. Jedes Werkzeug kann sie
   abarbeiten, auch ein lokales Modell. So bleibt `nachweis` werkzeugneutral (ADR 0001) und ohne Abhängigkeit
   zur Laufzeit. Ob Quelltext eines Kunden an einen externen Dienst geht, entscheidet das Projekt, nicht das
   Werkzeug.
3. **Nur geprüfte Mutanten zählen.** Ein Mensch prüft jeden Vorschlag: Ist der Fehler plausibel, verhält sich
   der Code anders als vorher, gehört er zur Anforderung? Erst dann zählt der Mutant.
4. **Geprüfte Mutanten liegen als Patch im Repository**, etwa unter `nachweise/mutanten/`, mit Kopf:
   Anforderung mit Revision, Stelle, Beschreibung, Prüfer und Datum. Das ist eine bewusste Ausnahme vom
   Grundsatz aus 1.2.0, keinen mutierten Code abzulegen. Der Grundsatz gilt für Mutanten der Werkzeuge
   weiter, die jeder Lauf neu erzeugt. Ein geprüfter Mutant dagegen ist ein Prüfmittel wie ein Testfall: Nur
   abgelegt ist er wiederholbar und nachvollziehbar. Lässt sich ein Patch nicht mehr einspielen, weil sich der
   Code geändert hat, gilt er als veraltet.
5. **`nachweis` führt den Testlauf gegen geprüfte Mutanten selbst.** Je Patch legt es eine Wegwerf-Kopie an,
   spielt den Patch ein und führt den Testbefehl aus `nachweis.toml` aus. Endet der Befehl mit einem Wert
   ungleich 0, ist der Mutant erkannt; überschreitet er das Zeitlimit, gilt das wie bei den Werkzeugen als
   erkannt. Das Ergebnis ist ein Bericht im offenen Format, den `python -m nachweis mutation` liest wie jeden
   anderen. Auch das ist eine Ausnahme von 1.2.0 („`nachweis` startet keine Werkzeuge“): Gestartet wird nur
   der Testbefehl des Projekts, wie in einer CI. Für Sprachen ohne Werkzeug täte es sonst niemand. Das
   Arbeitsverzeichnis bleibt unberührt.
6. **Voraussetzung: Umfang für Dateitypen ohne Klammern.** Für Assembler und VHDL ist der Umfang eines
   Verweises heute nicht bestimmt. Ohne eine Regel dafür ließe sich kein KI-Mutant dort einer Anforderung
   zuordnen. Die Regel kommt als eigener Änderungsvorschlag vor der Umsetzung.

Offen bis zum Änderungsvorschlag: das Format von Aufgabe und Patch-Kopf, die Zahl der Vorschläge je Stelle,
das Zeitlimit und die Umfangsregel aus Punkt 6.

## Betrachtete Alternativen

| Alternative | Warum nicht |
|---|---|
| `nachweis` ruft eine KI auf | Bindung an einen Anbieter, Schlüssel und Kosten im Werkzeug, Quelltext verlässt ungefragt den Rechner; widerspricht ADR 0001. |
| Mutanten nicht ablegen, jedes Mal neu vorschlagen | Nicht wiederholbar: Eine KI schlägt bei jedem Lauf anderes vor, und ein Mensch müsste jedes Mal neu prüfen. |
| Nur das Ergebnis lesen, Testlauf beim Projekt | Konsequent zu 1.2.0, aber für Sprachen ohne Werkzeug baut den Ablauf aus Einspielen, Testen und Zurücksetzen sonst niemand. |
| Jetzt bauen | Kein eigener Bedarf und kein Prüfstein; Format und Umfangsregel wären geraten. |
| KI auf überlebende Mutanten ansetzen (gleichwertige aussortieren, Tests vorschlagen) | Eigene Frage, nicht Teil dieser Entscheidung. Hilft bei Sprachen mit Werkzeug, wo die Lücke tatsächlich liegt. |

## Folgen

- Zwei Grundsätze aus 1.2.0 bekommen je eine eng begrenzte Ausnahme: abgelegt wird nur geprüfter mutierter
  Code, und gestartet wird nur der Testbefehl des Projekts.
- Der Testbefehl läuft einmal je geprüftem Mutanten. Bei Firmware mit Simulator oder Hardware kann das lange
  dauern; die Kosten liegen beim Projekt.
- Die Prüfung jedes Vorschlags kostet Zeit eines Menschen. Wie viele Vorschläge je Stelle sinnvoll sind,
  zeigt erst der Anwendungsfall.
- Die Versionsnummer ist nicht festgelegt. Was vorher fertig wird, bekommt die nächste.
