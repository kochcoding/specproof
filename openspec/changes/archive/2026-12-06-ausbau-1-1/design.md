# Design

## Context

Drei Werkzeuge lesen dieselbe Spezifikation, jedes mit eigenen Regeln:

- **OpenSpec 2.3.0** verlangt in jeder Anforderung vor dem ersten Szenario das Wort `SHALL` oder `MUST`
  (regulärer Ausdruck `\b(SHALL|MUST)\b`, nur Großbuchstaben). Fehlt es, ist das eine Warnung; der strenge
  Modus scheitert an jeder Warnung. Zeilen der Form `**Name**: …` überspringt diese Prüfung, wenn weiterer
  Text da ist (Quelltext `core/parsers/requirement-text.js`, gelesen am 06.12.2026).
- **OpenFastTrace 4.12.1** liest die Kennung in Backticks und die Zeile `Needs:`; andere Zeilen sind für
  es Beschreibung.
- **nachweis 1.0.0** liest Titel, Kennung, `Needs:` und den übrigen Text als Block.

Probe vom 06.12.2026 mit allen drei Werkzeugen:

| Form | OpenSpec streng | OpenFastTrace | nachweis 1.0.0 |
|---|---|---|---|
| `Verbindlichkeit: MUST` als eigene Zeile | besteht | liest Kennung und Needs | liest |
| `Verbindlichkeit: MUST NOT` | besteht | – | – |
| `Verbindlichkeit: SHOULD` | Warnung, scheitert; Archivieren klappt | – | – |
| Tabelle mit Kennung in einer Zelle | besteht | findet die Kennung nicht | – |
| GIVEN, AND im Szenario | besteht | – | – |

Die JSON-Ausgabe von `openspec validate --all --strict --json` nennt je Befund `level`, `path` und
`message`; die Warnung lautet für eine gültige Spezifikation
`Requirement "<Titel>" should contain SHALL or MUST (RFC 2119 best practice for English specs)` und für
einen Änderungsvorschlag `ADDED "<Titel>" should contain SHALL or MUST …`.

OpenFastTrace 4.12.1 liest Verweise aus `.c`, `.h`, `.cpp`, `.hpp`, `.cc`, `.inc`, `.v`, `.sv`, `.rs`,
`.go`, `.java`, `.kt`, `.cs`, `.ts`, `.js`, `.py`, `.lua`, `.m`, `.sh`, `.bat`, `.toml`, `.yaml`, `.yml`,
`.json`, `.xml`, `.ini`, `.cfg`, aber nicht aus `.s`, `.S`, `.asm`, `.vhd`, `.vhdl`, `.ino`, `.ld`,
`.cmake`, `.mk`, `.ps1`, `Makefile`, `CMakeLists.txt`, `.txt`, `.md`, `.rst` (Probe vom 06.12.2026, je
eine Datei mit einem Verweis).

## Goals / Non-Goals

**Goals:**
- Eine Anforderung liest sich als deutscher Satz; die Verbindlichkeit steht getrennt und eindeutig daneben.
- Jede Stufe endet in einem klaren Ergebnis; nichts bleibt „irgendwie erfüllt“.
- Begründete Abweichungen sind für den Kunden sichtbar und mit Nachweis belegt.
- Nur das jüngste Protokoll einer Methode zählt.
- Ein Dokument, das man dem Kunden ohne Nacharbeit geben kann.
- Bestehende Projekte laufen unverändert weiter.

