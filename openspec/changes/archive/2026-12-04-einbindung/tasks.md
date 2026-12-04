# Tasks

## 1. Manuelle Nachweise in der Prüfung

- [x] 1.1 Aus Datensätzen zur aktuellen Revision eine Verweisdatei im Zwischenspeicher erzeugen und OpenFastTrace mitgeben – Tests (`utest`, `itest` mit echtem OpenFastTrace) für `req~manuell-im-trace~1`, `python -m nachweis pruefen` grün

## 2. Ablauf für jede CI

- [x] 2.1 Version an einer Stelle (`__init__.py`, `pyproject.toml` dynamisch) und im Kopf aller vier Dokumente – Tests für `req~werkzeugversion-im-dokument~1`
- [x] 2.2 Befehl `python -m nachweis ci` (OpenSpec-Version im Code, Nutzungsdaten aus, alle Schritte, schlechtester Rückgabewert) – Tests für `req~ci-ablauf~1`
- [x] 2.3 Flachen Klon erkennen und mit Abhilfe abbrechen – Tests für `req~flacher-checkout~1`, `python -m nachweis pruefen` grün

## 3. GitHub-Baustein

- [x] 3.1 `aktion/action.yml`: Python und Node einrichten, Werkzeug aus dem Baustein-Ordner installieren, `nachweis ci`, Artefakt auch bei Fehlschlag – Tests für `req~ci-baustein~1`; `aktion/` als Quelle in `nachweis.toml`
- [x] 3.2 Eigene CI: Tests, dann `uses: ./aktion` statt der Einzelschritte – CI-Lauf grün, Artefakt mit Abnahmeprotokoll vorhanden

## 4. Grundausstattung

- [x] 4.1 Vorlagen als Paketdaten; Befehl `python -m nachweis init [--ohne-code]` – Tests für `req~init-grundausstattung~1`
- [x] 4.2 Probe ohne Software: `init --ohne-code` in einem leeren Git-Repository, ein Messprotokoll ablegen, `pruefen` und `abnahme --streng` grün – Integrationstest
- [x] 4.3 `README.md`: Einbindung (GitHub mit einer Zeile, andere CI mit einem Befehl) und Release-Ablauf – `python -m nachweis ci` grün

## Workflow follow-up

- Im selben PR nach der Umsetzung archivieren (`openspec archive einbindung`), damit gültige Anforderungen auf `main` nie unbelegt sind.
