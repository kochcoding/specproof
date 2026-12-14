# Tasks

## 1. Anweisungen für KI-Assistenten

- [x] 1.1 Vorlagen für den Abschnitt in `AGENTS.md` und den Skill `nachweis`; `init` legt `AGENTS.md`, `CLAUDE.md` und den Skill unter `.claude/skills/` und `.agents/skills/` an und gibt bei vorhandenen Dateien aus, was zu übernehmen ist – Tests für `req~ki-anweisungen~1`
- [x] 1.2 Skill mit allen Befehlen und den sieben Abläufen; Test, der die Befehle aus dem Parser der Kommandozeile liest – Tests für `req~ki-skill-vollstaendig~1`
- [x] 1.3 Version in Marken und Skill-Kopf; `init` ersetzt ältere Skills und den Abschnitt zwischen den Marken; Hinweis in `pruefen` – Tests für `req~ki-anweisungen-aktuell~1`
- [x] 1.4 Ausgabe von `init`: nächster Schritt `openspec init --tools` ohne `--language`; Verweise auf `req~init-grundausstattung~2` – Test für das neue Szenario

## 2. Lizenz der Vorlagen

- [x] 2.1 `src/nachweis/vorlagen/LICENSE` mit CC0-1.0, `pyproject.toml` mit `Apache-2.0 AND CC0-1.0`, Vermerk in Konventionen, Abschnitt und Skill – Tests für `req~vorlagen-frei~1`

## 3. CI und Messung

- [x] 3.1 Job `tests` mit Linux, Windows, macOS × Python 3.11 und 3.13; Befunde auf einem System beheben
- [x] 3.2 Messung mit 500 Anforderungen; Ergebnis in Pull Request und README

## 4. Dokumente und Release

- [x] 4.1 README: Abschnitt KI-Assistenten, Reihenfolge `nachweis init` vor `openspec init`, Lizenz, erprobte Größe; Docstring in `grundausstattung.py`
- [x] 4.2 Konventionen und Vorlage: neuer Abschnitt zu KI-Assistenten
- [ ] 4.3 Version 1.3.0 in `src/nachweis/__init__.py`, Changelog 1.3.0 mit dem Datum der PR-Eröffnung – `pytest`, `python -m nachweis pruefen`, `python -m nachweis validiere` grün; Mutationsvermerk erneuern

## 5. Demonstration (Lukas)

- [ ] 5.1 Demonstration nach `design.md` in einem frischen Projekt; Lukas legt `nachweise/demo-01-ki-anweisungen.toml` an – belegt `req~ki-anweisungen-wirken~1`

## Abschluss

- Im selben PR nach der Umsetzung archivieren (`openspec archive ki-assistenten`).
- Danach, in einem eigenen PR: `SECURITY.md` und `CONTRIBUTING.md`; dann Veröffentlichung.
