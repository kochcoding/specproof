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
DO_NOT_TRACK=1 npx @fission-ai/openspec@2.3.0 validate --all --strict
```

`python -m nachweis pruefen` endet mit 0, wenn jede Anforderung eine eindeutige Kennung hat, OpenFastTrace
alle Anforderungen gelesen hat und keine Lücke meldet; sonst mit 1 und einer Liste der Befunde.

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
- Alle 18 eigenen Anforderungen sind belegt; die CI erzeugt Matrix und Abnahmeprotokoll bei jedem Lauf und
  scheitert, wenn eine Anforderung nicht erfüllt ist. Ablauf von Freigabe bis Abnahme: `docs/konventionen.md`
  Abschnitte 6 und 6a.
- 📝 Vorschlag zur Freigabe: Einbindung in andere Projekte – `nachweis ci`, GitHub-Baustein, `nachweis init`;
  schließt die Lücke, dass manuelle Nachweise in der Prüfung nicht zählten (`openspec/changes/einbindung/`)
- ⏳ Danach: Release `v1.0.0`, erster Einsatz im KI-Betriebssystem
