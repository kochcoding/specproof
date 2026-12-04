# Design

## Context

Die Prüfung (`nachweiskette`) liefert über OpenFastTrace schon die Verknüpfungen: Welche Tests und Belege
gehören zu welcher Anforderung. Es fehlt, was mit diesen Belegen passiert ist. OpenFastTrace liest keine
Testergebnisse ein (Recherche vom 04.12.2026, `docs/recherche/`).

## Goals / Non-Goals

**Goals:**
- Eine Matrix, die ohne Nacharbeit einem Kunden vorgelegt werden kann.
- Automatische und manuelle Belege in derselben Matrix und nach denselben Regeln.
- Keine neue Laufzeitabhängigkeit.

**Non-Goals:**
- Echtes PDF. Das druckfertige HTML lässt sich im Browser als PDF speichern. Ein eigener PDF-Weg kommt
  erst, wenn ein Kunde ihn verlangt.
- Vorlagen für Baseline-Freigabe, Änderungs- und Abnahmeprotokoll (eigener Änderungsvorschlag).
- Ablage und Signatur von Belegarchiven.

## Decisions

**Zuordnung Test → Anforderung über den Testnamen im Tag.** Tests tragen den Tag in der langen Form
`[utest~<testname>~1->req~<kennung>~<rev>]`. OpenFastTrace legt daraus ein Element mit genau diesem Namen
an (geprüft mit 4.12.1). Der Generator gleicht diesen Namen mit dem `name`-Attribut der `testcase`-Elemente
im JUnit-XML ab. Verworfen: eine zweite Markierung (pytest-Marker, JUnit-Property), weil zwei Markierungen
auseinanderlaufen können; eine Zuordnung über Datei und Zeile, weil viele Testrahmen sie nicht ins XML
schreiben.

**Ein Name, der im JUnit-XML mehrfach vorkommt, ist ein Fehler.** Lieber abbrechen als den falschen Test
werten.

**Manuelle Nachweise als TOML-Dateien unter `nachweise/`.** Je Datei ein Nachweis mit Kennung samt
Revision, Methode (`inspektion`, `messung`, `demonstration`, `analyse`), geprüfter Version, Datum, Prüfer,
Urteil und optionalem Messwert mit Grenzen und Verweis auf Anhänge. TOML liest die Standardbibliothek;
die Dateien sind im Git versioniert und damit nachvollziehbar. Verworfen: YAML (braucht ein Paket), CSV
(schlecht für Mehrzeiliges).

**Ergebnisregel je Anforderung:** nicht erfüllt, wenn ein gültiger Beleg fehlschlägt; sonst nicht geprüft,
wenn ein verlangter Beleg fehlt, übersprungen oder veraltet ist; sonst erfüllt. Damit kann ein fehlender
Status nie zu „erfüllt“ führen (die Falle, die die Recherche bei LOBSTER gefunden hat).

**Stand aus Git:** Commit und „ungespeicherte Änderungen“ kommen aus `git`; die Baseline-Kennung ist ein
Aufrufparameter (`--baseline`), Vorgabe ist der nächste Tag.

## Risks / Trade-offs

- [Testrahmen schreiben Testnamen unterschiedlich ins JUnit-XML, z. B. mit Parametern `test_x[a]`]
  → Abgleich auf den Namen ohne Parameterteil; alle Varianten müssen bestanden haben.
- [Der Tag steht über einem anderen Test als gemeint] → Die Prüfung meldet Tags, deren Name im
  JUnit-XML nicht vorkommt, als „nicht geprüft“; der Fehler fällt also auf.
- [OpenFastTrace 5.0 (geplant Q4 2027) ändert das aspec-Format] → Der Generator liest das Format nur an
  einer Stelle (`oft.lies_aspec`); die Portierung bleibt klein.
