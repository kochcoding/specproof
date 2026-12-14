# Tasks

Branch `fix/init-hinweise`, nach dem Merge dieses Vorschlags. Zuerst archivieren: Ein Verweis auf
`req~init-grundausstattung~3` lässt `python -m nachweis pruefen` scheitern, solange die Revision nicht unter
`openspec/specs/` steht.

## 1. Hinweise nur, wenn etwas fehlt (#33)

- [x] 1.1 Vorschlag archivieren: `npx --yes @fission-ai/openspec@2.3.0 archive init-hinweise --yes` mit `DO_NOT_TRACK=1`
- [x] 1.2 `src/nachweis/grundausstattung.py`, Funktion `lege_an`: Hinweis zu `openspec/config.yaml` nur, wenn eine nicht leere Zeile des Regelblocks aus `_openspec_regeln()` (ohne Einrückung verglichen) in der Datei fehlt; Hinweis zu `.gitignore` nur, wenn `ausgabe/` oder `.cache/` als Zeile fehlt, und dann nur die fehlenden nennen. Vorbild für den Vergleich: `_claude` (`if not any(zeile.strip() == EINBINDUNG …)`) – für `req~init-grundausstattung~3`
- [x] 1.3 Verweise `req~init-grundausstattung~2` auf `~3` heben (`src/nachweis/grundausstattung.py`, `tests/test_grundausstattung.py`, `tests/test_ablauf.py`)
- [x] 1.4 Tests für die Szenarien „OpenSpec-Regeln fehlen“, „OpenSpec-Regeln vorhanden“, „Vorhandene .gitignore“ (mit und ohne die Zeilen) und „Zweiter Aufruf“; jede Zusicherung „kein Hinweis“ mit einer Gegenprobe im selben Lauf, in der der Hinweis erscheint
- [x] 1.5 `pytest`, `python -m nachweis pruefen` und `python -m nachweis validiere` grün