**Non-Goals:**
- Prioritäten (MoSCoW: Must/Should/Could/Won't have); das ist Planung, keine Verbindlichkeit.
- Deutsche Schlüsselwörter.
- PDF- oder Word-Erzeugung im Werkzeug; das HTML wird im Browser als PDF gespeichert.
- Erkennen einer Umsetzung ohne Verweis.

## Decisions

**Feldzeilen.** Zwischen Kennung und erstem Szenario stehen eigene Zeilen:

```
### Requirement: Alarm bei Übertemperatur
`req~alarm~1`

Verbindlichkeit: MUST

Über 28 °C löst das Gerät einen Alarm aus.

Sichtbarkeit: intern

Needs: impl, utest
```

- Erlaubte Werte: `MUST`, `MUST NOT`, `SHOULD`, `SHOULD NOT`, `MAY`; genau eine Zeile.
- `Sichtbarkeit:` ist optional, einziger Wert `intern`.
- Die Aussage (alle übrigen Zeilen vor dem ersten Szenario) enthält keines der Wörter `MUST`, `SHALL`,
  `SHOULD`, `MAY`, `REQUIRED`, `RECOMMENDED`, `OPTIONAL` in Großbuchstaben, außer in Backticks.
  Backticks braucht dieses Repository selbst, weil seine Anforderungen über Schlüsselwörter sprechen.
- Ohne Zeile `Verbindlichkeit:` ist es die alte Schreibweise mit der Stufe `MUST`; OpenSpec verlangt dann
  wie bisher `SHALL` oder `MUST` im Satz.
- Verworfen:
  - Tabelle in der Quelldatei, weil OpenFastTrace die Kennung nicht findet (geprüft).
  - Fette Feldzeilen (`**Verbindlichkeit**: MUST`), weil OpenSpec sie bei der Wortprüfung überspringt.
  - `SHALL` im Feld, weil es mit `SHOULD` verwechselt wird (Entscheidung vom 06.12.2026).
  - Gleichbedeutende Wörter (`REQUIRED`, `RECOMMENDED`, `OPTIONAL`), damit jede Bedeutung genau eine
    Schreibweise hat.

**Bewertung je Stufe.** „Umgesetzt“ heißt: Ein Umsetzungsverweis (`impl`) zeigt auf die aktuelle Revision,
oder es liegt ein anderer Beleg zur aktuellen Revision vor als eine Begründung. „Begründung“ heißt: ein
Nachweisdatensatz zur aktuellen Revision mit dem Urteil „nicht umsetzbar“.

| Stufe | nicht umgesetzt, ohne Begründung | nicht umgesetzt, mit Begründung | umgesetzt |
|---|---|---|---|
| `MUST`, `MUST NOT` | nicht geprüft | nicht erfüllt, Begründung angezeigt | wie bisher |
| `SHOULD`, `SHOULD NOT` | nicht geprüft | begründet nicht umgesetzt | wie bisher; Begründung nur angezeigt |
| `MAY` | optional | optional, Begründung angezeigt | wie bisher |

„Wie bisher“ heißt: Jede verlangte Nachweisart braucht einen bestandenen, gültigen Beleg. Damit lässt sich
ein roter Test nicht nachträglich wegbegründen. Wer eine Abweichung begründen will, nimmt die Umsetzung
heraus. Für Anforderungen ohne Software (etwa `Needs: meas`) ist „umgesetzt“ der vorliegende Beleg.

**Begründung als Datensatz.** Ein Nachweisdatensatz mit `urteil = "nicht umsetzbar"` verlangt zusätzlich
das Feld `begruendung`. Die Methode bleibt eine der vier (Analyse, Messung, Demonstration, Inspektion): Der
Grund ist selbst nachzuweisen. Beispiel: Analyse „Funktion X gibt es auf dem iPhone 11 nicht“, Prüfer,
Datum. Solche Datensätze gehen nicht an OpenFastTrace; die Prüfung wertet sie selbst. Damit bleibt offen
und unerheblich, wie OpenFastTrace einen Beleg einer nicht verlangten Art behandeln würde.

**Lücken in der Prüfung.** Die Prüfung entscheidet über Lücken künftig aus der `aspec`-Ausgabe je
Anforderung statt aus der Zusammenfassung `ok`/`not ok`. Eine fehlende Abdeckung zählt nicht als Fehler bei
`SHOULD`/`SHOULD NOT` mit Begründung ohne Umsetzung und bei `MAY` ohne Umsetzung; die Prüfung nennt diese
Anforderungen. Jeder andere Mangel (veraltet, verwaist, doppelt, fehlende Abdeckung sonst) bleibt ein
Fehler. Der Klartextbericht von OpenFastTrace bleibt für Menschen erhalten.

**OpenSpec über das Werkzeug.** `ci` und der neue Befehl `validiere` rufen
`openspec validate --all --strict --json --no-interactive` mit fester Version und ohne Nutzungsdaten auf.
Ein Befund wird nur übergangen, wenn alle drei Bedingungen gelten:
1. Er ist eine Warnung.
2. Die Meldung ist die zu `SHALL or MUST`.
3. Die genannte Anforderung hat in der genannten Spezifikation oder im genannten Änderungsvorschlag die
   Stufe `SHOULD`, `SHOULD NOT` oder `MAY`.

Alle anderen Befunde werden wie von OpenSpec gemeldet ausgegeben und lassen die Validierung scheitern. Der
Meldungstext hängt an der OpenSpec-Version; ein Test hält ihn für 2.3.0 fest.

**Jüngstes Protokoll.** Gruppiert wird nach Anforderung (aktuelle Revision) und Methode.
- Es zählt der Datensatz mit dem jüngsten Datum.
- Bei mehreren am selben Tag zählt das schlechteste Urteil, in der Reihenfolge „nicht bestanden“, „nicht
  umsetzbar“, „bestanden“.
- Ältere Datensätze erscheinen als Verlauf mit Datum und Urteil.
- Datensätze zu älteren Revisionen bleiben wie bisher „veraltet“.
- Sortiert wird nach Datum, nicht nach dem Feld `version`: Das ist freier Text (Version, Seriennummer,
  Commit) und lässt sich nicht verlässlich vergleichen.

**Lesbare Darstellung.** Freigabedokument und Export bauen jede Anforderung aus ihren Teilen auf:
- Kennung, Titel, Verbindlichkeit, Aussage;
- Nachweisarten in Worten (`impl` Umsetzung, `utest` automatischer Test, `itest` Integrationstest,
  `negtest` Negativtest, `insp` Inspektion, `meas` Messung, `demo` Demonstration, `anal` Analyse);
- Szenarien als Tabelle mit Schlüsselwort und Text.

Markdown-Zeichen werden nicht angezeigt. Die alte Schreibweise erscheint mit Stufe `MUST` und
unverändertem Satz.

**Export.** `python -m nachweis export` schreibt im selben Lauf die Nachweismatrix und `export.html`. Der
Aufbau:
1. Deckblatt mit Projekt, Auftraggeber, Auftragnehmer, Baseline, Commit, Zeitpunkt und Werkzeugversion,
   gegebenenfalls mit Entwurfsvermerk und Ursache.
2. Übersicht: je Fähigkeit eine Zeile mit der Anzahl je Ergebnis.
3. Tabelle aller Anforderungen: Kennung, Titel, Verbindlichkeit, Aussage, Nachweis, Ergebnis.
4. Anhang je Anforderung: Szenarien, Belege, Verlauf, Begründung.

Druck-CSS setzt Seitenumbrüche vor Übersicht, Tabelle und Anhang. Verworfen:
- PDF im Werkzeug, weil das eine neue Abhängigkeit wäre und der Browser das schon kann.
- Mehrere Dateien, weil ein Kunde ein Dokument bekommen soll.

**Filter.** `export --ohne-intern` lässt Anforderungen mit `Sichtbarkeit: intern` aus Übersicht, Tabelle
und Anhang weg. Das Deckblatt sagt „Auszug ohne interne Anforderungen“, ohne deren Anzahl zu nennen.
Matrix, Freigabedokument und Abnahmeprotokoll bleiben vollständig. Ob es dort einen Filter braucht,
entscheidet sich am ersten echten Fall.

**Weitere Dateitypen.** Die Prüfung liest unter den Quellen aus `nachweis.toml` Verweise aus Dateien mit
den Endungen `.s`, `.S`, `.asm`, `.vhd`, `.vhdl`, `.ino`, `.ld`, `.cmake`, `.mk`, `.ps1` und aus Dateien
namens `Makefile` und `CMakeLists.txt`. Dazu kommen die Endungen oder Dateinamen, die ein Projekt in
`nachweis.toml` unter `weitere_dateitypen` nennt.
- `.txt`, `.md` und `.rst` sind nicht dabei, weil Dokumentation Verweise als Beispiele enthält.
- Ein Verweis in Kurzform (`[impl->req~x~1]`) wird für OpenFastTrace als Langform mit Pfad und Zeile im
  Namen geschrieben (`[impl~firmware-start.s-12~1->req~x~1]`), damit der Bericht die Herkunft zeigt.
- Langformen werden unverändert übergeben.
- Die Verweise kommen in die Datei, in der schon die manuellen Nachweise für OpenFastTrace stehen.
- Nennt ein Projekt eine Endung, die OpenFastTrace selbst liest, zählt derselbe Verweis doppelt als
  Abdeckung. Das ist harmlos; die Konventionen raten davon ab.

**Version 1.1.0.** Alles ist rückwärtsverträglich: Alte Schreibweise, Verweise, Datensätze und Befehle
gelten weiter, neue CSV-Spalten stehen am Ende.

## Risks / Trade-offs

- [OpenSpec ändert in einer späteren Version den Meldungstext] → Version ist fest; ein Test mit
  aufgezeichneter JSON-Ausgabe schlägt beim Wechsel an.
- [Eine Umsetzung ohne Verweis bleibt unsichtbar; ein `MAY` gilt dann als optional] → Konventionen
  verlangen den Verweis wie bei jeder Anforderung; im Review sichtbar.
- [Jemand begründet ein `SHOULD`, um Arbeit zu sparen] → Die Begründung verlangt einen Nachweis mit Prüfer
  und erscheint im Abnahmeprotokoll; der Kunde unterschreibt sie mit.
- [Zwei Protokolle am selben Tag mit verschiedenen Urteilen] → Das schlechteste zählt; der Verlauf zeigt
  beide.
- [Gemischte Schreibweisen in einem Repository] → Gültig in 1.x; das Änderungsprotokoll zeigt eine
  Umstellung als „Text geändert, Revision gleich“, weil sich die Bedeutung nicht ändert.
