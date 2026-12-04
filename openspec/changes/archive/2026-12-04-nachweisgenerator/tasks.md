# Tasks

## 1. Testergebnisse einlesen

- [x] 1.1 JUnit-XML lesen (mehrere Dateien, Ergebnis je Testname: bestanden, fehlgeschlagen, Fehler, übersprungen; Parameterteil abtrennen; doppelte Namen als Fehler) – Tests mit `[utest~…->req~ergebnis-durchgefallen~1]` und `req~ergebnis-fehlt~1`, `pytest` grün
- [x] 1.2 Ergebnisregel je Anforderung umsetzen (nicht erfüllt / nicht geprüft / erfüllt) – Tests für beide Anforderungen, `pytest` grün

## 2. Manuelle Nachweise

- [x] 2.1 Format der Nachweisdatensätze in `docs/konventionen.md` beschreiben und ein Beispiel unter `tests/daten/` ablegen – Datei vorhanden, im PR sichtbar
- [x] 2.2 Datensätze lesen und auf Pflichtangaben prüfen – Tests für `req~manueller-nachweis~1`, `pytest` grün
- [x] 2.3 Belege zu alten Revisionen als veraltet werten – Tests für `req~veraltete-revision~1`, `pytest` grün

## 3. Matrix erzeugen

- [x] 3.1 Kopf mit Baseline, Commit, Zeitpunkt und Entwurfsvermerk aus `git` – Tests für `req~versionsstempel~1`, `pytest` grün
- [x] 3.2 Ausgabe als HTML (druckfertig) und CSV mit Zusammenfassung – Tests für `req~matrix-ausgabe~1`, `pytest` grün
- [x] 3.3 Befehl `python -m nachweis matrix` und Aufruf in der CI; die Matrix des Repositorys selbst wird als Artefakt hochgeladen – CI-Lauf grün, Artefakt vorhanden

## Workflow follow-up

- Im selben PR nach der Umsetzung archivieren (`openspec archive nachweisgenerator`): Die Anforderungen gehen nach `openspec/specs/nachweismatrix/` über, und die Prüfung verlangt ab dann ihre Belege. So ist `main` nie in einem Zustand, in dem gültige Anforderungen unbelegt sind.
