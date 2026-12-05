# Proposal

## Why

Vor dem ersten Release lief am 05.12.2026 ein Probelauf nach dem README in einem frischen Projekt:
Python-Code mit pytest, C-Code mit GoogleTest-Ergebnis, ein Messprotokoll, Freigabe mit Baseline, Abnahme
und Änderungsprotokoll. Der Ablauf lief grün durch. Vier Stellen sollen vor `v1.0.0` behoben sein:

1. **Gleichnamige Tests brechen den Ablauf ab.** Zwei Testfunktionen `test_init` in zwei Modulen, von
   denen keine eine Anforderung belegt, lassen `matrix`, `abnahme` und `ci` mit Werkzeugfehler
   (Rückgabewert 2) enden; es entstehen keine Dokumente. In gewachsenen Projekten ist das alltäglich, in
   GoogleTest-Projekten mit Namen wie `Init` oder `Reset` je Testgruppe erst recht.
2. **Parametrisierte GoogleTest-Tests sind nicht zuzuordnen.** Ihre Varianten heißen `DoesBlah/0`,
   `DoesBlah/1` in der Gruppe `Inst/FooTest`. Zusammengefasst werden heute nur pytest-Varianten (`[…]`).
3. **Ein Entwurf ohne Grund.** Bleiben nach dem Testlauf nicht versionierte Dateien liegen (im Probelauf
   `__pycache__/`), ist jedes Dokument ein Entwurf. Welche Dateien das sind, sagt das Werkzeug nicht.
4. **Kein Beispiel.** Es gibt kein vollständiges Beispielprojekt, an dem man den Ablauf nachvollziehen
   kann, und nichts prüft, dass die Anleitung im README funktioniert.

## What Changes

- **Testzuordnung:** Ein Testverweis passt auf den Testnamen oder auf `Gruppe.Testname`; die Gruppe ist
  `classname` im JUnit-XML. Gleichnamige Tests ohne Verweis stören nicht mehr. Passt ein Verweis auf
  Tests in mehreren Gruppen, steht der Beleg als „mehrdeutig“ mit den Gruppen in der Matrix, und die
  Anforderung gilt als nicht geprüft. Der Ablauf bricht nicht mehr ab.
- **Varianten:** pytest-Parameter (`[…]`) und GoogleTest-Varianten (`/…` im Testnamen, Instanz- und
  Typteil in der Gruppe) werden zusammengefasst; das schlechteste Ergebnis zählt.
- **Entwurfsgrund:** Nachweismatrix, Freigabedokument, Abnahmeprotokoll und Konsolenausgabe nennen bis zu
  zehn Pfade, die den Stand zum Entwurf machen.
- **Konventionen:** neuer Abschnitt zu Testnamen: erlaubte Zeichen, `Gruppe.Testname`, Varianten,
  Testrahmen mit Freitext-Namen.
- **Beispielprojekt** `beispiel/`: ein Temperaturlogger mit drei Anforderungen (Test, Messung,
  Inspektion). Ein Integrationstest spielt damit die Anleitung aus dem README in einem frischen
  Git-Repository durch, bis zur Abnahme ohne Entwurfsvermerk. Das README verweist darauf.
- **Changelog** 1.0.0 ergänzt; das Datum ist der Tag des Releases.

## Capabilities

### New Capabilities

### Modified Capabilities
- `nachweismatrix`: Zuordnung von Testergebnissen über Name oder Gruppe und Name, Varianten, mehrdeutige
  Verweise.
- `abnahmeunterlagen`: Der Entwurfsvermerk nennt seine Ursache.
- `einbindung`: Beispielprojekt, das die Anleitung belegt.

## Impact

- Code: Einlesen der JUnit-Ergebnisse, Zuordnung in der Matrix, Ermittlung des Stands, Ausgabe der
  Dokumente und der Konsole.
- Neue Beleg-Kennzeichnung „mehrdeutig“ in Matrix (HTML, CSV) und Abnahmeprotokoll.
- Neuer Ordner `beispiel/`, außerhalb der Quellen dieses Repositorys; seine Kennungen mischen sich nicht
  in die eigene Nachweiskette.
- Keine neue Laufzeitabhängigkeit; die Integrationstests brauchen wie bisher OpenFastTrace und Node.js.
- Bestehende Projekte: Wer bisher lief, läuft unverändert. Verweise ohne Gruppe bleiben gültig.
- Nicht Teil dieser Änderung: das Release selbst, die Einbindung in ein bestimmtes Projekt, eine
  Übersetzung ins Englische.
