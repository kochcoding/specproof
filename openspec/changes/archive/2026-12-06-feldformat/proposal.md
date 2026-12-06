# Proposal

## Why

Mit 1.1.0 steht die Verbindlichkeit in der Zeile `Verbindlichkeit:`, und die Aussage beschreibt das Verhalten
im Indikativ. 24 der 41 Anforderungen dieses Repositorys stehen noch in der alten Schreibweise mit `SHALL` im
Satz. Sie gelten weiter als `MUST`, aber das eigene Repository soll zeigen, was die Konventionen verlangen:
eine Schreibweise, und Schlüsselwörter nur in der Feldzeile.

## What Changes

- Jede der 24 Anforderungen in alter Schreibweise bekommt das Feldformat: Kennung direkt unter der Überschrift,
  dann `Verbindlichkeit: MUST`, dann die Aussage im Indikativ, dann `Needs:` und die Szenarien.
- Die Aussage wird nur umformuliert: aus „Der Generator SHALL … erzeugen“ wird „Der Generator erzeugt …“.
  Bedeutung, Kennung, Revision, `Needs:` und Szenarien bleiben unverändert. Nach Abschnitt 3 der
  Konventionen ist der Wechsel ins Feldformat mit `MUST` eine reine Umformulierung.
- Keine Anforderung kommt hinzu, keine entfällt, keine wechselt die Stufe.

Erwartete Nebenwirkung: Das Änderungsprotokoll gegenüber einem früheren Stand weist diese 24 Anforderungen als
„Text geändert, Revision gleich“ aus. Das ist gewollt und der Zweck dieser Markierung: eine Umformulierung, die
man bewusst ansieht.

## Capabilities

### New Capabilities

Keine.

### Modified Capabilities

- `abnahmeunterlagen`: 7 Anforderungen ins Feldformat.
- `einbindung`: 5 Anforderungen ins Feldformat.
- `nachweiskette`: 5 Anforderungen ins Feldformat.
- `nachweismatrix`: 7 Anforderungen ins Feldformat.

## Impact

- Nur `openspec/specs/`; kein Code, keine Tests, keine Tags. Da die Revisionen gleich bleiben, gelten alle
  Belege weiter.
- `python -m nachweis pruefen` prüft danach bei allen 41 Anforderungen, dass kein Schlüsselwort in der Aussage
  steht.
