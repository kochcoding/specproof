# Proposal

## Why

Bei der Inspektion des Prüfzeugnisses zu 1.4.0 am 15.12.2026 zeigte sich: Kennungen wie
`req~pruefzeugnis-lesbar~1` lassen sich schlecht nennen, zitieren und im Gespräch wiederfinden. Ein sprechender
Kurzname ist lang, sagt nicht, zu welchem Bereich eine Anforderung gehört, und verleitet zum Umbenennen, wenn
sich der Inhalt ändert.

Üblich sind kurze Kennungen aus einem Bereichskürzel und einer Nummer, etwa `SEC-0001`. Das Kürzel ist über
eine **Legende** einem Bereich zugeordnet (SEC → Security, SAF → Safety). Welche Bereiche ein Projekt hat,
legt es selbst fest; das Werkzeug liefert eine Standardlegende.

Machbar ist das ohne neues Werkzeug: Eine Probe am 15.12.2026 mit `req~SAF-0001~1` und `req~MES-0001~1` im
Beispielprojekt lief durch OpenSpec 2.3.0, OpenFastTrace 4.12.1, `pruefen`, Matrix, Bericht und PDF, ohne
Änderung am Werkzeug. Es fehlen die Legende, ihre Prüfung, eine Hilfe für die nächste freie Nummer und die
Anzeige des Bereichs.

Der Zeitpunkt ist jetzt: Vor der Veröffentlichung und vor dem ersten Projekt auf Basis von `nachweis`
kostet die Umstellung nur dieses Repository. Danach wäre sie für jeden Nutzer ein Bruch.

## What Changes

- **Legende** in `nachweis.toml`, Abschnitt `[kuerzel]`: je Zeile ein Kürzel aus drei Großbuchstaben und
  sein Bereich, etwa `SEC = "Security"`. Die Prüfung meldet einen ungültigen Eintrag.
- **Format mit Legende:** Der Kurzname einer Anforderung ist `<KÜRZEL>-<NNNN>` – ein Kürzel der Legende, ein
  Bindestrich und eine vierstellige Nummer ab `0001`, fortlaufend je Kürzel. Die Revision bleibt:
  `req~SEC-0001~1`, im Text „SEC-0001 Rev. 1“. `python -m nachweis pruefen` meldet jede Kennung, die nicht
  passt oder deren Kürzel nicht in der Legende steht.
- **Freiwillig:** Ohne Abschnitt `[kuerzel]` gelten die sprechenden Kurznamen wie bisher, und die Prüfung
  sieht sich ihr Format nicht an. Bestehende Projekte ändern nichts.
- **Neuer Befehl `python -m nachweis kennung <KÜRZEL>`:** gibt die Kennung mit der nächsten freien Nummer des
  Kürzels aus. Er zählt alle Nummern, die in den Spezifikationen und in Änderungsvorschlägen vorkommen, auch
  archivierten – so wird keine Nummer wiederverwendet.
- **Standardlegende:** `python -m nachweis init` legt die Legende in `nachweis.toml` an: FNC Funktion,
  PFM Leistung, INF Schnittstellen, SAF Safety, SEC Security, REL Zuverlässigkeit, USE Bedienbarkeit,
  MNT Wartbarkeit, REG Normen und Recht. Die Beispielanforderung von `init --ohne-code` und die
  OpenSpec-Regeln nutzen das neue Format.
- **Bereich in den Ergebnissen:** Die Nachweismatrix bekommt die Spalte Bereich hinter den bisherigen. Der
  Bericht `pruefzeugnis.json` nennt je Anforderung den Bereich und hat damit die Formatversion 2. Die PDF nennt
  den Bereich je Anforderung. `python -m nachweis sichte` liest Berichte der Formatversionen 1 und 2.
