# Tasks

Ein PR auf `feat/kennung-kuerzel` für #41, Gruppen in dieser Reihenfolge. Gruppe 0 kommt zuerst: Ein Verweis
auf eine Kennung, die noch nicht unter `openspec/specs/` steht, lässt `python -m nachweis pruefen` scheitern.
Nach dem Archivieren meldet `pruefen` die neuen Anforderungen und Revisionen als Lücken, bis ihre Gruppe
umgesetzt ist; die Prüfung am Ende jeder Gruppe verlangt keine Lücke mehr an den Kennungen dieser Gruppe.
Gruppen 1 bis 4 arbeiten mit den heutigen Kennungen, Gruppe 5 stellt um (design.md, Reihenfolge).

Nach dem Archivieren liegt diese Datei unter `openspec/changes/archive/<datum>-kennung-kuerzel/tasks.md`;
dort abhaken.

## 0. Vorbereitung

- [ ] 0.1 Vorschlag archivieren: `npx --yes @fission-ai/openspec@2.3.0 archive kennung-kuerzel --yes` mit `DO_NOT_TRACK=1`
- [ ] 0.2 `python -m nachweis validiere` grün

## 1. Legende und Prüfung

- [ ] 1.1 `pruefung.py`: `[kuerzel]` lesen (`Konfiguration.kuerzel`, `None` ohne Abschnitt); Prüfung der Legende mit den Befunden aus design.md – Tests für `req~kuerzel-legende~1`
- [ ] 1.2 Prüfung der Kurznamen gegen die Legende in `kennungen.py` oder `pruefung.py` – Tests für `req~kuerzel-format~1`, je Szenario einer
- [ ] 1.3 `pytest` und `python -m nachweis validiere` grün; `python -m nachweis pruefen` meldet keine Lücke an den Kennungen dieser Gruppe

## 2. Befehl `kennung`

- [ ] 2.1 `python -m nachweis kennung KÜRZEL` in `__main__.py` nach design.md: Zählung über Spezifikationen und `changes/` daneben, Ausgabe einer Zeile, Rückgabewerte – Tests für `req~kuerzel-naechste~1`
- [ ] 2.2 README (Befehle) und Skill (Befehle, Ablauf „Anforderung anlegen“ mit Abgrenzungsregel); `test_skill_nennt_jeden_befehl` grün
- [ ] 2.3 `pytest` und `python -m nachweis validiere` grün; `python -m nachweis pruefen` meldet keine Lücke an den Kennungen dieser Gruppe

## 3. Bereich in Matrix, Bericht und PDF

- [ ] 3.1 `matrix.py`/`ausgabe.py`: `Zeile.bereich`, Spalte `Bereich` als letzte der CSV, im HTML nur mit Legende – Tests für `req~matrix-ausgabe~4`; Verweise `~3` → `~4`
- [ ] 3.2 `pruefzeugnis.py`: `FORMAT = 2`, Feld `anforderungen[].bereich`; Konventionen Abschnitt 8 (beide Fassungen) mit dem Feld und dem Satz zur Formatversion 1 – Tests für `req~pruefzeugnis-bericht~2`; `req~pruefzeugnis-format~1` bleibt grün
- [ ] 3.3 `sichte` liest die Formatversionen 1 und 2 mit ihren Pflichtfeldern – Tests für `req~pruefzeugnis-sichten~2`, darunter ein Bericht der Formatversion 1 aus 1.4.0 als feste Testdatei
- [ ] 3.4 `pdf.py`: Bereich in der Kopfzeile je Anforderung – Tests für `req~pruefzeugnis-pdf~2`, Text per pypdf
- [ ] 3.5 `pytest` und `python -m nachweis validiere` grün; `python -m nachweis pruefen` meldet keine Lücke an den Kennungen dieser Gruppe

## 4. `init`, Vorlagen und Konventionen

- [ ] 4.1 `nachweis.toml.vorlage` und `nachweis-ohne-code.toml.vorlage` mit der Standardlegende; `beispiel-spec.md.vorlage` mit `FNC-0001`; `openspec-config.yaml.vorlage` mit der Regel aus design.md – Tests für `req~init-grundausstattung~4`; Verweise `~3` → `~4`
- [ ] 4.2 Konventionen Abschnitt 2 nach design.md (beide Fassungen, byte-gleich); Test, dass die Standardlegende in beiden `nachweis.toml`-Vorlagen und in der Tabelle der Konventionen übereinstimmt
- [ ] 4.3 `pytest` und `python -m nachweis validiere` grün; `python -m nachweis pruefen` meldet keine Lücke an den Kennungen dieser Gruppe

## 5. Umstellung dieses Repositorys und des Beispiels

- [ ] 5.1 Skript `openspec/changes/archive/<datum>-kennung-kuerzel/umstellung.py` nach design.md; Legende dieses Repositorys in `nachweis.toml`, Standardlegende in `beispiel/nachweis.toml`
- [ ] 5.2 Skript ausführen, `umstellung.csv` daneben; Beispiele der Konventionen (Abschnitte 2, 4, 5, 12, beide Fassungen), README, Skill und `beispiel/README.md` auf die neuen Kennungen; `openspec/config.yaml` mit der Regel aus design.md
- [ ] 5.3 Integrationstest des Beispiels: Szenarien von `req~beispielprojekt~5` (Kennungen mit Kürzel, Bericht des Bestandteils im Format 1); Verweise `~4` → `~5`
- [ ] 5.4 Eigener Commit nur mit der Umstellung; `pytest`, `python -m nachweis pruefen` und `python -m nachweis validiere` grün ohne Handarbeit an Tests

## 6. Abschluss

- [ ] 6.1 Keine Versionsnummer, kein Eintrag in `CHANGELOG.md` und kein neuer Mutationsvermerk: Alle drei gehören in den PR, der 1.5.0 abschließt (nach #42 und #40). Die Punkte für den Changelog stehen im PR-Text.
- [ ] 6.2 PR-Text: Zuordnung alt → neu verlinken, Liste der geänderten Nachweisdatensätze; Merge, Tag und Release macht ein Mensch
