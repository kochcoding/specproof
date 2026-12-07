# Tasks

## 1. Matrix und Befehl

- [x] 1.1 Spalte Mutation: höchstens fünf nicht erkannte Mutanten, zuerst „von keinem Test erreicht“, dann „überlebt“, dann „nur von anderen Tests erkannt“, jeweils nach Datei und Zeile; dahinter die Zahl der übrigen mit dem Pfad der Vermerkdatei – Tests für `req~mutation-in-matrix~2`, Verweise auf Revision 2
- [x] 1.2 Ausgabe von `python -m nachweis mutation` ebenso auf fünf je Anforderung kürzen

## 2. Dokumente und Release

- [x] 2.1 Konventionen und Vorlage (Abschnitt 9) nachziehen
- [x] 2.2 Version 1.2.1 in `src/nachweis/__init__.py`, Changelog 1.2.1 mit dem Datum der PR-Eröffnung – `pytest`, `python -m nachweis pruefen`, `python -m nachweis validiere` grün

## Abschluss

- Im selben PR nach der Umsetzung archivieren (`openspec archive mutation-matrix-begrenzt`).
- Danach, in einem eigenen PR: Mutationsvermerk für dieses Repository (Einstellungen für mutmut, Vermerk).
