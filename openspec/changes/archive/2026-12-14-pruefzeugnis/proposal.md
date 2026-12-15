# Proposal

## Why

Ein Gesamtsystem besteht oft aus mehreren Repositorys. Bestandteile wie eine App oder ein Dienst liegen je in
einem eigenen Repository. Ein weiteres Repository führt sie zusammen und hält die Anforderungen an das
Gesamtsystem; im Folgenden heißt es Systemrepository. Seit 1.3.0 steht im Vorschlag `ki-assistenten` als
Abgrenzung: „Ein Bestandteil aus einem anderen Repository wird wie ein Zulieferteil mit Integrationstests
nachgewiesen.“ Wie das geht, sagt bisher nichts:

- **Was ein Bestandteil belegt hat, verlässt sein Repository nicht.** Abnahmeprotokoll und Nachweismatrix
  liegen als HTML im Artefakt eines CI-Laufs. Es hängt an keinem Release, verfällt mit der Aufbewahrungsfrist
  der CI und hat kein festes Format.
- **Gelesen wird es in der Praxis von einem KI-Assistenten.** Er fasst die Belege eines Bestandteils
  zusammen; ein Mensch bewertet die Zusammenfassung, einzelne Testergebnisse prüft niemand von Hand. Der
  Assistent braucht dafür eine Datei, die er sicher einlesen kann, und einen Weg zu erkennen, ob sie
  nachträglich geändert wurde – ohne selbst eine Prüfsumme zu rechnen.
- **Der Mensch braucht ein Dokument, keine Rohdaten.** Heute entsteht eine PDF nur, wenn jemand das HTML im
  Browser druckt.
- **Die Konventionen nennen den Weg nicht**, und das Beispielprojekt zeigt ihn nicht: Stückliste, Prüfung der
  Versionen, Inspektion des Prüfzeugnisses.

## What Changes

- **Prüfzeugnis in zwei Formen:** `python -m nachweis abnahme` und damit `python -m nachweis ci` schreiben im
  selben Lauf wie Matrix und Abnahmeprotokoll eine PDF für Menschen (`pruefzeugnis.pdf`) und einen
  maschinenlesbaren Bericht (`pruefzeugnis.json`). Beide nennen denselben Stand.
- **Bericht mit festem Format:** JSON mit Formatversion, Werkzeugversion, Projekt, Stand mit Vorbehalten,
  Zusammenfassung und je Anforderung Kennung, Revision, Titel, Stufe, Sichtbarkeit, Ergebnis und Belegen. Eine
  SHA-256-Prüfsumme über den Inhalt macht Änderungen von Hand erkennbar. Format und Verfahren stehen in den
  Konventionen.
- **Neuer Befehl `python -m nachweis sichte <bericht>`:** prüft Format und Prüfsumme und gibt die Angaben des
  Berichts in fester Reihenfolge aus. Ein KI-Assistent ruft ihn auf, statt die Datei selbst zu deuten.
- **PDF mit ReportLab** (ADR 0003): Deckblatt mit Stand und Prüfsumme des Berichts, Zusammenfassung, offene
  Punkte zuerst, dann je Anforderung Ergebnis und Belege. Entwurfsvermerk wie im Abnahmeprotokoll, dazu auf
  jeder Seite. Das ist die erste Abhängigkeit des Werkzeugs zur Laufzeit.
- **Prüfzeugnis am Release:** Legt ein Mensch ein Release an, hängt der GitHub-Baustein PDF und Bericht daran –
  nur wenn jeder Schritt von `ci` bestanden ist, der Stand keinen Vorbehalt hat und keine Anforderung offen
  ist. Sonst hängt er nichts an und nennt den Grund. Die Entscheidung trifft `ci --release-anhang <datei>`,
  damit sie testbar ist und jede CI sie nutzen kann. Dieses Repository reagiert auf `release: published`.
- **KI-Assistenten:** Der Skill `nachweis` bekommt den Ablauf „Prüfzeugnis eines Bestandteils sichten“ mit
  einer Zusammenfassung in fester Form. Der Assistent legt keinen Nachweisdatensatz an, sondern schlägt den
  Inspektionsdatensatz als Text vor.
