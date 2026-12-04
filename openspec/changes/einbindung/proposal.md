# Proposal

## Why

Das Werkzeug weist bisher nur seine eigenen Anforderungen nach. Damit es in Kunden- und
Entwicklungsprojekten eingesetzt werden kann, fehlen vier Dinge:

1. **Eine Lücke:** Verlangt eine Anforderung nur einen manuellen Nachweis (`Needs: meas`), meldet die
   Prüfung sie als unbelegt, obwohl das Messprotokoll vorliegt. OpenFastTrace sieht die
   Nachweisdatensätze nicht (geprüft am 04.12.2026 mit 4.12.1). Ein Projekt ohne Software wäre damit
   immer rot.
2. **Ein fester Ablauf**, der in jeder CI gleich läuft – heute stehen die Schritte nur in der CI dieses
   Repositorys.
3. **Ein Baustein für GitHub**, den ein Projekt mit einer Zeile und fester Version einbindet.
4. **Eine Grundausstattung**, die ein neues Projekt mit einem Befehl bekommt, statt Dateien von Hand
   zu kopieren.

## What Changes

- Die Prüfung übergibt OpenFastTrace aus jedem Nachweisdatensatz zur aktuellen Revision einen Verweis
  seiner Nachweisart (`meas`, `insp`, `demo`, `anal`). Datensätze zu älteren Revisionen bleiben außen
  vor, damit alte Protokolle liegen bleiben dürfen.
- Neuer Befehl `python -m nachweis ci`: OpenSpec-Validierung (feste Version, Nutzungsdaten aus),
  Prüfung, Abnahmeprotokoll mit Nachweismatrix. Er läuft in GitHub, GitLab, Azure DevOps oder lokal
  gleich und bricht bei einem flachen Klon mit klarer Abhilfe ab.
- Neuer GitHub-Baustein `aktion/` (Composite Action):
  `uses: kochcoding/requirementManagement/aktion@v1.0.0`. Er installiert das Werkzeug aus sich selbst,
  also in genau der eingebundenen Version, führt `nachweis ci` aus und legt die Dokumente als Artefakt ab.
  Dieses Repository nutzt den Baustein in seiner eigenen CI.
- Neuer Befehl `python -m nachweis init [--ohne-code]`: legt Konfiguration, Ordner, Konventionen und
  OpenSpec-Regeln an, ohne Vorhandenes zu verändern.
- Jedes erzeugte Dokument nennt die Version des Werkzeugs.

## Capabilities

### New Capabilities
- `einbindung`: Macht das Werkzeug in anderen Projekten nutzbar – fester Ablauf, GitHub-Baustein,
  Grundausstattung – und belegt manuelle Nachweise auch gegenüber OpenFastTrace.

### Modified Capabilities

## Impact

- Neuer Code im Paket `nachweis` (Ablauf `ci`, `init`, Vorlagen als Paketdaten), neuer Ordner `aktion/`.
- Die Version steht nur noch an einer Stelle (`src/nachweis/__init__.py`); `pyproject.toml` liest sie.
- Eigene CI ruft den Baustein auf statt der Einzelschritte.
- Keine neue Laufzeitabhängigkeit.
- Nicht Teil dieser Änderung: Bausteine für GitLab oder Azure DevOps (dort genügt `python -m nachweis
  ci`), Veröffentlichung auf PyPI, das Release selbst, die Einbindung in ein bestimmtes Projekt.