- **Regel:** Eine Kennung ändert sich nie, auch wenn eine Anforderung später einem anderen Bereich zugeordnet
  wird; sonst reißen die Verweise in Code, Tests und Nachweisen. Die Konventionen sagen das, die Beispiele
  darin nutzen das neue Format.
- **Dieses Repository und sein Beispiel stellen um:** eigene Legende nach Themen (ABN, EIN, MUT, KET, MAT,
  PRZ), das Beispiel die Standardlegende. Ein Skript setzt die Kennungen und alle Verweise um und schreibt die
  Zuordnung alt → neu in den Vorschlag. Das ist die einzige Ausnahme von der Regel oben, vor der
  Veröffentlichung.

Bewusst nicht:

- **Befehl zum Umstellen bestehender Projekte.** Er würde Kennungen ändern, auf die Freigaben, Baselines und
  Nachweisdatensätze verweisen. Ein Projekt wählt das Format am Anfang.
- **Gemischte Formate.** Ein Projekt mit Legende hat nur Kennungen im neuen Format; eine sprechende Kennung
  daneben ist ein Befund. Sonst stünde das Format im Belieben jeder einzelnen Anforderung.
- **Kurzform in allen Dokumenten** („SEC-0001 Rev. 1“ statt `req~SEC-0001~1` in Matrix, Protokoll, Export
  und PDF). Das gehört zur neuen Gestaltung des Prüfzeugnisses (#40).
- **Bereich in Freigabedokument, Abnahmeprotokoll, Änderungsprotokoll und Export.** Kommt, wenn ein Anwender
  es braucht.
- **Zuordnung Kürzel ↔ Ordner der Spezifikation prüfen.** Ein Projekt darf Bereiche nach Themen oder nach
  Qualitätsmerkmalen schneiden; das Werkzeug schreibt keines vor.

## Capabilities

### New Capabilities

Keine.

### Modified Capabilities

- `nachweiskette`: neu `kuerzel-legende`, `kuerzel-format` und `kuerzel-naechste`.
- `einbindung`: Revision 4 von `init-grundausstattung` (Standardlegende, Beispielanforderung und Regeln im
  neuen Format), Revision 5 von `beispielprojekt` (Kennungen mit Kürzel, Bericht des Bestandteils im
  Format 1).
- `nachweismatrix`: Revision 4 von `matrix-ausgabe` (Spalte Bereich).
- `pruefzeugnis`: Revision 2 von `pruefzeugnis-bericht` (Bereich, Formatversion 2), `pruefzeugnis-pdf`
  (Bereich) und `pruefzeugnis-sichten` (Formatversionen 1 und 2).

## Impact

- **Code:** Legende lesen und prüfen (`pruefung.py`, `kennungen.py`), Befehl `kennung` in `__main__.py`,
  Spalte Bereich (`matrix.py`, `ausgabe.py`), Bericht im Format 2 und Sichten beider Formate
  (`pruefzeugnis.py`), Bereich in der PDF (`pdf.py`). Verweise auf die Anforderungen mit neuer Revision
  steigen mit.
- **Vorlagen:** `nachweis.toml`, `nachweis-ohne-code.toml`, `beispiel-spec.md`, `openspec-config.yaml`,
  `konventionen.md`, `skill.md`.
- **Dokumente:** Konventionen (Abschnitt 2 neu gefasst, Beispiele, Abschnitt 8 Format 2), README, Skill,
  Beispiel, `openspec/config.yaml` dieses Repositorys, Changelog 1.5.0.
- **Umstellung dieses Repositorys:** alle 73 Kennungen (70 heute und die drei neuen), die Verweise in `src/`,
  `tests/` und `aktion/` sowie das Feld `kennung` in den Nachweisdatensätzen, auch in denen, die Lukas
  angelegt hat. Archivierte Vorschläge bleiben unverändert. Der Mutationsvermerk wird am Ende erneuert.
- **Folge für #42:** Der Tag im Bericht kommt in dieselbe Formatversion 2, vor dem Release 1.5.0.
