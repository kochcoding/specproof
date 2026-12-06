# Tasks

## 1. Berichte lesen

- [ ] 1.1 Leser für das offene Format (Schemaversion 1.x): Pflichtfelder, `Pending`, Hauptversion; Testdaten sind echte Berichte von StrykerJS 10.1.1 und Mull 0.39.1 ohne lokale Pfade – Tests für `req~mutation-bericht~1`, `req~mutation-bericht-abgelehnt~1`
- [ ] 1.2 Pfade außerhalb des Projekts über das längste Endstück zuordnen, Mehrdeutigkeit ablehnen – Tests für `req~mutation-pfade~1`
- [ ] 1.3 Quelltext im Bericht mit der Datei vergleichen, Zeilenenden vereinheitlicht – Tests für `req~mutation-stand~1`
- [ ] 1.4 Leser für den Arbeitsordner von mutmut 3.10: Status aus Exit-Code, Zeile aus `source_span_by_key`, Beschreibung aus dem Vergleich von Original und Mutante, Abbruch bei fremdem Aufbau; Testdaten aus einem echten Lauf von mutmut 3.10.0 – Tests für `req~mutation-mutmut~1`

## 2. Auswertung und Vermerk

- [ ] 2.1 aspec-Leser: Quellzeile der Verweise; Umfang für Python (`ast`) und C, C++, JavaScript, TypeScript (Klammern, Kommentare, Zeichenketten) – Tests für `req~mutation-umfang~1`, `req~mutation-umfang-klammern~1`
- [ ] 2.2 Zählung je Anforderung; Zuordnung zu Tests über `testFiles` nur bei `disableBail`, mit den Regeln der Testzuordnung – Tests für `req~mutation-zaehlung~1`, `req~mutation-zuordnung~1`
- [ ] 2.3 Befehl `mutation` mit `--bericht`, `--mutmut`, `--vermerk` und `[mutation]` in `nachweis.toml`; Vermerkdatei mit Prüfsummen; Stellen ohne Mutanten nennen – Tests für `req~mutation-vermerk~1`, `req~mutation-kein-code~1`, `req~mutation-ohne-mutanten~1`

## 3. Matrix

- [ ] 3.1 Spalte Mutation in HTML und CSV, hinter Verlauf; Ergebnis unberührt – Tests für `req~matrix-ausgabe~3`, `req~mutation-in-matrix~1`
- [ ] 3.2 Gültigkeit über Revision, Verweise und Prüfsummen – Tests für `req~mutation-veraltet~1`
- [ ] 3.3 Testergebnisse aus `.stryker-tmp/`, `mutants/` und `mutants.` übergehen und zählen – Tests für `req~arbeitskopien-ausgenommen~1`

## 4. Konventionen, Beispiel, Release

- [ ] 4.1 Konventionen (`docs/konventionen.md` und Vorlage): Abschnitt Mutationstests mit Aufruf je Werkzeug, `disableBail: true`, vitest ab 5, Mull im Container und nie mit `--dry-run`, Plugin nur am Produktivcode, Arbeitskopien aus Testläufen heraushalten, Grenzen des Umfangs
- [ ] 4.2 Vorlage `nachweis.toml` mit Abschnitt `[mutation]`; README: Befehl `mutation`, Ablauf als nächtlicher Job
- [ ] 4.3 Beispiel: Schritt Mutation im README; Test-Extra mit `mutmut==3.10.0`; Integrationstest mit mutmut und `mutation` – `itest` für `req~beispielprojekt~3`
- [ ] 4.4 Version 1.2.0 in `src/nachweis/__init__.py`, Changelog 1.2.0 mit dem Datum des geplanten Tags – `pytest`, `python -m nachweis pruefen`, `python -m nachweis validiere` grün

## Abschluss

- Im selben PR nach der Umsetzung archivieren (`openspec archive mutation`) und in `openspec/specs/mutation/spec.md` den Abschnitt Purpose ausformulieren.
