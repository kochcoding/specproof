# nachweis – Anforderungen nachweisen

[![Nachweis](https://github.com/kochcoding/requirementManagement/actions/workflows/nachweis.yml/badge.svg)](https://github.com/kochcoding/requirementManagement/actions/workflows/nachweis.yml)

`nachweis` ist ein Python-Werkzeug, um Anforderungen zu vereinbaren, Änderungen zu kontrollieren und ihre
Erfüllung nachzuweisen – für Kunden- und Entwicklungsprojekte mit und ohne Software.

Am Ende eines Projekts belegt es für jede vereinbarte Anforderung, **womit, wann und mit welchem
Ergebnis** sie geprüft wurde. Alle Unterlagen entstehen aus dem Repository, deshalb passen Kennungen,
Texte, Commit und Ergebnisse immer zusammen.

| Kennung | Revision | Titel | Beleg | Geprüfte Version | Datum | Ergebnis |
|---|---|---|---|---|---|---|
| `req~alarm` | 2 | Alarm über 28 °C | Test: test_alarm – bestanden | a3f9c2e81b07 | 2026-12-04 | erfüllt |
| `req~messgenauigkeit` | 1 | Messgenauigkeit ±0,5 K | Messung: mp-01.toml – bestanden (M. Muster) | v1.1 | 2026-12-03 | erfüllt |
| `req~export` | 1 | CSV-Export | Test: test_export – kein Ergebnis | | | nicht geprüft |
| `req~knopfzelle` | 1 | Ein Jahr mit einer Knopfzelle | Analyse: an-01.toml – nicht umsetzbar (M. Muster): Sensor braucht 45 µA … | Muster 1 | 2026-12-04 | begründet nicht umgesetzt |

*Ausschnitt einer Nachweismatrix. Sie entsteht als HTML und CSV, im Kopf stehen Baseline, Commit und
Zeitpunkt.*

## Was es kann

- **Nachweiskette prüfen:** Jede Anforderung trägt eine feste Kennung mit Revision. Umsetzung und Tests
  verweisen darauf, und die Prüfung meldet jede Lücke, jede doppelte Kennung und jeden Verweis auf eine
  veraltete Revision – auch aus Assembler, VHDL, Makefiles und weiteren Dateitypen.
- **Fünf Stufen der Verbindlichkeit** (`MUST`, `MUST NOT`, `SHOULD`, `SHOULD NOT`, `MAY`), jede mit klarem
  Abschluss: Eine `SHOULD`-Anforderung ist offen, bis sie umgesetzt und belegt oder mit Nachweis begründet
  ist; eine `MAY`-Anforderung zählt erst, wenn sie umgesetzt ist.
- **Nachweismatrix** aus Testergebnissen (JUnit-XML) und manuellen Nachweisen – Inspektion, Messung,
  Demonstration, Analyse – mit Prüfer, Datum und geprüfter Version.
- **Freigabedokument** für den Auftraggeber: alle Anforderungen lesbar, ohne Markdown, ab der zweiten
  Freigabe mit den Änderungen seit der letzten.
- **Änderungsprotokoll** zwischen zwei Ständen; Textänderungen ohne erhöhte Revision werden eigens markiert.
- **Abnahmeprotokoll** mit offenen Punkten, begründeten Abweichungen, Mängelliste, Abnahmeerklärung und
  Unterschriftsfeldern.
- **Export** aller Anforderungen mit ihren Nachweisen als ein druckfertiges Dokument, auf Wunsch ohne
  interne Anforderungen.
- **Mutationsvermerk:** Ergebnisse von mutmut, StrykerJS und Mull je Anforderung in der Matrix – ein Hinweis,
  wie gut die Tests Fehler im Code bemerken. Er ändert kein Ergebnis und gilt nur, solange der Code gleich bleibt.
- **Baselines nur mit Freigabe:** Ein Baseline-Tag ohne Freigabedatensatz oder ein nachträglich
  verschobener Tag ist ein Befund.
- **Einbindung:** ein Befehl für jede CI, ein Baustein für GitHub Actions, eine Grundausstattung für neue
  Projekte.

## Wie es zusammenspielt

| Baustein | Frage | Aufgabe |
|---|---|---|
| [OpenSpec](https://github.com/Fission-AI/OpenSpec) | Was soll gelten? | Anforderungen im Repository; Änderungen laufen als Vorschlag, der vor dem Code freigegeben wird |
| [OpenFastTrace](https://github.com/itsallcode/openfasttrace) | Ist alles verknüpft? | Liest Anforderungen, Code und Tests und meldet fehlende Verknüpfungen |
| `nachweis` | Hat der Beleg bestanden? | Prüft Kennungen, Vollständigkeit und Baselines; erzeugt Matrix, Freigabedokument, Änderungs- und Abnahmeprotokoll |

```
Anforderung (OpenSpec) ──Kennung──▶ Code ──▶ Test / Messprotokoll
        │                                          │
        └──▶ OpenFastTrace: alles verknüpft? ◀─────┘
                        │
              nachweis: alles bestanden?
                        │
       Nachweismatrix und Abnahmeprotokoll
```

Warum diese Kombination: [ADR 0001](docs/adr/0001-basis-openspec-openfasttrace.md).

## Installation

Voraussetzungen: Python ≥ 3.11, Git und Node.js (für die OpenSpec-Validierung). `nachweis` lädt
OpenFastTrace beim ersten Aufruf selbst herunter, in fester Version und mit geprüfter Prüfsumme. Fertige
Pakete gibt es für Windows x64, Linux x64 und macOS arm64; auf anderen Plattformen zeigt `NACHWEIS_OFT` auf
ein vorhandenes OpenFastTrace-Programm.

```bash
pip install "git+https://github.com/kochcoding/requirementManagement@v1.2.1"
```

## Beispiel

[`beispiel/`](beispiel/) ist ein kleines, vollständiges Projekt: ein Temperaturlogger mit je einer
Anforderung, die durch einen Test, eine Messung und eine Inspektion nachgewiesen wird, einer begründeten
Abweichung (`SHOULD`) und einer optionalen Anforderung (`MAY`). Sein README führt Schritt für Schritt von
den Anforderungen über die Freigabe bis zur Abnahme und zum Export. Ein Integrationstest spielt genau diese
Schritte bei jedem CI-Lauf durch.

## In einem Projekt einbinden

**Grundausstattung** – im Projektordner, nach `openspec init`:

```bash
python -m nachweis init                 # Projekt mit Software
python -m nachweis init --ohne-code     # Projekt ohne Software: Inspektion, Messung, Demonstration, Analyse
```

`init` legt `nachweis.toml`, `nachweise/`, `freigaben/`, die Konventionen, die OpenSpec-Regeln und eine
`.gitignore` an, mit `--ohne-code` dazu eine Beispielanforderung. Vorhandene Dateien bleiben unverändert;
die Ausgabe nennt, was angelegt wurde und was von Hand zu ergänzen ist.

**GitHub Actions** – nach den Tests des Projekts, die JUnit-XML nach `ausgabe/junit.xml` schreiben:

```yaml
- uses: actions/checkout@v7
  with:
    fetch-depth: 0                       # Historie und Tags, sonst bricht die Prüfung ab
# … Tests des Projekts …
- uses: kochcoding/requirementManagement/aktion@v1.2.1
  if: ${{ !cancelled() }}
```

Der Baustein installiert `nachweis` in genau der eingebundenen Version und legt Abnahmeprotokoll und
Nachweismatrix als Artefakt `nachweis-berichte` ab – auch wenn etwas fehlschlägt.

**Andere CI** (GitLab, Jenkins, …) – mit voller Git-Historie, Python und Node.js:

```bash
pip install "git+https://github.com/kochcoding/requirementManagement@v1.2.1"
python -m nachweis ci                    # Rückgabewert ≠ 0, wenn ein Schritt fehlschlägt; Dokumente in ausgabe/
```

**Mutationstests** laufen nächtlich oder vor einer Abnahme, nicht bei jedem Push. Das Projekt startet sein
Werkzeug selbst, `nachweis` liest das Ergebnis:

```bash
mutmut run                               # Python; StrykerJS und Mull schreiben einen Bericht im offenen Format
python -m nachweis mutation              # schreibt den Vermerk nachweise/mutation.json
```

Den Vermerk über einen PR einchecken. Die Matrix jedes folgenden Laufs zeigt ihn in der Spalte Mutation und
weist ihn als veraltet aus, sobald sich der Code oder die Tests einer Anforderung ändern. Aufrufe und Grenzen
je Werkzeug: [Konventionen, Abschnitt 9](docs/konventionen.md#9-mutationstests).

## Ablauf eines Projekts

1. **Vereinbaren:** Anforderungen entstehen als OpenSpec-Änderungsvorschlag, jede mit Kennung,
   Verbindlichkeit und den verlangten Nachweisarten.
2. **Freigeben:** `python -m nachweis freigabe --baseline baseline/1.0` erzeugt das Freigabedokument. Nach
   der Unterschrift des Auftraggebers kommen Freigabedatensatz und Tag `baseline/1.0` ins Repository.
3. **Umsetzen und ändern:** Code, Tests und Messprotokolle verweisen auf die Kennungen. Jede Änderung läuft
   über einen Vorschlag; ändert sich eine Anforderung, steigt ihre Revision, und alte Belege gelten als
   veraltet. `python -m nachweis aenderungen --von baseline/1.0` zeigt, was sich geändert hat.
4. **Abnehmen:** `python -m nachweis abnahme` erzeugt Abnahmeprotokoll und Nachweismatrix aus einem Lauf.
   Nicht committete Änderungen oder eine fehlende Freigabe machen das Protokoll zum Entwurf.
   `python -m nachweis export` fasst alle Anforderungen mit ihren Nachweisen in einem Dokument zusammen.

Die verbindlichen Regeln für Anforderungen, Kennungen, Nachweise und Freigaben stehen in den
[Konventionen](docs/konventionen.md).

## Befehle

| Befehl | Zweck |
|---|---|
| `python -m nachweis pruefen` | Kennungen, Vollständigkeit, Baselines und Nachweiskette prüfen |
| `python -m nachweis matrix` | Nachweismatrix als HTML und CSV |
| `python -m nachweis abnahme` | Abnahmeprotokoll und Nachweismatrix aus einem Lauf |
| `python -m nachweis export [--ohne-intern]` | alle Anforderungen mit Nachweisen als ein Dokument, Matrix im selben Lauf |
| `python -m nachweis freigabe --baseline NAME` | Freigabedokument des aktuellen Anforderungsstands |
| `python -m nachweis aenderungen --von STAND` | Änderungsprotokoll zwischen zwei Ständen |
| `python -m nachweis mutation [--bericht DATEI] [--mutmut ORDNER]` | Ergebnis eines Mutationslaufs lesen und als Vermerk ablegen; die Matrix zeigt ihn als Hinweis |
| `python -m nachweis validiere` | OpenSpec in fester Version streng validieren; Stufen `SHOULD` und `MAY` erlaubt |
| `python -m nachweis ci` | fester Ablauf für jede CI: OpenSpec validieren, prüfen, Abnahmeprotokoll |
| `python -m nachweis init` | Grundausstattung in einem Projekt anlegen |
| `python -m nachweis oft …` | OpenFastTrace in der festgelegten Version direkt aufrufen |

Rückgabewerte: 0 in Ordnung, 1 Befunde (bei `matrix` und `abnahme` nur mit `--streng`: eine Anforderung ist
offen), 2 Werkzeug- oder Eingabefehler. `--help` nennt alle Optionen.

## Eigene Nachweise

`nachweis` weist seine eigenen Anforderungen nach ([`openspec/specs/`](openspec/specs/)). Die CI dieses
Repositorys nutzt denselben Baustein wie jedes andere Projekt und scheitert, sobald eine Anforderung nicht
erfüllt ist; Nachweismatrix und Abnahmeprotokoll hängen an jedem Lauf als Artefakt.

## Entwicklung

```bash
pip install -e ".[test]"
pytest
python -m nachweis pruefen
python -m nachweis validiere
```

Das Repository führt einen eigenen Mutationsvermerk (`nachweise/mutation.json`). Er wird vor jedem Release
erneuert, als letzter Schritt im Pull Request der Version:

```bash
NACHWEIS_CACHE="$PWD/.cache" mutmut run    # rund 20 Minuten; ohne die Variable laden die Tests in mutants/ OpenFastTrace neu
python -m nachweis mutation                # schreibt den Vermerk
```

Unter Windows `mutmut run` aufrufen, nicht `python -m mutmut run`. Die Einstellungen stehen unter
`[tool.mutmut]` in `pyproject.toml`.

Änderungen folgen demselben Ablauf wie in jedem Projekt: Vorschlag unter `openspec/changes/`, freigegeben
als Pull Request, dann Umsetzung mit Tests und Archivierung im selben Pull Request. Regeln für Beiträge,
auch von KI-Assistenten: [AGENTS.md](AGENTS.md). Versionen: [CHANGELOG.md](CHANGELOG.md).

## Lizenz

© 2026 kochcoding · [Apache-2.0](LICENSE). `nachweis` lädt OpenFastTrace (GPL-3.0) zur Laufzeit als eigenständiges Programm
herunter und ruft OpenSpec (MIT) über `npx` auf; beide sind nicht Teil dieses Repositorys.

Die Vorlagen für Freigabe und Abnahme sind ein Arbeitsmittel, keine Rechtsberatung.
