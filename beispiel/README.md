# Beispiel: Temperaturlogger

Ein kleines, vollständiges Projekt mit `nachweis`. Es hat fünf Anforderungen: je eine für jede Art von
Beleg und je eine für die beiden Wege, eine Anforderung ohne Umsetzung abzuschließen:

| Anforderung | Verbindlichkeit | Verlangter Beleg | Wo der Beleg liegt |
|---|---|---|---|
| `req~alarm` – Alarm über 28 °C | `MUST` | Umsetzung und automatischer Test (`impl, utest`) | `src/temperaturlogger.py`, `tests/test_temperaturlogger.py` |
| `req~messgenauigkeit` – ±0,5 K | `MUST` | Messung (`meas`) | `nachweise/mp-01-messgenauigkeit.toml` |
| `req~typenschild` – Typenschild | `MUST` | Inspektion (`insp`) | `nachweise/in-01-typenschild.toml` |
| `req~knopfzelle` – ein Jahr mit CR2032 | `SHOULD` | Messung (`meas`) – stattdessen begründet: technisch nicht umsetzbar | `nachweise/an-01-knopfzelle.toml` |
| `req~fahrenheit` – Anzeige in °F | `MAY` | keiner, solange nicht umgesetzt | – |

Die Anforderungen stehen in `openspec/specs/temperaturlogger/spec.md`, die Verbindlichkeit jeweils in der
Zeile `Verbindlichkeit:`. Code und Tests verweisen per Kommentar auf ihre Kennung, etwa
`# [impl->req~alarm~1]`; die Protokolle nennen sie im Feld `kennung`.
Die Einstellungen stehen in `nachweis.toml`, die Regeln in den
[Konventionen](../docs/konventionen.md).

## Durchspielen

Voraussetzungen: Python ≥ 3.11 mit `nachweis` und `pytest`, für Schritt 6 auch `mutmut==3.10.0`, Git und
Node.js. Die Befehle laufen in einer
Kopie dieses Ordners, nicht im Repository des Werkzeugs:

```bash
cp -r beispiel ../temperaturlogger
cd ../temperaturlogger
```

**1. Stand anlegen.** Das Projekt wird ein eigenes Git-Repository:

```bash
git init
git add -A
git commit -m "Anforderungen, Umsetzung und Nachweise"
```

**2. Tests und Nachweis.** Die Tests schreiben ihr Ergebnis als JUnit-XML, `nachweis ci` prüft die Kette und
erzeugt die Dokumente:

```bash
python -m pytest --junitxml=ausgabe/junit.xml
python -m nachweis ci
```

Ergebnis: drei Anforderungen erfüllt, eine begründet nicht umgesetzt, eine optional – keine offen. Das
Abnahmeprotokoll in `ausgabe/` ist noch ein Entwurf, denn es gibt keine Baseline: Der Auftraggeber hat den
Anforderungsstand nicht freigegeben.

**3. Freigabe.** Das Freigabedokument führt alle Anforderungen lesbar auf – Verbindlichkeit, Aussage,
Nachweisarten und Szenarien:

```bash
python -m nachweis freigabe --baseline baseline/1.0
```

Der Auftraggeber unterschreibt `ausgabe/freigabe-baseline-1.0.html`. Im Beispiel steht die erzeugte Datei
für das unterschriebene Dokument:

```bash
mkdir freigaben
cp ausgabe/freigabe-baseline-1.0.html freigaben/baseline-1.0-unterschrieben.html
```

Daneben kommt der Freigabedatensatz `freigaben/baseline-1.0.toml`. Er nennt den freigegebenen Commit aus
Schritt 1 (`git rev-parse --short=12 HEAD`):

```toml
baseline        = "baseline/1.0"
commit          = "<Commit aus Schritt 1>"
datum           = 2026-12-05
freigegeben_von = "M. Muster, Muster GmbH"
dokument        = "baseline-1.0-unterschrieben.html"
```

Freigabe einchecken, dann setzt ein Mensch den Tag auf den freigegebenen Commit, also den vor dem
Freigabe-Commit:

