# Design

## Geprüfte Grundlagen

- **Probe am 15.12.2026:** Kopie des Beispielprojekts, `req~alarm~1` → `req~SAF-0001~1` und
  `req~messgenauigkeit~1` → `req~MES-0001~1`, samt Verweisen und Datensätzen. `pytest` und
  `python -m nachweis ci` endeten mit 0: OpenSpec 2.3.0 in Ordnung, OpenFastTrace 4.12.1 ohne Lücke außer den
  erwarteten Zeilen zu `fahrenheit` (MAY) und `knopfzelle` (SHOULD, begründet). Matrix und Bericht nennen beide
  Anforderungen erfüllt. Großbuchstaben und Bindestrich im Kurznamen sind also für beide Werkzeuge kein Problem.
- **Lesen der Kennungen:** Das Muster `KENNUNG` in `src/nachweis/kennungen.py` erlaubt im Kurznamen schon
  `[A-Za-z0-9][A-Za-z0-9_.-]*`. Am Einlesen ändert sich nichts; neu ist nur die Prüfung gegen die Legende.
- **Kennungen im Text einer Anforderung:** `lies_anforderungen` zählt jede Kennung in Backticks im Block als
  Kennung der Anforderung. Szenarien nennen deshalb nur den Kurznamen (`SEC-0001`) oder die Kennung ohne
  Revision (`req~start`), nie `req~SEC-0001~1` in Backticks – sonst hätte die Anforderung zwei Kennungen.
- **Sichten älterer Berichte:** `pruefzeugnis.lies` verlangt heute `format == 1`. Mit Formatversion 2 würde
  `nachweis` 1.5.0 jeden Bericht von 1.4.0 ablehnen – auch den des Bestandteils im Beispielprojekt, den ein
  anderes Repository mit 1.4.0 erzeugt hat. Deshalb kennt `sichte` beide Versionen.
- **`init` überschreibt nichts:** Eine vorhandene `nachweis.toml` bleibt, wie sie ist. Die Standardlegende
  erreicht nur neue Projekte; bestehende ändern nichts, bis sie den Abschnitt selbst anlegen.

## Format

Kurzname = `<KÜRZEL>-<NNNN>`, Muster `^([A-Z]{3})-([0-9]{4})$`, Nummer `0001` bis `9999`.

- **Drei Großbuchstaben:** lesbar als Abkürzung, kurz genug zum Sprechen.
- **Vier Ziffern mit führenden Nullen:** reichen für jedes Projekt, und die feste Breite sortiert richtig –
  `SEC-0010` nach `SEC-0009`. Bericht und Matrix sortieren nach Kennung.
- **Fortlaufend je Kürzel:** `SEC-0001`, `SEC-0002`, … und daneben `SAF-0001`. Lücken bleiben; eine Lücke
  kann eine gestrichene Anforderung sein.
- **Revision bleibt** Teil der Kennung, OpenFastTrace braucht sie: `req~SEC-0001~1`. Im Text „SEC-0001
  Rev. 1“, im Gespräch „SEC-0001“. Typ bleibt `req`.

## Legende

```toml
# Bereichskürzel: Jede Anforderung heißt <KÜRZEL>-<NNNN>, etwa req~SEC-0001~1 (Konventionen, Abschnitt 2).
# Die nächste freie Kennung nennt: python -m nachweis kennung SEC
# Ohne diesen Abschnitt gelten frei gewählte Kurznamen wie req~alarm~1.
[kuerzel]
FNC = "Funktion"
PFM = "Leistung"
INF = "Schnittstellen"
SAF = "Safety"
SEC = "Security"
REL = "Zuverlässigkeit"
USE = "Bedienbarkeit"
MNT = "Wartbarkeit"
REG = "Normen und Recht"
```

