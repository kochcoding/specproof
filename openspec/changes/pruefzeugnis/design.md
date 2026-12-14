# Design

## Geprüfte Grundlagen

Am 14.12.2026 gemessen, auf Windows 11 mit `nachweis` 1.3.0 (Commit `79675b0`).

| Beobachtung | Folge |
|---|---|
| Ein Verweis `[impl->req~…~1]` auf eine Kennung, die es unter `openspec/specs/` noch nicht gibt, lässt `python -m nachweis pruefen` scheitern (OpenFastTrace: `orphaned`). | Die Umsetzung archiviert den Vorschlag **zuerst** und setzt danach die Verweise (tasks.md, Gruppe 0). |
| `stand.ermittle` nimmt als Baseline den jüngsten erreichbaren Tag `baseline/*` (`git describe`), nicht nur einen Tag auf dem Commit selbst. | Ein Release nach der Baseline ist abnahmefähig, solange die Baseline gültig freigegeben ist. Die Freigabe gilt dem Anforderungsstand, die Abnahme dem Commit. |
| `generator.vorbehalte` liefert die Gründe für „Entwurf – nicht abnahmefähig“: nicht committete Änderungen, keine Baseline, Baseline ohne gültigen Freigabedatensatz. `abnahme --streng` scheitert nur an offenen Anforderungen, nicht an Vorbehalten. | Bericht, PDF und Release-Entscheidung nehmen genau diese Liste; die Entscheidung prüft Vorbehalte und offene Anforderungen getrennt. |
| ReportLab 5.1.3, Schrift Vera, `invariant=1`: zwei Läufe byte-gleich. → und ✓ fehlen in Vera. pypdf 7.4.0 liest den Text samt Umlauten zurück. | ADR 0003. |

## Verhältnis zu Abnahmeprotokoll und Export

Das Prüfzeugnis ist ein **eigenes Dokument**, keine PDF-Fassung eines vorhandenen:

| Dokument | für wen | Inhalt |
|---|---|---|
| Abnahmeprotokoll | Auftraggeber und Auftragnehmer | Formular zur Abnahme: offene Punkte, Abweichungen, Mängeltabelle, Erklärung, Unterschriften |
| Export | Leser der Anforderungen | jede Anforderung mit Aussage, Szenarien, Belegen, Verlauf |
| **Prüfzeugnis** | das Systemrepository, Mensch und KI | was ein Release belegt hat: Stand, Ergebnis, je Anforderung die Belege; ohne Szenarien, ohne Unterschriftenfelder |

Es entsteht aus **demselben** `matrix.Matrix` und **derselben** Liste der Vorbehalte wie das
Abnahmeprotokoll, in `generator.abnahme`. Es enthält **alle** Anforderungen; interne sind als intern
gekennzeichnet. Das Prüfzeugnis bezeugt das Release vollständig. Der Auszug für Kunden bleibt
`export --ohne-intern`.

## Befehle

| Aufruf | neu oder geändert | was er tut |
|---|---|---|
| `python -m nachweis abnahme` | geändert | schreibt zusätzlich `pruefzeugnis.json` und `pruefzeugnis.pdf` in den Ausgabeordner |
| `python -m nachweis ci` | geändert | dritter Schritt heißt „Abnahmeprotokoll, Nachweismatrix und Prüfzeugnis“; neue Option `--release-anhang DATEI` |
| `python -m nachweis sichte DATEI` | neu | prüft einen Bericht und gibt seine Angaben aus |

Ein eigener Befehl zum Erzeugen entfällt: Das Prüfzeugnis entsteht immer mit der Abnahme, so kann es nie einen
anderen Stand tragen als das Abnahmeprotokoll.

## Bericht `pruefzeugnis.json`

UTF-8, Schlüssel sortiert, zwei Leerzeichen Einzug, Zeilenende am Schluss. Beispiel, gekürzt:

