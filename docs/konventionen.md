# Konventionen

Verbindlich für jedes Projekt, das dieses Werkzeug nutzt. Die Prüfung `python -m nachweis pruefen` setzt
die Regeln 1 bis 4 durch.

## 1. Anforderungen schreiben (OpenSpec)

- Anforderungen stehen in `openspec/specs/<faehigkeit>/spec.md`, dem **gültigen Stand**. Änderungen laufen
  als Vorschlag unter `openspec/changes/<name>/` und gehen beim Archivieren in den gültigen Stand über.
- Text auf Deutsch. Die Überschriften der Struktur und das Schlüsselwort **SHALL** bleiben englisch, weil
  OpenSpec sie prüft. `SHALL` heißt „muss“.
- Satzmuster nach EARS: immer gültig („Das System SHALL …“), ereignisgesteuert („Wenn …, SHALL …“),
  zustandsgesteuert („Solange …, SHALL …“), unerwünschtes Verhalten („Falls …, dann SHALL …“).
- Jede Anforderung hat mindestens ein Szenario (`#### Scenario:` mit **WHEN**/**THEN**). Das Szenario ist
  das Abnahmekriterium.

## 2. Kennung und Nachweisarten

Direkt unter dem SHALL-Satz, jeweils auf eigener Zeile:

    ### Requirement: Kein Modell-Schlüssel am Arbeitsplatz
    Sobald ein Server verbunden ist, SHALL am Arbeitsplatz kein Modell-Schlüssel liegen.

    `req~modell-schluessel~1`

    Needs: impl, utest, negtest

- **Kennung** = `typ~kurzname~revision`. Typ ist `req`. Kurzname klein, ohne Umlaute, mit Bindestrichen,
  im ganzen Repository eindeutig. Die Kennung steht in Backticks, sonst stellt Markdown die Tilden als
  Durchstreichung dar.
- **Genau eine** Kennung je Anforderung. Eine Kennung wird nie wiederverwendet, auch nicht nach dem Streichen.
- **Needs** nennt, welche Belege verlangt sind:

| Art | Bedeutung | Beleg |
|---|---|---|
| `impl` | Umsetzung | Tag im Code |
| `utest` | automatischer Test | Tag über der Testfunktion, Ergebnis aus JUnit-XML |
| `itest` | Integrations- oder Systemtest | wie `utest` |
| `negtest` | Negativtest: schlägt an, wenn der Schutz fehlt | wie `utest` |
| `insp` | Inspektion (Sichtprüfung, Review, Checkliste) | Nachweisdatensatz |
| `meas` | Messung | Nachweisdatensatz mit Messwert und Grenzen |
| `demo` | Demonstration im Gebrauch | Nachweisdatensatz |
| `anal` | Analyse (Berechnung, Simulation, Modell) | Nachweisdatensatz |

Projekte ohne Software verlangen typischerweise nur `insp`, `meas` und `demo`.

## 3. Revision

- Ändert sich die **Bedeutung** einer Anforderung, steigt die Revision: `~1` → `~2`. Damit gelten alle
  Belege zu `~1` als veraltet, bis sie nachgezogen sind. Das ist gewollt: Jede Änderung erzwingt eine
  Nachprüfung.
- Reine Umformulierung ohne Bedeutungsänderung behält die Revision. Im Zweifel erhöhen.
- Umbenennen der Überschrift ändert die Kennung **nicht**.

## 4. Verweise im Code und in Tests (OpenFastTrace-Tags)

- Umsetzung, als Kommentar über der Stelle:

      # [impl->req~modell-schluessel~1]

- Test, als Kommentar **direkt über der Testfunktion**, in der langen Form mit dem Testnamen:

      # [utest~test_kein_schluessel_mit_server~1->req~modell-schluessel~1]
      def test_kein_schluessel_mit_server(): ...

  Der Name im Tag muss dem Testnamen entsprechen, den der Testrahmen ins JUnit-XML schreibt. Daran ordnet
  der Nachweisgenerator das Ergebnis zu.
- Das Kommentarzeichen richtet sich nach der Sprache (`//` in C, C++, TypeScript).

## 5. Manuelle Nachweise

Format und Ablage legt der Änderungsvorschlag `nachweisgenerator` fest (TOML-Dateien unter `nachweise/`).

## 6. Stände und Freigaben

- Ein **Baseline** ist ein vereinbarter, eingefrorener Stand der Anforderungen: Git-Tag
  `baseline/<x.y>` auf dem Commit, den der Kunde freigegeben hat.
- Die Freigabe des Kunden (unterschriebenes PDF oder Freigabe-Mail) liegt unter `freigaben/` und nennt
  Baseline und Commit. Ein Tag ohne Freigabedokument ist keine Baseline.
- Vorlagen dafür folgen in einem eigenen Änderungsvorschlag.

## 7. Werkzeuge

- OpenSpec wird mit fester Version aufgerufen: `npx @fission-ai/openspec@2.3.0 …`. OpenSpec sendet sonst
  anonyme Nutzungsdaten (Befehlsname, Version); abschalten mit `DO_NOT_TRACK=1` (in der CI automatisch aus).
- OpenFastTrace lädt `python -m nachweis` selbst, in der im Code festgelegten Version und mit geprüfter
  Prüfsumme. Direkter Aufruf: `python -m nachweis oft trace …`.
