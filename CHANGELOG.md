# Versionen

Alle wesentlichen Änderungen an `nachweis`. Versionen folgen [Semantic Versioning](https://semver.org/lang/de/).
Die Version steht nur in `src/nachweis/__init__.py`; ein Release ist der Tag `vX.Y.Z` auf dem Merge-Commit.

## 1.0.0 – 2026-12-05

Erste Version.

- **Nachweiskette prüfen:** Kennungen mit Revision in den OpenSpec-Anforderungen, Prüfung auf Eindeutigkeit
  und Vollständigkeit, Lückenprüfung mit OpenFastTrace 4.12.1 in fester Version mit geprüfter Prüfsumme.
- **Nachweismatrix** aus JUnit-Ergebnissen und manuellen Nachweisen (Inspektion, Messung, Demonstration,
  Analyse) als HTML und CSV, mit Baseline, Commit und Entwurfsvermerk.
- **Abnahmeunterlagen:** Freigabedokument, Änderungsprotokoll zwischen zwei Ständen und Abnahmeprotokoll;
  Baselines gelten nur mit Freigabedatensatz.
- **Einbindung:** `python -m nachweis ci` für jede CI, GitHub-Baustein `aktion/`, Grundausstattung mit
  `python -m nachweis init [--ohne-code]`; manuelle Nachweise zählen auch in der Prüfung.
- **Testzuordnung:** Ein Verweis nennt den Test oder `Gruppe.Testname`. Gleichnamige Tests ohne Verweis
  stören nicht, ein mehrdeutiger Verweis steht als „mehrdeutig“ in der Matrix. Varianten von pytest und
  GoogleTest werden zusammengefasst.
- **Entwurfsvermerk mit Ursache:** Konsole und Dokumente nennen bis zu zehn Pfade, die den Stand zum Entwurf
  machen.
- **Beispielprojekt** `beispiel/`: ein Temperaturlogger, dessen Anleitung ein Integrationstest bei jedem Lauf
  durchspielt.
- Alle Dokumente nennen die Version von `nachweis`, mit der sie erzeugt wurden.
