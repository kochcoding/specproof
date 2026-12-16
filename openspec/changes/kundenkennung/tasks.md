# Tasks

Ein PR auf `feat/kundenkennung` für #6, Gruppen in dieser Reihenfolge. Gruppe 0 kommt zuerst: Erst nach dem
Archivieren stehen die neuen Kennungen unter `openspec/specs/`, und Tags im Code dürfen auf sie verweisen. Danach
meldet `pruefen` die neuen Anforderungen und Revisionen als Lücken, bis ihre Gruppe umgesetzt ist; die Prüfung
am Ende jeder Gruppe verlangt keine Lücke mehr an den Kennungen dieser Gruppe.

Nach dem Archivieren liegt diese Datei unter `openspec/changes/archive/<datum>-kundenkennung/tasks.md`; dort
abhaken.

## 0. Vorbereitung

- [ ] 0.1 Vorschlag archivieren: `npx --yes @fission-ai/openspec@2.3.0 archive kundenkennung --yes` mit `DO_NOT_TRACK=1`
- [ ] 0.2 `python -m nachweis validiere` grün

## 1. Feldzeile und Liste

- [ ] 1.1 `kennungen.py`: Feldzeile `Kundenkennung:` in `zerlege` (Kommas, mehrere Zeilen, nicht in der Aussage); Befunde leer, doppelt, zusammen mit `Sichtbarkeit: intern` – Tests für `req~KUN-0001~1`, je Szenario einer; das Szenario „Geänderte Zuordnung“ über `aenderungen.vergleiche`
- [ ] 1.2 Neu `kundendokument.py`: Abschnitt `[kundendokument]` lesen, CSV mit Kopfzeile lesen (UTF-8 mit und ohne BOM, Semikolon, Spalten nach Namen), Befunde mit Datei und Zeile – Tests für `req~KUN-0002~1`
- [ ] 1.3 Abgleich in `pruefung.py`: unbekannte und entfallene Kundenkennung als Befund, nicht aufgegriffene als Hinweis; ohne Abschnitt kein Abgleich – Tests für `req~KUN-0003~1`
- [ ] 1.4 `pytest` und `python -m nachweis validiere` grün; `python -m nachweis pruefen` meldet keine Lücke an den Kennungen dieser Gruppe

## 2. Urteil und Release

- [ ] 2.1 Ergebnis je Kundenkennung nach design.md, Entscheidung 5; nicht aufgegriffene Kennung zählt für „abgeschlossen“ wie eine offene Anforderung, „abnahmefähig“ bleibt unberührt – Tests für `req~KUN-0004~1`
- [ ] 2.2 `ablauf.py`: `--release-anhang` bleibt leer bei nicht aufgegriffener Kennung, der Grund nennt sie – Tests für `req~EIN-0014~4`; bestehende Tests auf Revision 4 ziehen
- [ ] 2.3 `pytest` und `python -m nachweis validiere` grün; `python -m nachweis pruefen` meldet keine Lücke an den Kennungen dieser Gruppe

## 3. Bericht und Sichten

- [ ] 3.1 `pruefzeugnis.py`: Formatversion 3 mit `anforderungen[].kundenkennungen` und `kundendokument` (design.md, Entscheidung 6); `FELDER_JE_FORMAT` um Version 3 – Tests für `req~PRZ-0001~4`, `req~KUN-0006~1` (Bericht)
- [ ] 3.2 `sichte`: Formatversionen 1 bis 3, nicht aufgegriffene Kennungen unter „Offen“, fehlende Felder der Version 3 – Tests für `req~PRZ-0004~4`, je ein Bericht der Formatversion 2 und 3 als Testdatum
- [ ] 3.3 `pytest` und `python -m nachweis validiere` grün; `python -m nachweis pruefen` meldet keine Lücke an den Kennungen dieser Gruppe

## 4. Dokumente

- [ ] 4.1 Matrix: Spalte Kundenkennung hinter Bereich, in der PDF nur bei Bedarf – Tests für `req~MAT-0006~6`; bestehende Tests auf Revision 6 ziehen
- [ ] 4.2 Kundenkennungen neben der eigenen Kennung in Freigabedokument, Abnahmeprotokoll und Prüfzeugnis – Tests für `req~KUN-0005~1`, Text aus der PDF lesen wie in den bestehenden Tests
- [ ] 4.3 Prüfzeugnis: Abschnitt Kundendokument und nicht aufgegriffene Kennungen auf dem Deckblatt, auch im Auszug – Tests für `req~KUN-0006~1` (PDF)
- [ ] 4.4 Freigabedokument: Abschnitt Kundendokument mit „Entfällt“ und „Nicht aufgegriffen“ – Tests für `req~KUN-0007~1`
- [ ] 4.5 `pytest` und `python -m nachweis validiere` grün; `python -m nachweis pruefen` meldet keine Lücke an den Kennungen dieser Gruppe

## 5. Vorlagen und Dokumentation

- [ ] 5.1 `nachweis.toml.vorlage`: Abschnitt `[kundendokument]` als Kommentar; `skill.md.vorlage`: Einstellung und Ablauf „Kundendokument übernehmen“ (Liste erstellen, Kapitelüberschriften als „entfällt“ vorschlagen, ein Mensch bestätigt); die Tests, die jede Einstellung und jeden Ablauf im Skill verlangen, bleiben grün
- [ ] 5.2 Konventionen (Vorlage und `docs/`): Abschnitt 2 Feldzeile `Kundenkennung:`, Abschnitt 3 Revision bei geänderter Zuordnung, Abschnitt 8 Formatversion 3 und Abschnitt Kundendokument mit Beispiel
- [ ] 5.3 Beispielprojekt: kleine Liste mit einer entfallenen Kennung, zwei Anforderungen mit Kundenkennung
- [ ] 5.4 README: Kundendokument in der Übersicht und unter den Einstellungen

## 6. Abschluss

- [ ] 6.1 `pytest`, `python -m nachweis pruefen` und `python -m nachweis validiere` grün, ohne Lücke
- [ ] 6.2 Version 1.6.0, CHANGELOG, Mutationsvermerk erneuern (letzter Commit, im PR der Version)