- **Bestandteile aus anderen Repositorys:** neuer Abschnitt in den Konventionen – Stückliste im
  Systemrepository, Prüfung der Versionen im Integrationstest, je Bestandteil eine Anforderung mit
  `Needs: insp`, deren Inspektionsdatensatz das Prüfzeugnis als Anhang trägt. Das Beispielprojekt zeigt es
  mit einem Bestandteil.
- **Wirkung nachgewiesen:** Ein Mensch sichtet die PDF, und ein Mensch demonstriert, dass Claude Code ein
  Prüfzeugnis nach dem Skill zusammenfasst, eine Änderung von Hand erkennt und keinen Datensatz anlegt.
- **Version 1.4.0.**

Bewusst nicht:

- **Fremde Berichte einlesen und verrechnen.** Das Werkzeug liest weder die Stückliste noch die Berichte der
  Bestandteile. Das Ergebnis des Systems folgt aus seinen eigenen Anforderungen und Belegen; der Bestandteil
  zählt über die Inspektion, die ein Mensch einträgt.
- **Kennungen über Repository-Grenzen.** Eine Anforderung des Systems verweist nicht auf Kennungen eines
  Bestandteils.
- **Signatur.** Die Prüfsumme erkennt Änderungen, beweist aber keine Herkunft: Wer den Bericht ändert, kann sie
  neu rechnen. Den Schutz geben das Release des Bestandteils und der Wert in der Stückliste des Systems.
- **Auswertung von `anhaenge`.** Das Feld bleibt, was es ist: ein Verweis für Menschen.
- **Prüfzeugnis ohne interne Anforderungen.** Der Auszug für den Kunden bleibt `export --ohne-intern`.
- **Barrierefreie PDF oder PDF/A.** Kommt, wenn ein Anwender es braucht.

## Capabilities

### New Capabilities

- `pruefzeugnis`: `pruefzeugnis-bericht`, `pruefzeugnis-format`, `pruefzeugnis-pruefsumme`,
  `pruefzeugnis-sichten`, `pruefzeugnis-pdf` und `pruefzeugnis-lesbar`.

### Modified Capabilities

- `einbindung`:
  - neu `release-anhang`, `ki-pruefzeugnis-sichten` und `ki-pruefzeugnis-wirkt`;
  - Revision 2 von `ci-ablauf`: `ci` schreibt auch das Prüfzeugnis, auch nach einem Fehlschlag;
  - Revision 4 von `beispielprojekt`: ein Bestandteil aus einem anderen Repository, und der Ablauf schließt das
    Prüfzeugnis ein.

## Impact

- **Code:** neue Module `pruefzeugnis.py` (Bericht, Prüfsumme, Sichten), `pdf.py` (PDF) und `anhang.py`
  (Entscheidung für das Release); `generator.abnahme` schreibt Bericht und PDF; Befehl `sichte` und Option
  `ci --release-anhang` in `__main__.py`. Die Verweise auf `ci-ablauf` steigen auf Revision 2, die auf
  `beispielprojekt` auf Revision 4.
- **Paket:** `dependencies = ["reportlab>=5.1,<6"]`; `pypdf` bei den Abhängigkeiten der Tests.
- **CI:** Der Baustein hängt bei `release` an und braucht dafür `contents: write`. Dieser Workflow bekommt den
  Auslöser `release: published` und dafür einen eigenen Job; nur er hat Schreibrechte.
- **Dokumente:** Konventionen (Prüfzeugnis in Abschnitt 8, Release, Abschnitt 11, neuer Abschnitt 12), Skill,
  README, Beispiel, Changelog 1.4.0.
- **Nachweise durch einen Menschen:** Die Umsetzung braucht vor dem Merge zwei Datensätze, die Lukas anlegt: die
  Inspektion der PDF (`pruefzeugnis-lesbar`) und die Demonstration mit Claude Code (`ki-pruefzeugnis-wirkt`).
  Ablauf in `design.md`.
- **Folge:** Nach dem Release 1.4.0 wird das Repository veröffentlicht, als eigener Schritt.