- `lies_konfiguration` liefert `kuerzel: dict[str, str] | None` – `None` ohne Abschnitt, sonst die Einträge
  in der Reihenfolge der Datei. Die Reihenfolge nutzen Meldungen und später die Übersicht der PDF (#40).
- Die Prüfung der Legende läuft in `python -m nachweis pruefen` neben `kennung-pflicht` und
  `kennung-eindeutig`, Befunde zuerst zur Legende, dann zu den Kennungen. Wortlaut:

| Fall | Befund |
|---|---|
| Kürzel anders geformt | `nachweis.toml:<zeile>: Kürzel „SECU“ in [kuerzel] hat nicht die Form aus drei Großbuchstaben (A–Z)` |
| Bereich fehlt | `nachweis.toml:<zeile>: Kürzel „SEC“ in [kuerzel] nennt keinen Bereich` |
| Abschnitt leer | `nachweis.toml:<zeile>: Abschnitt [kuerzel] hat keinen Eintrag` |
| Format | `<datei>:<zeile>: Kennung req~alarm~1 hat nicht das Format <KÜRZEL>-<NNNN> der Legende, etwa req~FNC-0001~1` |
| Kürzel fehlt | `<datei>:<zeile>: Kennung req~XYZ-0001~1: Kürzel XYZ steht nicht in der Legende (FNC, PFM, …)` |

  `tomllib` nennt keine Zeilen. Die Zeile eines Eintrags sucht die Prüfung im Text der Datei; findet sie ihn
  nicht, nennt sie die Zeile von `[kuerzel]`.

### Standardlegende

Grundlage sind die Qualitätsmerkmale der ISO/IEC 25010:2023, ergänzt um Schnittstellen und Recht, die in
Lastenheften eigene Kapitel haben:

| Kürzel | Bereich | Gehört dazu | ISO/IEC 25010:2023 |
|---|---|---|---|
| FNC | Funktion | was das System tut, Berechnungen, Genauigkeit | funktionale Eignung |
| PFM | Leistung | Zeitverhalten, Verbrauch, Kapazität | Leistungseffizienz |
| INF | Schnittstellen | Protokolle, Datenformate, eingebundene Bestandteile | Kompatibilität |
| SAF | Safety | Schutz von Mensch und Umwelt vor Schaden durch das System | Sicherheit (Safety) |
| SEC | Security | Schutz von System und Daten vor Angriffen | Informationssicherheit |
| REL | Zuverlässigkeit | Verfügbarkeit, Fehlertoleranz, Wiederanlauf | Zuverlässigkeit |
| USE | Bedienbarkeit | Bedienung, Anzeige, Barrierefreiheit | Interaktionsfähigkeit |
| MNT | Wartbarkeit | Änderbarkeit, Testbarkeit, Diagnose, Aktualisierung | Wartbarkeit |
| REG | Normen und Recht | Gesetze, Normen, Kennzeichnung, Zulassung | – |

Übertragbarkeit (in der Norm „Flexibilität“) fehlt bewusst; ein Projekt, das sie braucht, ergänzt ein Kürzel.
**Abgrenzung:** Jede Anforderung hat genau ein Kürzel. Passt sie in zwei Bereiche, gilt der, dessen Verletzung
schwerer wiegt: Safety vor Security vor allem anderen.

Die Standardlegende steht in drei Dateien, die gleich bleiben müssen: `nachweis.toml.vorlage`,
`nachweis-ohne-code.toml.vorlage` und die Tabelle in den Konventionen. Ein Test vergleicht sie.

## Befehl `kennung`

    python -m nachweis kennung SEC
    req~SEC-0004~1

- Ausgabe ist genau eine Zeile, damit Skripte und KI-Assistenten sie übernehmen können. Rückgabewert 0.
- **Gezählt** wird jede Kennung nach dem Muster `KENNUNG` mit Typ `req` und dem Kürzel, in jeder `.md`-Datei
  unter den Spezifikationen und unter dem Ordner `changes` daneben – bei `openspec/specs` also
  `openspec/changes` mit allen offenen und archivierten Vorschlägen, deren Spezifikationen, `design.md` und
  `tasks.md`. Auch Kennungen außerhalb eines Requirement-Blocks zählen, etwa unter `REMOVED`. Nächste
  Nummer = höchste + 1, ohne Treffer `0001`.
- Das Argument wird in Großbuchstaben gewandelt: `kennung sec` heißt `SEC`.
- Rückgabewert 2 mit Meldung: keine Legende (nennt den Abschnitt `[kuerzel]` und die Konventionen), Kürzel
  nicht in der Legende (nennt die Kürzel der Legende), `9999` schon vergeben.
- **Zwei Branches** können dieselbe Nummer ziehen. Das fängt `req~kennung-eindeutig~1`: Der CI-Lauf des
  zweiten PR prüft den Stand nach dem Merge und meldet die doppelte Kennung.

## Bereich in Matrix, Bericht und PDF

- **Matrix:** `Zeile.bereich: str = ""` aus der Legende, über das Kürzel der Kennung. CSV: Spalte `Bereich`
  als letzte, ohne Legende leer – Programme, die nach Position lesen, finden alles Bisherige am alten Platz.
  HTML: die Spalte nur mit Legende, denn eine leere Spalte kostet in der ohnehin breiten Tabelle Platz.
- **Bericht, Formatversion 2:** neues Pflichtfeld `anforderungen[].bereich` – der Bereich aus der Legende,
  ohne Legende leer. Sonst bleibt jedes Feld, wie es ist. `FORMAT = 2`; die Tabelle in den Konventionen nennt
  das Feld, bei `format` „heute 2“ und dazu: „Formatversion 1 (bis 1.4.0) hat dieselben Felder ohne
  `anforderungen[].bereich`.“ Die Prüfsumme rechnet wie bisher.
- **Sichten:** `lies` kennt die Versionen 1 und 2 und prüft die Pflichtfelder der Version, die der Bericht
  nennt. Die Ausgabe bleibt gleich; die Zeile mit der Formatversion zeigt, welche es ist.
- **#42:** Der Tag im Bericht kommt ebenfalls in die Formatversion 2. Bis zum Release 1.5.0 ist sie nicht
  veröffentlicht und darf noch wachsen; ab dem Release ist sie fest.
- **PDF:** Im Teil je Anforderung steht der Bereich in der Kopfzeile der Anforderung hinter Kennung und
  Revision, etwa „req~SEC-0001 · Rev. 1 · Security“; ohne Bereich entfällt die Angabe. Die Gestaltung im
  Ganzen ist #40.

## `init`, Vorlagen und Regeln

- `nachweis.toml.vorlage` und `nachweis-ohne-code.toml.vorlage` bekommen den Abschnitt `[kuerzel]` wie oben.
- `beispiel-spec.md.vorlage` (`init --ohne-code`): `req~beispiel-messgenauigkeit~1` → `req~FNC-0001~1`.
  Genauigkeit gehört zur funktionalen Korrektheit, nicht zur Leistung.
- `openspec-config.yaml.vorlage` und `openspec/config.yaml` dieses Repositorys: Die Regel „Kurznamen sind
  klein, ohne Umlaute, mit Bindestrichen, und im ganzen Repository eindeutig.“ wird zu

  > Mit Legende in `nachweis.toml` (Abschnitt `[kuerzel]`) haben Kurznamen die Form `<KÜRZEL>-<NNNN>`, etwa
  > `req~SEC-0001~1`; die nächste freie Kennung nennt `python -m nachweis kennung <KÜRZEL>`. Ohne Legende sind
  > Kurznamen klein, ohne Umlaute, mit Bindestrichen. Kurznamen sind im ganzen Repository eindeutig, und eine
  > Kennung ändert sich nie, auch nicht, wenn die Anforderung den Bereich wechselt.

  Bestehende Projekte bekommen dazu von `init` den üblichen Hinweis „Regeln zum Übernehmen“. Zur fehlenden
  Legende in einer vorhandenen `nachweis.toml` gibt `init` keinen Hinweis – sie ist freiwillig.
- **Skill:** Ablauf „Anforderung anlegen“ holt die Kennung mit `python -m nachweis kennung`, wenn eine Legende
  besteht, und nennt die Abgrenzungsregel. Der Befehl kommt unter „Befehle“ (`req~ki-skill-vollstaendig~1`).

## Konventionen, Abschnitt 2 (Entwurf)

Der Punkt „Kennung“ wird ersetzt durch:

> - **Kennung** = `typ~kurzname~revision`, Typ `req`, in Backticks – sonst stellt Markdown die Tilden als
>   Durchstreichung dar.
> - **Kurzname mit Legende** (Voreinstellung, `init` legt die Legende an): `<KÜRZEL>-<NNNN>` – ein Kürzel aus
>   dem Abschnitt `[kuerzel]` in `nachweis.toml`, ein Bindestrich, eine vierstellige Nummer, fortlaufend je
>   Kürzel: `req~SEC-0001~1`, im Text „SEC-0001 Rev. 1“. Die nächste freie Kennung nennt
>   `python -m nachweis kennung SEC`. Die Legende ordnet jedem Kürzel einen Bereich zu; welche Bereiche ein
>   Projekt hat, legt es selbst fest. Standardlegende: *(Tabelle aus diesem Design)*. Passt eine Anforderung in
>   zwei Bereiche, gilt der, dessen Verletzung schwerer wiegt: Safety vor Security vor allem anderen.
> - **Kurzname ohne Legende:** klein, ohne Umlaute, mit Bindestrichen, etwa `req~alarm~1`. Ein Projekt mit
>   Legende hat nur Kurznamen mit Kürzel.
> - **Eine Kennung ändert sich nie** – nicht beim Umbenennen der Überschrift, nicht beim Wechsel des Bereichs.
>   Sonst reißen die Verweise in Code, Tests und Nachweisen. Eine Kennung wird nie wiederverwendet, auch nicht
>   nach dem Streichen.

Die Beispiele in den Konventionen (Abschnitte 2, 4, 5 und 12) nutzen die Kennungen des Beispielprojekts nach
der Umstellung unten. Abschnitt 3 „Revision“ bleibt.

## Dieses Repository und sein Beispiel

**Legende dieses Repositorys** – Bereiche nach Themen, denn nach Qualitätsmerkmalen stünde bei fast jeder
Anforderung FNC:

```toml
[kuerzel]
ABN = "Abnahmeunterlagen"
EIN = "Einbindung"
KET = "Nachweiskette"
MAT = "Nachweismatrix"
MUT = "Mutationstests"
PRZ = "Prüfzeugnis"
```

Kürzel und Ordner der Spezifikation entsprechen sich hier eins zu eins; das ist eine Wahl dieses Repositorys,
keine Regel des Werkzeugs. Nummern in der Reihenfolge der Anforderungen in ihrer `spec.md`: ABN 11, EIN 16,
MUT 14, KET 12 (9 und die drei aus diesem Vorschlag), MAT 14, PRZ 6 – 73 Kennungen.

**Beispielprojekt** – Standardlegende:

| alt | neu | Grund |
|---|---|---|
| `req~alarm~1` | `req~SAF-0001~1` | schützt vor Schaden durch Übertemperatur |
| `req~messgenauigkeit~1` | `req~FNC-0001~1` | Genauigkeit gehört zur Funktion |
| `req~typenschild~1` | `req~REG-0001~1` | Kennzeichnungspflicht |
| `req~knopfzelle~1` | `req~PFM-0001~1` | Verbrauch |
| `req~fahrenheit~1` | `req~USE-0001~1` | Anzeige für den Nutzer |
| `req~sensormodul~1` | `req~INF-0001~1` | eingebundener Bestandteil |

Jede Anforderung hat ein anderes Kürzel; so zeigt das Beispiel die Legende in der Breite.

**Umstellung, einmalig per Skript** `umstellung.py` im Ordner dieses Vorschlags (nach dem Archivieren
`openspec/changes/archive/<datum>-kennung-kuerzel/`):

1. Liest die Kennungen aus `openspec/specs/` und `beispiel/openspec/specs/` in Reihenfolge und bildet die
   Zuordnung alt → neu; die Revision bleibt.
2. Ersetzt `req~<alt>` überall dort, wo danach kein Zeichen eines Kurznamens folgt (`req~export` trifft nicht
   `req~export-filter`): in Spezifikationen, Code, Tests, Baustein, Nachweisdatensätzen, README, Konventionen
   und Vorlagen. **Nicht** angefasst werden archivierte Vorschläge, `CHANGELOG.md`, der Mutationsvermerk (er
   wird am Ende neu erzeugt) und Bericht und PDF des Bestandteils im Beispiel – sie stammen aus einem anderen
   Repository, tragen dessen Kennungen und stehen mit Prüfsumme in der Stückliste.
3. Schreibt die Zuordnung als `umstellung.csv` (alt; neu; Titel) in den Vorschlag.
4. Endet mit einem Fehler, wenn danach noch eine alte Kennung in einer der umgestellten Dateien steht.

Danach müssen `pytest`, `pruefen` und `validiere` ohne weitere Handarbeit grün sein; wo ein Test ein eigenes
Beispiel mit sprechenden Kennungen nachbaut, bleibt es dabei, solange es keine Legende anlegt.

**Nachweisdatensätze:** In `demo-01-ki-anweisungen.toml`, `demo-02-ki-pruefzeugnis.toml` und
`in-01-pruefzeugnis-pdf.toml` ändert das Skript nur das Feld `kennung`; Urteil, Datum, Prüfer und
Beschreibung bleiben. Die Datensätze hat Lukas angelegt – mit der Freigabe dieses Vorschlags stimmt er der
Änderung zu. Die Revisionen ändern sich nicht, die Nachweise bleiben gültig.

## Reihenfolge in der Umsetzung

Erst die Funktionen mit den heutigen Kennungen, dann die Umstellung als eigener Commit. So prüft jeder
Schritt gegen einen bekannten Stand, und der Commit der Umstellung enthält nichts als die Umstellung.
Versionsnummer, Changelog und Mutationsvermerk kommen mit dem PR, der 1.5.0 abschließt.

## Nachweise durch einen Menschen

Keine neuen: Alle neuen und geänderten Anforderungen verlangen `impl`, `utest` oder `itest`. Die Inspektion
der PDF (`req~pruefzeugnis-lesbar~1`) wird mit #40 neu fällig, nicht mit diesem Vorschlag.
