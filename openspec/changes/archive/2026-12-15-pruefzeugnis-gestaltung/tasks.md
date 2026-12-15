# Tasks

Ein PR auf `feat/pruefzeugnis-gestaltung` für #40 und #42, Gruppen in dieser Reihenfolge.

- Gruppe 0 kommt zuerst: Ein Verweis auf eine Kennung, die noch nicht unter `openspec/specs/` steht, lässt
  `python -m nachweis pruefen` scheitern.
- Nach dem Archivieren meldet `pruefen` die neuen Anforderungen und Revisionen als Lücken, bis ihre Gruppe
  umgesetzt ist. Die Prüfung am Ende jeder Gruppe verlangt keine Lücke mehr an den Kennungen dieser Gruppe.
- Die Inspektion zu PRZ-0006 Rev. 2 legt Lukas im offenen PR an (Gruppe 7).

Nach dem Archivieren liegt diese Datei unter `openspec/changes/archive/<datum>-pruefzeugnis-gestaltung/tasks.md`;
dort abhaken.

## 0. Vorbereitung

- [ ] 0.1 Vorschlag archivieren: `npx --yes @fission-ai/openspec@2.3.0 archive pruefzeugnis-gestaltung --yes` mit `DO_NOT_TRACK=1`
- [ ] 0.2 `python -m nachweis validiere` grün

## 1. Tags im Stand

- [ ] 1.1 `stand.py`: Feld `Stand.tags` aus `git tag --points-at HEAD` ohne `baseline/*`, sortiert. Tests mit Git-Attrappe und im echten Repository der Testhilfe.
- [ ] 1.2 `pruefzeugnis.py`: Feld `stand.tags` als Pflicht der Formatversion 2. Konventionen Abschnitt 8 in beiden Fassungen: Feld und Satz zur Formatversion 1. Tests für PRZ-0001 Rev. 3; PRZ-0002 bleibt grün.
- [ ] 1.3 `sichte`: Tag in der Zeile Stand, „kein Tag“, Formatversion 1. Tests für PRZ-0004 Rev. 3.
- [ ] 1.4 Matrix als HTML und Abnahmeprotokoll: Tag neben dem Commit. Tests für MAT-0005 Rev. 2 und ABN-0005 Rev. 2.
- [ ] 1.5 `pytest` und `python -m nachweis validiere` grün; `python -m nachweis pruefen` meldet keine Lücke an den Kennungen dieser Gruppe.

## 2. Alle Dokumente am Release

- [ ] 2.1 `anhang.py`, `__main__.py`: fünf Dateien in fester Reihenfolge. `aktion/action.yml` lädt die Liste unverändert hoch; Kommentar und README nachziehen. Tests für EIN-0014 Rev. 2, darunter einer, der alle fünf Dateien auf denselben Commit und Tag prüft.
- [ ] 2.2 `pytest` und `python -m nachweis validiere` grün; `python -m nachweis pruefen` meldet keine Lücke an den Kennungen dieser Gruppe.

## 3. Einstellungen

- [ ] 3.1 `pruefung.py`: `[projekt]` mit `logo_auftraggeber` und `logo_auftragnehmer`, `[pruefzeugnis]` mit `kopfzeile`, `fusszeile`, `nach_bereich` und `einzelheiten` lesen, mit Vorgaben aus design.md.
- [ ] 3.2 Befunde nach design.md: Logo fehlt, kein PNG oder JPG (erste Bytes), Zeile kein Text, zu lang oder mit Umbruch, Schalter kein Wahrheitswert. Tests für PRZ-0009, je Szenario einer, mit Gegenprobe bei 100 Zeichen.
- [ ] 3.3 `pytest` und `python -m nachweis validiere` grün.

## 4. PDF

- [ ] 4.1 `pdf.py` nach design.md auf Basis des Musters: Deckblatt, Übersicht, Abweichungen, Einzelheiten, Hinweise; Kopf- und Fußzeile; Schreibweisen von Kennung, Zeitpunkt und Dokument-ID. Tests für PRZ-0005 Rev. 3, je Szenario einer, Text per pypdf.
- [ ] 4.2 Symbole als Tabelle Ergebnis → Form. Tests für PRZ-0007.
- [ ] 4.3 Gestaltung aus den Einstellungen: Logos (Bilder je Seite per pypdf), eigene Zeilen, Schalter. Fehlerhafte Angaben übergehen und nennen. Tests für PRZ-0008 und das letzte Szenario von PRZ-0009.
- [ ] 4.4 `generator.py`: Einstellungen an `pdf.schreibe` geben; der Bericht bleibt unberührt (Test „Bericht unverändert“).
- [ ] 4.5 `pytest` und `python -m nachweis validiere` grün; `python -m nachweis pruefen` meldet keine Lücke an den Kennungen dieser Gruppe.

## 5. Skill, Vorlagen, Konventionen, README

- [ ] 5.1 Beide `nachweis.toml`-Vorlagen mit den Logozeilen in `[projekt]` und dem Abschnitt `[pruefzeugnis]` mit den Vorgaben, jeweils kommentiert.
- [ ] 5.2 Skill: Abschnitt „Einstellungen“ mit Tabelle und Ablauf. Tests für EIN-0017, darunter der Abgleich mit den Schlüsseln beider Vorlagen.
- [ ] 5.3 Skill, Ablauf 8: Abgleich Version ↔ Tag, Zeile Bestandteil mit Tag, Fall ohne Tag; Beispiel des Sensormoduls anpassen. Tests für EIN-0015 Rev. 2.
- [ ] 5.4 Konventionen Abschnitt 8 (Gestaltung, Einstellungen) und 12 (Tag und Stückliste) in beiden Fassungen; README (Prüfzeugnis, Release-Anhang, Einstellungen).
- [ ] 5.5 `pytest` und `python -m nachweis validiere` grün; `python -m nachweis pruefen` meldet keine Lücke an den Kennungen dieser Gruppe.

## 6. Beispiel

- [ ] 6.1 `beispiel/nachweise/in-02-sensormodul-pruefzeugnis.pdf` aus dem unveränderten Bericht neu setzen; die Prüfsumme in der Stückliste bleibt gleich, und der Integrationstest des Beispiels bleibt grün.

## 7. Abschluss

- [ ] 7.1 PR öffnen. Die CI meldet die Lücke an PRZ-0006 Rev. 2 und erzeugt die PDFs als Artefakt.
- [ ] 7.2 Lukas sichtet nach design.md und legt `nachweise/in-02-pruefzeugnis-gestaltung.toml` im PR an. Danach ist die CI grün.
- [ ] 7.3 Keine Versionsnummer, kein Eintrag in `CHANGELOG.md` und kein neuer Mutationsvermerk; die Punkte für den Changelog stehen im PR-Text. Merge macht ein Mensch.