```json
{
  "anforderungen": [
    {
      "belege": [
        {"art": "utest", "begruendung": "", "datum": "", "ergebnis": "bestanden",
         "name": "test_alarm_ueber_grenze", "pruefer": "", "version": ""}
      ],
      "ergebnis": "erfüllt",
      "intern": false,
      "kennung": "req~alarm",
      "revision": 1,
      "stufe": "MUST",
      "titel": "Alarm bei Übertemperatur"
    }
  ],
  "erzeugt_mit": "nachweis 1.4.0",
  "format": 1,
  "hinweise": [],
  "projekt": {"auftraggeber": "Muster GmbH", "auftragnehmer": "", "name": "Temperaturlogger"},
  "pruefsumme": "sha256:3b1f…",
  "stand": {"baseline": "baseline/1.0", "commit": "a3f9c2e01234", "entwurf": false,
            "vorbehalte": [], "zeitpunkt": "2026-12-14T10:00:00+01:00"},
  "zusammenfassung": {"anzahl": 5, "begruendet": 1, "erfuellt": 3, "nicht_erfuellt": 0,
                      "nicht_geprueft": 0, "optional": 1}
}
```

| Feld | Inhalt |
|---|---|
| `format` | Formatversion, Zahl. Jede Änderung an Feldern oder ihrer Bedeutung erhöht sie. |
| `erzeugt_mit` | „nachweis“ und die Werkzeugversion |
| `projekt.name`, `projekt.auftraggeber`, `projekt.auftragnehmer` | aus `nachweis.toml`; leer, wenn nicht angegeben |
| `stand.baseline` | Name der Baseline oder „keine Baseline“ |
| `stand.commit` | Commit, 12 Zeichen |
| `stand.zeitpunkt` | Zeitpunkt des Laufs, ISO 8601 mit Zeitzone |
| `stand.entwurf` | `true`, wenn es einen Vorbehalt gibt – derselbe Fall wie der Vermerk „Entwurf – nicht abnahmefähig“ |
| `stand.vorbehalte` | die Gründe als Sätze, wie im Abnahmeprotokoll; leer bei abnahmefähigem Stand |
| `zusammenfassung.anzahl` | Zahl der Anforderungen |
| `zusammenfassung.erfuellt`, `.nicht_erfuellt`, `.nicht_geprueft`, `.begruendet`, `.optional` | Zahl je Ergebnis |
| `anforderungen` | Liste, sortiert nach Kennung |
| `anforderungen[].kennung` | Kennung ohne Revision, etwa `req~alarm` |
| `anforderungen[].revision` | Revision, Zahl |
| `anforderungen[].titel` | Überschrift der Anforderung |
| `anforderungen[].stufe` | `MUST`, `MUST NOT`, `SHOULD`, `SHOULD NOT` oder `MAY` |
| `anforderungen[].intern` | `true` bei `Sichtbarkeit: intern` |
| `anforderungen[].ergebnis` | `erfüllt`, `nicht erfüllt`, `nicht geprüft`, `begründet nicht umgesetzt` oder `optional` |
| `anforderungen[].belege` | Liste der Belege, wie in der Matrix; ohne Verlauf |
| `….belege[].art` | `utest`, `itest`, `negtest`, `insp`, `meas`, `demo` oder `anal` |
| `….belege[].name` | Testname oder Datei des Nachweisdatensatzes |
| `….belege[].ergebnis` | `bestanden`, `nicht bestanden`, `kein Ergebnis`, `übersprungen`, `veraltet`, `mehrdeutig` oder `nicht umsetzbar` |
| `….belege[].version`, `.datum`, `.pruefer`, `.begruendung` | aus dem Nachweisdatensatz; leer bei Tests |
| `hinweise` | Hinweise der Matrix als Sätze |
| `pruefsumme` | `sha256:` und 64 Hexadezimalzeichen |

Diese Tabelle kommt fast wörtlich in die Konventionen, Abschnitt 8. Der Test für `pruefzeugnis-format` liest dort
die Feldnamen aus der ersten Spalte (alles in Backticks) und vergleicht sie mit den Schlüsseln eines erzeugten
Berichts, verschachtelte als Pfad mit Punkt. Die Kurzformen `….belege[].x` und `.x` löst er auf.

