# Beispiel: Temperaturlogger

Ein kleines, vollständiges Projekt mit `nachweis`. Es hat drei Anforderungen, je eine für jede Art von
Beleg:

| Anforderung | Verlangter Beleg | Wo der Beleg liegt |
|---|---|---|
| `req~alarm` – Alarm über 28 °C | Umsetzung und automatischer Test (`impl, utest`) | `src/temperaturlogger.py`, `tests/test_temperaturlogger.py` |
| `req~messgenauigkeit` – ±0,5 K | Messung (`meas`) | `nachweise/mp-01-messgenauigkeit.toml` |
| `req~typenschild` – Typenschild | Inspektion (`insp`) | `nachweise/in-01-typenschild.toml` |

Die Anforderungen stehen in `openspec/specs/temperaturlogger/spec.md`. Code und Tests verweisen per
Kommentar auf ihre Kennung, etwa `# [impl->req~alarm~1]`; die Protokolle nennen sie im Feld `kennung`.
Die Einstellungen stehen in `nachweis.toml`, die Regeln in den
[Konventionen](../docs/konventionen.md).

## Durchspielen

Voraussetzungen: Python ≥ 3.11 mit `nachweis` und `pytest`, Git und Node.js. Die Befehle laufen in einer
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

Ergebnis: drei von drei Anforderungen erfüllt. Das Abnahmeprotokoll in `ausgabe/` ist noch ein Entwurf,
denn es gibt keine Baseline: Der Auftraggeber hat den Anforderungsstand nicht freigegeben.

**3. Freigabe.** Das Freigabedokument führt alle Anforderungen im Wortlaut auf:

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
`ausgabe/nachweismatrix.html` sind abnahmefähig.

## Ausprobieren

Jeder Versuch beginnt mit dem Stand aus Schritt 4 und endet mit `python -m pytest
--junitxml=ausgabe/junit.xml` und `python -m nachweis ci`.

| Versuch | Was passiert |
|---|---|
| In `src/temperaturlogger.py` die Grenze auf `30.0` setzen | Ein Test schlägt fehl, `req~alarm` ist „nicht erfüllt“ |
| Das Messprotokoll löschen | `req~messgenauigkeit` ist „nicht geprüft“, die Prüfung meldet eine Lücke |
| In der Spezifikation die Grenze auf 30 °C ändern und die Kennung auf `req~alarm~2` erhöhen | Die Verweise auf `~1` sind veraltet, bis Code und Tests nachgezogen sind; `python -m nachweis aenderungen --von baseline/1.0` zeigt die Änderung 1 → 2 |
| Eine neue Datei anlegen, ohne sie einzuchecken | Alle Dokumente sind Entwurf und nennen die Datei |
