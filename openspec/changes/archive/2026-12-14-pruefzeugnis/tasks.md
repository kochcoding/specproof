# Tasks

Ein PR auf `feat/pruefzeugnis` für #28 bis #32, Gruppen in dieser Reihenfolge. Gruppe 0 kommt zuerst: Ein
Verweis auf eine Kennung, die noch nicht unter `openspec/specs/` steht, lässt `python -m nachweis pruefen`
scheitern (design.md, Geprüfte Grundlagen). Nach dem Archivieren meldet `pruefen` die neuen Anforderungen als
Lücken, bis ihre Gruppe umgesetzt ist. Die Prüfung am Ende jeder Gruppe verlangt deshalb: keine Lücke mehr an
den Kennungen dieser Gruppe. Lücken späterer Gruppen und der Nachweise durch einen Menschen bleiben stehen.

Nach dem Archivieren liegt diese Datei unter `openspec/changes/archive/<datum>-pruefzeugnis/tasks.md`; dort
abhaken.

## 0. Vorbereitung

- [x] 0.1 Vorschlag archivieren: `npx --yes @fission-ai/openspec@2.3.0 archive pruefzeugnis --yes` mit `DO_NOT_TRACK=1`. In `openspec/specs/pruefzeugnis/spec.md` den Abschnitt `## Purpose` füllen (OpenSpec setzt „TBD“): „Das Prüfzeugnis zeigt Dritten, was ein Release belegt hat: als PDF für Menschen und als Bericht mit Prüfsumme für Werkzeuge und KI-Assistenten. Es entsteht im selben Lauf wie Nachweismatrix und Abnahmeprotokoll.“
- [x] 0.2 `python -m nachweis validiere` grün

## 1. Maschinenlesbarer Bericht (#29)

- [x] 1.1 Modul `src/nachweis/pruefzeugnis.py`: Bericht aus Matrix, Projekt, Vorbehalten und Werkzeugversion nach design.md, Prüfsumme, Schreiben; `generator.abnahme` schreibt `pruefzeugnis.json` – Tests für `req~pruefzeugnis-bericht~1` und das Szenario „Nur anders formatiert“ von `req~pruefzeugnis-pruefsumme~1`
- [x] 1.2 Tabelle der Felder und Verfahren der Prüfsumme in den Konventionen, Abschnitt 8, in `docs/konventionen.md` und `src/nachweis/vorlagen/konventionen.md.vorlage` (byte-gleich); Test, der die Feldnamen aus `docs/konventionen.md` liest und mit einem erzeugten Bericht vergleicht – Tests für `req~pruefzeugnis-format~1`
- [x] 1.3 Befehl `python -m nachweis sichte DATEI` in `__main__.py` mit der Ausgabe und den Rückgabewerten aus design.md – Tests für `req~pruefzeugnis-sichten~1` und die übrigen Szenarien von `req~pruefzeugnis-pruefsumme~1`
- [x] 1.4 `pytest` und `python -m nachweis validiere` grün; `python -m nachweis pruefen` meldet keine Lücke an den Kennungen dieser Gruppe

## 2. PDF (#28)

- [x] 2.1 `pyproject.toml`: `dependencies = ["reportlab>=5.1,<6"]`, `pypdf` bei `[test]` (ADR 0003)
- [x] 2.2 Modul `src/nachweis/pdf.py` nach design.md; `generator.abnahme` schreibt `pruefzeugnis.pdf` aus derselben Matrix und mit der Prüfsumme des Berichts – Tests für `req~pruefzeugnis-pdf~1`, den Entwurfsvermerk mit Gegenprobe ohne Vorbehalt im selben Test, Text per pypdf
- [x] 2.3 Tabelle der Ersatzzeichen; Test, dass jedes Zeichen der Spezifikationen dieses Repositorys und des Beispiels nach der Ersetzung in Vera darstellbar ist (ADR 0003, Punkt 2)
- [x] 2.4 `ci`: dritter Schritt heißt „Abnahmeprotokoll, Nachweismatrix und Prüfzeugnis“; Verweise `req~ci-ablauf~1` auf `~2` heben (`src/nachweis/ablauf.py`, `tests/test_ablauf.py`) – Tests für die Szenarien von `req~ci-ablauf~2`
- [x] 2.5 Im PR-Text unter „Nachweise durch einen Menschen“ die Prüfanweisung für `req~pruefzeugnis-lesbar~1` aus design.md und der Weg zur PDF: Artefakt `nachweis-berichte` des PR-Laufs, verlinkt
- [x] 2.6 `pytest` und `python -m nachweis validiere` grün; `python -m nachweis pruefen` meldet keine Lücke an den Kennungen dieser Gruppe außer `req~pruefzeugnis-lesbar~1` (Nachweis durch einen Menschen)