```bash
git add -A
git commit -m "Freigabe baseline/1.0"
git tag -a baseline/1.0 -m "Freigabe baseline/1.0" HEAD~1
```

**4. Abnahme.** Derselbe Befehl wie in Schritt 2:

```bash
python -m nachweis ci
```

Ergebnis: drei erfüllt, kein Entwurfsvermerk. `ausgabe/abnahmeprotokoll.html` und
`ausgabe/nachweismatrix.html` sind abnahmefähig. Das Protokoll führt `req~knopfzelle` unter „Begründete
Abweichungen“ mit der Begründung aus der Analyse und nennt „1 optionale Anforderung nicht umgesetzt“.

**5. Export.** Alle Anforderungen mit ihren Nachweisen als ein Dokument – Deckblatt, Übersicht, Tabelle und
Anhang je Anforderung:

```bash
python -m nachweis export
```

Ergebnis: `ausgabe/export.html` und im selben Lauf die Nachweismatrix. Mit `--ohne-intern` fehlen
Anforderungen mit der Zeile `Sichtbarkeit: intern` – das Beispiel hat keine.

**6. Mutation.** Ein Mutationslauf zeigt, ob die Tests eine Änderung am Code bemerken. Er läuft nicht bei
jedem Push, sondern etwa nächtlich; `nachweis` startet das Werkzeug nicht, sondern liest sein Ergebnis und
hält es in einem Vermerk fest, der eingecheckt wird:

```bash
mutmut run
python -m nachweis mutation
git add nachweise/mutation.json
git commit -m "Mutationsvermerk"
```

mutmut (Version 3.10) mutiert nur `src/` – eingestellt in `pyproject.toml` – und arbeitet in `mutants/`; der
Ordner steht in der `.gitignore`. Danach wie in Schritt 2 Tests und `python -m nachweis ci`.

Ergebnis: Die Spalte Mutation der Nachweismatrix nennt bei `req~alarm` „1 von 1 erkannt (gesamte Testsuite,
Lauf vom …)“. mutmut sagt nicht, welcher Test einen Mutanten erkannt hat – daher „gesamte Testsuite“. Ein
überlebender Mutant stünde dort als Hinweis; das Ergebnis der Anforderung ändert er nicht.

## Ausprobieren

Jeder Versuch beginnt mit dem Stand aus Schritt 4 und endet mit `python -m pytest
--junitxml=ausgabe/junit.xml` und `python -m nachweis ci`.

| Versuch | Was passiert |
|---|---|
| In `src/temperaturlogger.py` die Grenze auf `30.0` setzen | Ein Test schlägt fehl, `req~alarm` ist „nicht erfüllt“ |
| Das Messprotokoll löschen | `req~messgenauigkeit` ist „nicht geprüft“, die Prüfung meldet eine Lücke |
| Die Analyse `an-01-knopfzelle.toml` löschen | `req~knopfzelle` ist offen („nicht geprüft“), die Prüfung meldet eine Lücke |
| Bei `req~knopfzelle` die Verbindlichkeit auf `MUST` setzen (nur zum Ausprobieren, ohne neue Revision) | „nicht erfüllt“: Eine Muss-Anforderung lässt sich nicht wegbegründen |
| Eine Funktion mit `# [impl->req~fahrenheit~1]` ergänzen, ohne Test | `req~fahrenheit` ist „nicht geprüft“: Umgesetzt braucht auch eine `MAY`-Anforderung einen bestandenen Test |
| In der Spezifikation die Grenze auf 30 °C ändern und die Kennung auf `req~alarm~2` erhöhen | Die Verweise auf `~1` sind veraltet, bis Code und Tests nachgezogen sind; `python -m nachweis aenderungen --von baseline/1.0` zeigt die Änderung 1 → 2 |
| Eine neue Datei anlegen, ohne sie einzuchecken | Alle Dokumente sind Entwurf und nennen die Datei |
| Nach Schritt 6 in `alarm` den Docstring ändern | Die Spalte Mutation meldet „veraltet: Code oder Tests geändert seit dem Lauf“ bis zum nächsten Mutationslauf; das Ergebnis bleibt „erfüllt“ |
