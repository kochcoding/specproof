# Design

## Context

`nachweis` verfolgt eigene Anforderungen von der Spezifikation bis zum Beleg. Der Auftraggeber denkt aber in
den Kennungen seines eigenen Dokuments (#6). Zwei Urteile gibt es heute im Prüfzeugnis: **abgeschlossen**
(keine Anforderung offen) und **abnahmefähig** (freigegebene Baseline, sauberer Stand). Die Dokumente am
Release verlangen beides (`EIN-0014`).

Entscheidung von Lukas am 16.12.2026: Eine Kennung des Kundendokuments, die keine Anforderung aufgreift,
blockiert die Abnahme, außer sie entfällt mit Grund. Ohne diese Regel bliebe eine verlorene Kundenanforderung
unsichtbar, und das Werkzeug verfehlte seinen Zweck.

## Goals / Non-Goals

**Goals**

- Je Anforderung eine oder mehrere Kundenkennungen, sichtbar in allen vier Dokumenten.
- Vollständigkeit gegenüber dem Kundendokument wird geprüft und im Urteil berücksichtigt.
- Der Auftraggeber findet bei Freigabe und Abnahme seine Nummern wieder.
- Bestehende Projekte bleiben unverändert.

**Non-Goals**

- Import aus ReqIF, Word oder Excel; mehrere Kundendokumente; Vergleich von Fassungen (proposal.md).

## Decisions

### 1. Feldzeile statt Teil der Kennung oder Überschrift

`Kundenkennung: LH-017, Kap. 4.2.1` steht vor dem ersten Szenario, wie `Sichtbarkeit:` (`kennungen.zerlege`).
Sie gehört nicht zur Aussage, also prüft die Schlüsselwortprüfung sie nicht.

- *Kommas und mehrere Zeilen:* beides erlaubt, die Kennungen werden in Lesereihenfolge gesammelt. Eine
  Kundenkennung mit Komma ist damit nicht darstellbar; das ist selten genug und wird in den Konventionen
  genannt.
- *Verworfen:* Kundenkennung in der OpenFastTrace-Kennung (`req~LH-017~1`): ändert sich mit jeder Fassung des
  Kundendokuments und widerspricht der Regel, dass eine Kennung sich nie ändert.
- *Verworfen:* eigener Artefakttyp in OpenFastTrace (`kund~LH-017~1` mit `Covers:`): bildet „eine
  Kundenanforderung, mehrere eigene“ ab, aber jede Kundenkennung bräuchte eine Revision und einen Eintrag in der
  Spezifikation. Der Abgleich mit einer Liste ist einfacher und genügt.

### 2. Keine Kundenkennung an internen Anforderungen

Eine Anforderung mit Bezug zum Kundendokument betrifft den Kunden. Wäre sie intern, fehlte sie im Auszug
(`interne = false`), und die Zuordnung im Prüfzeugnis zeigte eine Lücke, die es nicht gibt, oder verriete,
dass es interne Anforderungen gibt. Deshalb ist die Kombination ein Befund. Damit enthält der Auszug dieselbe
Zuordnung wie das vollständige Prüfzeugnis.

### 3. Liste als CSV mit Kopfzeile

```toml
[kundendokument]
name  = "Lastenheft Muster GmbH, Fassung 3"   # erscheint in Freigabedokument und Prüfzeugnis
liste = "kunde/lastenheft.csv"               # relativ zum Projektordner
```

```text
Kennung;Titel;Entfällt
LH-001;Allgemeines;Kapitelüberschrift ohne eigene Anforderung
LH-017;Alarm bei Übertemperatur;
LH-018;Alarm quittieren;
```

- *CSV, Semikolon, UTF-8 mit oder ohne BOM:* so speichert Excel in deutscher Einstellung („CSV UTF-8“), und
  die Matrix nutzt dasselbe Trennzeichen. Spalten über die Kopfzeile, nicht über die Position; `Titel` und
  `Entfällt` sind freiwillig, weitere Spalten werden übergangen.
- *Andere Kodierung:* Befund mit dem Hinweis, die Datei als „CSV UTF-8“ zu speichern. Kein Raten der Kodierung.
- *Verworfen:* Liste in `nachweis.toml`. Bei Hunderten Kennungen unhandlich und nicht aus Excel zu übernehmen.
- *Verworfen:* eine Kennung je Zeile ohne Kopfzeile. Kein Platz für Titel und Grund.

### 4. Abgleich: was scheitert, was nur hinweist

| Fall | Wirkung in `pruefen` | Wirkung im Urteil |
|---|---|---|
| Kundenkennung fehlt in der Liste (Tippfehler, alte Fassung) | Befund, scheitert | – |
| Kundenkennung entfällt laut Liste | Befund, scheitert | – |
| Liste fehlerhaft (Datei, Spalte, leer, doppelt) | Befund, scheitert | – |
| Kennung der Liste nicht aufgegriffen | Hinweis, besteht | nicht abgeschlossen |
| Kennung entfällt mit Grund | – | zählt nicht |

Eine nicht aufgegriffene Kennung lässt `pruefen` bestehen: Solange ein Projekt seine Anforderungen schreibt,
sind viele Kennungen offen, und ein Befund an jedem Tag verdeckt echte Fehler. Bei der Abnahme zählt sie wie
eine offene Anforderung (`KUN-0004`). Die Formalprüfung „abnahmefähig“ bleibt davon unberührt, wie bei offenen
Anforderungen auch.

*Berichtigt bei der Umsetzung:* „wie eine offene Anforderung“ gilt auch für `--streng`. `python -m nachweis ci`
setzt `--streng` und endet daher mit 1, solange eine Kennung nicht aufgegriffen ist – genau wie bei einer
offenen Anforderung. Die CI eines Projekts, das `ci` aufruft, ist dann rot; grün bleibt nur `pruefen`.

Ohne Abschnitt `[kundendokument]` gibt es keinen Abgleich; Zeilen `Kundenkennung:` werden dann nur auf ihr
Format geprüft und angezeigt.

### 5. Ergebnis je Kundenkennung

Das ungünstigste Ergebnis ihrer Anforderungen, in der Reihenfolge nicht erfüllt, nicht geprüft, begründet nicht
umgesetzt, optional, erfüllt. Eine Kundenanforderung ist erst erfüllt, wenn alles erfüllt ist, was sie
aufgreift. Dazu kommen „entfällt“ (mit Grund) und „nicht aufgegriffen“.

### 6. Bericht Formatversion 3

Neue Pflichtfelder, alle übrigen wie in Version 2:

| Feld | Inhalt |
|---|---|
| `anforderungen[].kundenkennungen` | Liste der Kundenkennungen, leer ohne Zeile |
| `kundendokument` | `null` ohne Abschnitt `[kundendokument]`, sonst ein Objekt |
| `kundendokument.name` | Name aus `nachweis.toml` |
| `kundendokument.kennungen[]` | je Kennung der Liste in ihrer Reihenfolge |
| `kundendokument.kennungen[].kennung`, `.titel`, `.entfaellt` | `entfaellt`: Grund, leer wenn sie nicht entfällt |
| `kundendokument.kennungen[].anforderungen` | Kennungen der aufgreifenden Anforderungen (`req~SAF-0001~1`) |
| `kundendokument.kennungen[].ergebnis` | wie `anforderungen[].ergebnis`, dazu `entfällt` und `nicht aufgegriffen` (bei der Umsetzung als Wort wie die übrigen Ergebnisse, nicht als Schlüssel) |

`sichte` prüft die Pflichtfelder je Formatversion (`FELDER_JE_FORMAT`) und nennt nicht aufgegriffene Kennungen
unter „Offen“. Die Prüfsumme deckt die neuen Felder ab wie alle anderen.

### 7. Darstellung

- **Matrix:** Spalte Kundenkennung hinter Bereich. In der CSV immer, in der PDF nur, wenn mindestens eine
  Anforderung eine trägt (wie Bereich nur mit Legende).
- **Freigabedokument, Abnahmeprotokoll, Prüfzeugnis:** bei jeder Anforderung „Kunde: LH-017, LH-018“ in der
  Kopfzeile neben „SAF-0001 Rev. 1“.
- **Prüfzeugnis:** Abschnitt „Kundendokument: <Name>“ nach der Übersicht, eine Tabelle Kennung · Titel ·
  Anforderungen · Ergebnis. Nicht aufgegriffene Kennungen zusätzlich auf dem Deckblatt unter den offenen
  Punkten.
- **Freigabedokument:** Abschnitt „Kundendokument: <Name>“ nach der Änderungsliste mit Kennung · Titel ·
  Anforderungen, darunter gesondert „Entfällt“ (mit Grund) und „Nicht aufgegriffen“.

### 8. Revision

Eine geänderte Zeile `Kundenkennung:` ändert nicht die Bedeutung der Anforderung, also steigt die Revision
nicht. Weil die Zeile zum Text der Anforderung gehört, führt das Freigabedokument die Anforderung bei der
nächsten Baseline unter „Text geändert, Revision gleich“; der Auftraggeber sieht die neue Zuordnung also bei
der Freigabe. Die Konventionen sagen das in Abschnitt 3.

## Risks / Trade-offs

- **Listenpflege kostet Arbeit.** Ohne gepflegte Liste gibt es keinen Abgleich. Gegenmittel: Der Skill erhält
  einen Ablauf „Kundendokument übernehmen“, der die Liste aus dem Kundendokument erstellt und Kapitelüberschriften
  als „entfällt“ vorschlägt – zum Bestätigen durch einen Menschen.
- **Formatversion 3** zwingt Programme, die `pruefzeugnis.json` streng auf Version 2 prüfen, zu einer
  Anpassung. Die Felder der Version 2 bleiben gleich; `sichte` liest alle drei.
- **Kennung mit Komma** ist nicht darstellbar (Entscheidung 1).

## Open Questions

- **Umfang (Entscheidung von Lukas offen):** Empfohlen und hier beschrieben ist die Liste in 1.6.0 und der
  ReqIF-Import später. Fällt die Entscheidung anders aus, kommt der Import als eigene Gruppe in tasks.md dazu.
