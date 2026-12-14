# Proposal

## Why

Ruft man `python -m nachweis init` ein zweites Mal auf, meldet es für `openspec/config.yaml`, man solle die Regeln
übernehmen, und für `.gitignore`, man solle `ausgabe/` und `.cache/` aufnehmen – obwohl der erste Aufruf genau
diese Inhalte selbst angelegt hat. Aufgefallen am 2026-12-14 bei der Demonstration zu 1.3.0 (#33); das Verhalten
gab es schon vorher.

Bei `AGENTS.md` und `CLAUDE.md` prüft `init` den Inhalt schon, bei diesen beiden Dateien nur, ob sie existieren.
Ein falscher Hinweis beim ersten Ausprobieren verleitet dazu, Regeln doppelt einzutragen. Das soll behoben sein,
bevor das Repository öffentlich wird.

Die Behebung ändert eine Anforderung: Das Szenario „Vorhandene Datei“ von `req~init-grundausstattung~2` verlangt
wörtlich, dass bei vorhandener `openspec/config.yaml` die Regeln ausgegeben werden – auch wenn sie schon darin
stehen.

## What Changes

- **Hinweis zu `openspec/config.yaml` nur, wenn eine Regel fehlt.** Verglichen wird jede nicht leere Zeile des
  Regelblocks der Vorlage (ab `rules:`), ohne Einrückung. Fehlt eine, gibt die Ausgabe wie bisher den ganzen
  Block zum Übernehmen aus.
- **Hinweis zu `.gitignore` nur, wenn `ausgabe/` oder `.cache/` als Zeile fehlt**, und er nennt nur die
  fehlenden.
- **Revision 3 von `init-grundausstattung`:** Die Aussage sagt, dass `init` bei einer vorhandenen Datei nur nennt,
  was fehlt; das Szenario „Vorhandene Datei“ wird in diese Fälle geteilt, dazu ein Szenario für den zweiten
  Aufruf.

Bewusst nicht:

- **Vorhandene Dateien ergänzen.** `init` verändert sie weiterhin nicht.
- **YAML auswerten.** Eine Regel, die ein Projekt umformatiert hat, gilt als fehlend; dann kommt der Hinweis wie
  bisher. Das ist harmlos und braucht keinen YAML-Leser.

## Capabilities

### New Capabilities

Keine.

### Modified Capabilities

- `einbindung`: Revision 3 von `init-grundausstattung`.

## Impact

- **Code:** `src/nachweis/grundausstattung.py`, Funktion `lege_an`. Die Verweise auf `init-grundausstattung` steigen
  auf Revision 3, auch in `tests/test_ablauf.py`.
- **Dokumente:** Changelog im Eintrag 1.4.0, den der PR der Version schreibt (#32); sonst keine.
- **Ablauf:** Nach dem Merge dieses Vorschlags die Umsetzung auf `fix/init-hinweise` mit `Closes #33`, im selben PR
  archiviert.