## 3. Prüfzeugnis am Release (#30)

- [x] 3.1 Modul `src/nachweis/anhang.py` mit `entscheide` nach design.md; Option `ci --release-anhang DATEI` – Tests für `req~release-anhang~1`, je Fall der Tabelle in design.md einer, dazu der Rückgabewert
- [x] 3.2 `aktion/action.yml`: bei `release` `ci --release-anhang` und `gh release upload`, Eingabe `token`, Zusammenfassung des Laufs; sonst unverändert – Test für das Szenario „Kein Release“
- [x] 3.3 `.github/workflows/nachweis.yml`: Auslöser `release: types: [published]`, eigener Job `release` mit `permissions: contents: write`; `pruefen` und `tests` laufen bei `release` nicht. Keine Tags und keine Releases zum Ausprobieren anlegen.
- [x] 3.4 README (Einbindung) und Konventionen (Abschnitt 8, beide Fassungen): Auslöser, Rechte, Verhalten bei Entwurf
- [x] 3.5 `pytest` und `python -m nachweis validiere` grün; `python -m nachweis pruefen` meldet keine Lücke an den Kennungen dieser Gruppe

## 4. KI-Assistenten (#31)

- [x] 4.1 `src/nachweis/vorlagen/skill.md.vorlage`: Ablauf 8 „Prüfzeugnis eines Bestandteils sichten“ mit fester Form und Vorschlag statt Datensatz; Befehl `sichte` unter „Befehle“ – Tests für `req~ki-pruefzeugnis-sichten~1`; `test_skill_nennt_jeden_befehl` grün
- [x] 4.2 Konventionen Abschnitt 11 (beide Fassungen): Ablauf in einem Satz mit Verweis auf den Skill. `AGENTS.md`-Abschnitt bleibt unverändert (design.md).
- [x] 4.3 `python -m nachweis pruefen` meldet `req~ki-anweisungen-aktuell~1` weiter als erfüllt (Version im Skill)
- [x] 4.4 `pytest` und `python -m nachweis validiere` grün; `python -m nachweis pruefen` meldet keine Lücke an den Kennungen dieser Gruppe außer `req~ki-pruefzeugnis-wirkt~1` (Nachweis durch einen Menschen)

## 5. Bestandteile und Beispiel (#32)

- [x] 5.1 Konventionen, neuer Abschnitt 12 „Bestandteile aus anderen Repositorys“ nach design.md (beide Fassungen)
- [x] 5.2 Beispiel: Bestandteil `sensormodul` 2.1.0 nach design.md – Stückliste, sechste Anforderung, Bericht und PDF des Bestandteils, Inspektionsdatensatz, Versionskonstante, zwei Tests; `beispiel/README.md` mit sechs Anforderungen – für `req~beispielprojekt~4`
- [x] 5.3 Integrationstest: Verweise `req~beispielprojekt~3` auf `~4` heben (`tests/test_beispiel.py`), Szenarien von `req~beispielprojekt~4`
- [x] 5.4 Beispiel einer Zusammenfassung im Skill, erzeugt aus dem Bericht des Bestandteils aus 5.2 (gehört zu #31, Punkt 4 der Endbedingung)
- [x] 5.5 `pytest` und `python -m nachweis validiere` grün; `python -m nachweis pruefen` meldet keine Lücke an den Kennungen dieser Gruppe

## 6. Abschluss der Version (#32)

- [x] 6.1 Version 1.4.0 in `src/nachweis/__init__.py`; `CHANGELOG.md` 1.4.0 mit dem Tag des Merge, darin die neue Abhängigkeit; `@v1.3.0` auf `@v1.4.0` in `README.md` und im Kopfkommentar von `aktion/action.yml`
- [x] 6.2 `pytest`, `python -m nachweis pruefen` und `python -m nachweis validiere` grün bis auf die beiden Nachweise aus Gruppe 7
- [x] 6.3 Mutationsvermerk erneuern als letzter Commit der Sitzung (README, Abschnitt Entwicklung)
- [x] 6.4 PR-Text: „Nachweise durch einen Menschen“ mit beiden Abläufen aus design.md; Merge, Tag und Release macht ein Mensch

## 7. Nachweise durch einen Menschen (Lukas)

- [ ] 7.1 Inspektion nach design.md; Lukas legt `nachweise/in-01-pruefzeugnis-pdf.toml` an – belegt `req~pruefzeugnis-lesbar~1`
- [ ] 7.2 Demonstration nach design.md; Lukas legt `nachweise/demo-02-ki-pruefzeugnis.toml` an – belegt `req~ki-pruefzeugnis-wirkt~1`