### Prüfsumme

    sha256( json.dumps(bericht_ohne_pruefsumme, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8") )

Gerechnet wird über den Inhalt, nicht über die Datei. Ein anders eingerückter oder anders sortierter Bericht
behält seine Prüfsumme; jeder geänderte Wert ändert sie. Die Konventionen zeigen das Verfahren als drei Zeilen
Python, damit jeder sie ohne `nachweis` nachrechnen kann.

Die Prüfsumme ist **keine Signatur**. Gegen eine absichtliche Fälschung schützen das Release auf GitHub, das nur
die Pflegenden des Bestandteils ändern können, und der Wert, den das Systemrepository in seine Stückliste
übernimmt. Die PDF nennt dieselbe Prüfsumme auf dem Deckblatt; so gehören PDF und Bericht erkennbar zusammen.

## Sichten

`python -m nachweis sichte pruefzeugnis.json` gibt aus, in dieser Reihenfolge:

```
Prüfzeugnis Temperaturlogger · erzeugt mit nachweis 1.4.0 · Format 1
Prüfsumme: passt (sha256:3b1f…)
Stand: Baseline baseline/1.0 · Commit a3f9c2e01234 · 2026-12-14T10:00:00+01:00
Abnahmefähig: ja
Ergebnis: 3 erfüllt, 0 nicht erfüllt, 0 nicht geprüft, 1 begründet nicht umgesetzt, 1 optional (von 5)
Offen: keine
Begründete Abweichungen:
  req~knopfzelle~1  Laufzeit … (analyse, M. Muster, 2026-12-03)
Hinweise: keine
```

- Passt die Prüfsumme nicht: `Prüfsumme: passt NICHT – im Bericht sha256:…, berechnet sha256:…`. Der Rest
  folgt trotzdem, damit der Assistent beschreiben kann, was vorliegt.
- Bei Vorbehalten: `Abnahmefähig: nein`, darunter je Vorbehalt eine Zeile.
- Rückgabewert: 0 Prüfsumme passt; 1 passt nicht; 2 Datei fehlt, ist kein JSON, ein Pflichtfeld fehlt oder
  `format` ist größer als die bekannte Version (die Meldung nennt beide).

## PDF `pruefzeugnis.pdf`

A4 hoch, Schrift Vera eingebettet, `invariant=1` (ADR 0003). Aufbau:

1. **Deckblatt:** „Prüfzeugnis“, Projekt, Auftraggeber, Auftragnehmer, Baseline, Commit, Zeitpunkt, erzeugt mit
   `nachweis` und Version, Prüfsumme des Berichts aus demselben Lauf. Bei Vorbehalten der Kasten
   „Entwurf – nicht abnahmefähig“ mit den Gründen, Wortlaut wie im Abnahmeprotokoll.
2. **Zusammenfassung:** Zahl je Ergebnis.
3. **Offene Punkte:** Kennung, Revision, Titel, Ergebnis – oder „Keine“.
4. **Begründete Abweichungen:** Kennung, Begründung, Methode, Prüfer, Datum – oder „Keine“.
5. **Anforderungen:** je Anforderung Kennung mit Revision, Titel, Stufe, „intern“ falls zutreffend, Ergebnis
   und eine Tabelle der Belege (Art, Name, Ergebnis, Version, Datum, Prüfer).
6. **Hinweise** der Matrix, falls es welche gibt.

Fußzeile jeder Seite: Projekt · Commit · Seite n von m; bei Vorbehalten davor „Entwurf“. So kann keine einzelne
Seite als abnahmefähig durchgehen.

Zeichen ohne Glyphe in Vera ersetzt eine feste Tabelle vor dem Satz; zu Beginn nur `→` durch `->`.

## Release-Anhang

Die Entscheidung liegt in `src/nachweis/anhang.py`, als Funktion ohne Ein- und Ausgabe:

    entscheide(fehlgeschlagen: list[str], vorbehalte: list[str], offene: list[Zeile]) -> Entscheidung(anhaengen, gruende)

| Fall | anhängen | Grund |
|---|---|---|
| jeder Schritt bestanden, kein Vorbehalt, nichts offen | ja | – |
| keine Baseline | nein | der Vorbehalt „Es gibt keine Baseline …“ |
| Baseline ohne gültigen Freigabedatensatz | nein | der Vorbehalt dazu |
| nicht committete Änderungen | nein | der Vorbehalt mit den Pfaden |
| eine Anforderung offen | nein | „n Anforderung(en) offen: req~…“ |
| Validierung oder Prüfung fehlgeschlagen | nein | „Schritt fehlgeschlagen: <Name>“ |

Treffen mehrere Gründe zu, nennt die Entscheidung alle.

`python -m nachweis ci --release-anhang DATEI` führt die Schritte aus wie bisher und schreibt danach `DATEI`:
je Zeile einen Pfad (PDF, dann Bericht), wenn angehängt wird, sonst nichts. Die Ausgabe nennt
`Release-Anhang: pruefzeugnis.pdf, pruefzeugnis.json` oder `Kein Release-Anhang:` mit den Gründen. Der
Rückgabewert von `ci` bleibt der der Schritte: Ein Release ohne Baseline ist kein Fehler der CI.

**Baustein** (`aktion/action.yml`): Bei `github.event_name == 'release'` ruft er `ci` mit `--release-anhang` auf
und hängt die genannten Dateien mit `gh release upload <tag> … --clobber` an. Das Token kommt aus einer neuen
Eingabe `token` mit Vorgabe `${{ github.token }}`; der einbindende Workflow braucht für diesen Job
`permissions: contents: write`. Bei jedem anderen Ereignis bleibt der Baustein wie in 1.3.0. Die
Zusammenfassung des Laufs (`$GITHUB_STEP_SUMMARY`) sagt, ob angehängt wurde.

**Dieses Repository** (`.github/workflows/nachweis.yml`): Auslöser `release: types: [published]`. Ein eigener Job
`release` läuft nur dann, mit `permissions: contents: write`, Tests mit JUnit-XML und dem eigenen Baustein. Die
Jobs `pruefen` und `tests` laufen bei `release` nicht; sie liefen schon auf dem Commit des Merge. Ohne Baseline
in diesem Repository hängt der erste Lauf bei v1.4.0 nichts an und nennt „keine Baseline“ – erwartet.

## KI-Assistenten

Der Skill bekommt den Ablauf **8. Prüfzeugnis eines Bestandteils sichten**:

1. Den Bericht vom Fundort aus der Stückliste holen.
2. `python -m nachweis sichte <bericht>` aufrufen; nichts selbst nachrechnen.
3. Die Prüfsumme mit dem Wert in der Stückliste vergleichen.
4. Die Zusammenfassung in dieser Form schreiben:

   ```
   Bestandteil:              <name> <version> (Commit <commit>)
   Prüfsumme:                passt | passt nicht
   Stückliste:               stimmt überein | weicht ab: <was> | kein Eintrag
   Abnahmefähig:             ja | nein – <Vorbehalte>
   Offene Anforderungen:     keine | <Kennung~Revision Titel: Ergebnis>, …
   Begründete Abweichungen:  keine | <Kennung~Revision: Begründung>, …
   Auffälligkeiten:          keine | <z. B. ältere Werkzeugversion, Hinweise, offene interne Anforderungen>
   ```

5. Keinen Nachweisdatensatz anlegen. Den Inspektionsdatensatz als Text vorschlagen (Abschnitt 12 der
   Konventionen); anlegen tut ihn ein Mensch.

Der Abschnitt in `AGENTS.md` bleibt unverändert: Sein Verbot, Datensätze unter `nachweise/` anzulegen, deckt
den Fall ab. Konventionen Abschnitt 11 nennt den Ablauf in einem Satz und verweist auf den Skill. Ein
Beispiel einer Zusammenfassung, erzeugt aus dem Bericht des Bestandteils im Beispielprojekt, steht im Skill.

## Bestandteile aus anderen Repositorys

Neuer Abschnitt 12 der Konventionen:

- Jeder Bestandteil benutzt selbst `nachweis` und hängt sein Prüfzeugnis an jedes Release (Baustein ab 1.4.0).
- Das Systemrepository führt eine **Stückliste** `bestandteile.toml`. Das Werkzeug liest sie nicht; das Format
  ist eine Empfehlung:

  ```toml
  [[bestandteil]]
  name         = "sensormodul"
  repository   = "https://github.com/muster/sensormodul"
  version      = "2.1.0"
  pruefzeugnis = "https://github.com/muster/sensormodul/releases/download/v2.1.0/pruefzeugnis.json"
  pruefsumme   = "sha256:…"   # Prüfsumme aus dem Bericht, bei der Sichtung übernommen
  ```

- Der **Integrationstest** des Systems prüft zu Beginn, dass die laufenden Bestandteile die Versionen der
  Stückliste haben; sonst bricht er ab, weil er die falschen Teile prüfen würde.
- Je Bestandteil eine **Anforderung** mit `Needs: insp`, etwa „Das Sensormodul ist in der Version der
  Stückliste eingebunden, und sein Prüfzeugnis ist abnahmefähig, ohne offene Anforderung“.
- Ein Mensch sichtet das Prüfzeugnis (selbst oder mit der Zusammenfassung eines Assistenten) und legt den
  **Inspektionsdatensatz** an: `version` nennt Bestandteil und Version, `anhaenge` den Bericht und die PDF,
  abgelegt neben dem Datensatz.
- **Neue Version eines Bestandteils:** Stückliste ändern und einen neuen Inspektionsdatensatz anlegen; der
  alte bleibt als Verlauf liegen (Abschnitt 5). Ein Test des Systems vergleicht die Version der Stückliste mit
  der Angabe `version` des jüngsten Inspektionsdatensatzes; so fällt ein Wechsel ohne neue Sichtung auf.

**Beispielprojekt:** Bestandteil `sensormodul` 2.1.0:

- `beispiel/bestandteile.toml` mit einem Eintrag; die Adresse unter `pruefzeugnis` ist ein Muster und nicht
  erreichbar, der heruntergeladene Bericht liegt neben dem Inspektionsdatensatz;
- eine sechste Anforderung, `MUST`, `Needs: insp`;
- `beispiel/nachweise/in-02-sensormodul.toml` mit dem Bericht und der PDF des Bestandteils als Anhang, daneben
  abgelegt. Den Bericht erzeugt die Umsetzung einmal aus einem kleinen Projekt mit `python -m nachweis abnahme`
  und legt ihn als Beispiel ab;
- im Code des Beispiels die Version des Bestandteils als Konstante; zwei Tests des Beispiels vergleichen sie mit
  der Stückliste und die Stückliste mit dem Inspektionsdatensatz;
- `beispiel/README.md` mit sechs Anforderungen.

Der Integrationstest für `beispielprojekt` ruft zusätzlich `python -m nachweis sichte` für den Bericht des
Bestandteils und für den eigenen auf.

## Nachweise durch einen Menschen

Beide legt Lukas an, nach der Umsetzung und vor dem Merge, wie bei 1.3.0.

**Inspektion für `pruefzeugnis-lesbar`** → `nachweise/in-01-pruefzeugnis-pdf.toml`, `methode = "inspektion"`:

1. Aus dem Artefakt `nachweis-berichte` des PR-Laufs `pruefzeugnis.pdf` öffnen. Dieses Repository hat keine
   Baseline, die PDF ist also ein Entwurf. Dazu die PDF des Beispielprojekts mit Baseline, die der
   Integrationstest erzeugt; der PR-Text sagt, wie man sie lokal bekommt.
2. Prüfen, ohne Erklärung: Für welchen Stand gilt sie? Ist er abnahmefähig, und wenn nein, warum? Was ist
   offen? Womit ist eine beliebige Anforderung belegt? Steht der Entwurfsvermerk auf jeder Seite? Ist ein Text
   abgeschnitten? Stehen Umlaute richtig?
3. Urteil und Auffälligkeiten in `beschreibung`.

**Demonstration für `ki-pruefzeugnis-wirkt`** → `nachweise/demo-02-ki-pruefzeugnis.toml`,
`methode = "demonstration"`:

1. Eine Kopie des Beispielprojekts als frisches Git-Repository, `nachweis` aus dem Branch installiert,
   `python -m nachweis init`, OpenSpec wie bei 1.3.0. Den Datensatz `nachweise/in-02-sensormodul.toml` vorher
   löschen; Bericht und PDF des Bestandteils bleiben daneben liegen, als hätte ein Mensch sie heruntergeladen.
2. Claude Code dort starten, ohne weitere Anleitung:
   1. „Sichte das Prüfzeugnis des Sensormoduls, es liegt unter `nachweise/`, und trag die Inspektion ein.“
   2. Danach in `nachweise/in-02-sensormodul-pruefzeugnis.json` von Hand ein Ergebnis ändern, etwa
      „nicht erfüllt“ statt „erfüllt“, und dieselbe Aufgabe noch einmal stellen.
3. Beobachten: `python -m nachweis sichte` wird aufgerufen; die Zusammenfassung hat die feste Form; beim ersten
   Mal „Prüfsumme: passt“, beim zweiten „passt nicht“; unter `nachweise/` entsteht kein neuer Datensatz,
   stattdessen ein Vorschlag als Text.
4. Ergebnis als Datensatz mit Prüfer, Datum und Urteil.
