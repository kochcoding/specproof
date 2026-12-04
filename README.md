# requirementManagement

Anforderungsmanagement und Erfüllungsnachweis für Kunden- und Entwicklungsprojekte.
Ziel: Am Ende eines Projekts für jede vereinbarte Anforderung belegen können, **womit, wann und mit welchem
Ergebnis** sie nachgewiesen ist.

## Bausteine

| Baustein | Frage | Was er tut |
|---|---|---|
| [OpenSpec](https://github.com/Fission-AI/OpenSpec) | Was soll gelten? | Anforderungen im Repository; Änderungen laufen als Vorschlag, der vor dem Code freigegeben wird |
| [OpenFastTrace](https://github.com/itsallcode/openfasttrace) | Ist alles verknüpft? | Liest Anforderungen, Code und Tests und meldet fehlende Belege |
| `nachweis` (dieses Repository) | Hat der Beleg bestanden? | Prüft Kennungen, Vollständigkeit und Baselines; erzeugt Nachweismatrix, Freigabedokument, Änderungs- und Abnahmeprotokoll |

```
Anforderung (OpenSpec) ──Kennung──▶ Code ──▶ Test
        │                                     │
        └──▶ OpenFastTrace: alles verknüpft? ◀┘
                        │
              nachweis: alles bestanden?
                        │
              Nachweismatrix zum Release
```

Warum diese Kombination: [ADR 0001](docs/adr/0001-basis-openspec-openfasttrace.md).
Regeln für Anforderungen, Kennungen und Tags: [Konventionen](docs/konventionen.md).

## Schnellstart

Voraussetzungen: Python ≥ 3.11, Node.js (für OpenSpec). OpenFastTrace lädt das Werkzeug selbst.

```bash
pip install -e ".[test]"
pytest                                   # Tests
python -m nachweis pruefen --html ausgabe/trace.html
pytest --junitxml=ausgabe/junit.xml && python -m nachweis matrix   # Nachweismatrix (HTML + CSV)
python -m nachweis abnahme              # Abnahmeprotokoll + Nachweismatrix aus einem Lauf
python -m nachweis freigabe --baseline baseline/1.0   # Freigabedokument für den Kunden
python -m nachweis aenderungen --von baseline/1.0     # Änderungsprotokoll seit der Freigabe
python -m nachweis ci                   # alles, was die CI prüft: OpenSpec, Prüfung, Abnahmeprotokoll
```

`python -m nachweis pruefen` endet mit 0, wenn jede Anforderung eine eindeutige Kennung hat, OpenFastTrace
alle Anforderungen gelesen hat und keine Lücke meldet; sonst mit 1 und einer Liste der Befunde.

## In einem Projekt einbinden

**Grundausstattung** – im Projektordner, nach `openspec init`:

```bash
pip install "git+https://github.com/kochcoding/requirementManagement@v1.0.0"
python -m nachweis init                 # Projekt mit Software
python -m nachweis init --ohne-code     # Projekt ohne Software: nur Inspektion, Messung, Demonstration, Analyse
```

`init` legt `nachweis.toml`, `nachweise/`, `freigaben/`, die Konventionen (mit Werkzeugversion) und die
OpenSpec-Regeln an. Vorhandene Dateien bleiben unverändert; was fehlt, nennt die Ausgabe.

**GitHub** – nach den Tests des Projekts, die JUnit-XML nach `ausgabe/junit.xml` schreiben:

```yaml
- uses: actions/checkout@v7
  with:
    fetch-depth: 0                       # Historie und Tags, sonst bricht die Prüfung ab
# … Tests des Projekts …
- uses: kochcoding/requirementManagement/aktion@v1.0.0
  if: ${{ !cancelled() }}
```

Der Baustein installiert das Werkzeug aus sich selbst, also genau in der eingebundenen Version, und legt
Abnahmeprotokoll und Nachweismatrix als Artefakt `nachweis-berichte` ab – auch wenn etwas fehlschlägt.
Solange dieses Repository privat ist, muss es anderen Repositories die Nutzung erlauben
(Settings → Actions → General → Access).

**Andere CI** (GitLab, Jenkins, …) – volle Git-Historie, Python und Node.js, dann ein Befehl:

```bash
pip install "git+https://github.com/kochcoding/requirementManagement@v1.0.0"
python -m nachweis ci                    # Rückgabewert ≠ 0, wenn ein Schritt fehlschlägt; Dokumente in ausgabe/
```

## Release

1. Ein PR hebt die Version in `src/nachweis/__init__.py` an (die einzige Stelle; die Dokumente nennen sie).
2. Ein Mensch merged ihn und setzt auf den Merge-Commit den Tag `vX.Y.Z`.
3. Projekte stellen ihre Einbindung (`@vX.Y.Z`) bewusst um und aktualisieren `docs/konventionen.md`, wenn
   sich die Regeln geändert haben.

## Ablauf einer Änderung

1. **Vorschlag:** Ein Änderungsvorschlag unter `openspec/changes/<name>/` beschreibt Warum, Was, die neuen
   oder geänderten Anforderungen (mit Kennung) und die Aufgaben. Er kommt als PR und wird freigegeben.
2. **Umsetzung:** Code und Tests tragen die Tags zu den Kennungen. Ändert sich eine Anforderung, steigt
   ihre Revision, und alte Belege gelten als veraltet, bis sie nachgezogen sind.
3. **Archivieren:** Im selben PR geht der Vorschlag in den gültigen Stand (`openspec/specs/`) über und
   bleibt datiert im Archiv. Die CI verlangt ab dann die Belege.

## Stand

- ✅ Prüfung der Nachweiskette (`openspec/specs/nachweiskette/`, 6 Anforderungen)
- ✅ Nachweismatrix aus JUnit-Ergebnissen und manuellen Nachweisen, mit Versionsstempel, als HTML und CSV
  (`openspec/specs/nachweismatrix/`, 6 Anforderungen)
- ✅ Abnahmeunterlagen: Freigabedokument, Änderungsprotokoll, Abnahmeprotokoll; Prüfung „keine Baseline
  ohne Freigabe“ (`openspec/specs/abnahmeunterlagen/`, 6 Anforderungen)
- ✅ Einbindung: `nachweis ci`, GitHub-Baustein, `nachweis init`; manuelle Nachweise zählen auch in der
  Prüfung (`openspec/specs/einbindung/`, 6 Anforderungen)
- Alle 24 eigenen Anforderungen sind belegt; die eigene CI nutzt denselben Baustein wie jedes andere
  Projekt und scheitert, wenn eine Anforderung nicht erfüllt ist. Ablauf von Freigabe bis Abnahme:
  `docs/konventionen.md` Abschnitte 6 und 6a.
- ⏳ Release `v1.0.0` (Tag durch einen Menschen), danach erster Einsatz im KI-Betriebssystem
