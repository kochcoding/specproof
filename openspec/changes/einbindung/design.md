# Design

## Context

Kundenprojekte liegen nicht immer in der eigenen GitHub-Organisation und nicht immer auf GitHub. Der Kern
des Werkzeugs ist deshalb die Python-Kommandozeile; der GitHub-Baustein ist eine dünne Hülle darum.
Probe vom 04.12.2026 mit OpenFastTrace 4.12.1: Verweise in `.py`, `.toml` und `.yml` werden gelesen,
in `.txt` nicht; eine Anforderung mit `Needs: meas` ohne Verweis gilt als Lücke.

## Goals / Non-Goals

**Goals:**
- Ein Projekt braucht für die CI eine Zeile (GitHub) oder einen Befehl (jede andere CI).
- Baustein und Werkzeug haben immer dieselbe Version.
- Ein Projekt ohne Software (nur Inspektion, Messung, Demonstration) läuft grün durch.

**Non-Goals:**
- Bausteine für andere CI-Systeme, Veröffentlichung auf PyPI.
- Automatische Releases. Tags setzt weiterhin ein Mensch.

## Decisions

**Manuelle Nachweise als erzeugte Verweise.** Die Prüfung schreibt vor dem Aufruf von OpenFastTrace eine
Datei in den Zwischenspeicher (`.cache/nachweis-trace/manuell.py`) mit je Datensatz einer Zeile
`# [meas~<dateiname>~1->req~<kennung>~<rev>]` und gibt sie OpenFastTrace mit. Die Kennung steht damit
nur im Datensatz. Verworfen: den Verweis von Hand in den Datensatz schreiben – zwei Stellen, die
auseinanderlaufen können.

**Nur Datensätze zur aktuellen Revision.** Nennt ein Datensatz eine ältere Revision, wird er nicht
übergeben. So meldet OpenFastTrace keine „falsche Version“ für alte Protokolle, die laut Konvention liegen
bleiben dürfen. Nach einem Revisionssprung ohne neues Protokoll bleibt die Anforderung unbelegt – das ist
gewollt.

**Ein Ablauf für alle CI-Systeme: `python -m nachweis ci`.** Reihenfolge: flacher Klon? → OpenSpec
validieren → prüfen → Abnahmeprotokoll und Matrix. Alle Schritte laufen auch nach einem Fehlschlag weiter,
damit die Dokumente zur Fehlersuche vorliegen; der Rückgabewert ist der schlechteste. Die OpenSpec-Version
steht im Code neben der OpenFastTrace-Version; `DO_NOT_TRACK=1` und `OPENSPEC_TELEMETRY=0` setzt der
Befehl selbst. Die Tests des Projekts laufen vorher und schreiben JUnit-XML an die Stelle aus
`nachweis.toml` – welche Testrahmen ein Projekt nutzt, weiß nur das Projekt.

**GitHub-Baustein installiert aus sich selbst.** GitHub lädt den Baustein mitsamt Repository in der
eingebundenen Version herunter; der Baustein installiert das Werkzeug aus diesem Ordner
(`${{ github.action_path }}/..`). Damit gibt es keine zweite Versionsangabe und keinen zusätzlichen
Download. Bei einem privaten Repository brauchen einbindende Repositories der eigenen Organisation keinen
Schlüssel, sofern der Zugriff auf Actions in den Repository-Einstellungen freigegeben ist.

**Grundausstattung ohne Überschreiben.** `init` legt nur an, was fehlt, und meldet je Datei „angelegt“ oder
„vorhanden, unverändert“. Gibt es `openspec/config.yaml` schon, gibt `init` die Regeln zum Übernehmen aus,
statt YAML zu bearbeiten. Empfohlene Reihenfolge: erst `openspec init` (richtet OpenSpec und die
gewünschten KI-Werkzeuge ein), dann `nachweis init`. Die Konventionen werden mit Versionsangabe kopiert,
damit ein Kunde sie mit dem Projekt zusammen lesen kann. `--ohne-code` setzt als Quellen nur die
Spezifikationen, keine JUnit-Dateien und legt eine Beispielanforderung mit `Needs: meas` an.

**Version an einer Stelle.** `src/nachweis/__init__.py` trägt die Version; `pyproject.toml` liest sie
(`dynamic`). Release-Ablauf: Version im PR erhöhen, mergen, ein Mensch setzt den Tag `v<version>`.

## Risks / Trade-offs

- [`github.action_path` zeigt bei einem lokal eingebundenen Baustein (`uses: ./aktion`) in den eigenen
  Checkout, bei einem entfernten in den heruntergeladenen Baustein] → Beide Fälle installieren aus dem
  Ordner darüber. Der lokale Fall läuft in jeder CI dieses Repositorys; der entfernte wird beim ersten
  einbindenden Projekt bestätigt.
- [Privates Repository: Projekte außerhalb der eigenen GitHub-Organisation kommen nicht an den Baustein]
  → Entscheidung über die Sichtbarkeit vor dem ersten Release; sonst dort `pip install` mit Zugangsschlüssel.
- [OpenSpec-Validierung braucht Node.js] → Der Baustein richtet Node ein; in anderen CI-Systemen meldet
  `nachweis ci` ein fehlendes `npx` mit Abhilfe.
- [Kopierte Konventionen veralten] → Versionsangabe im Kopf der Datei; `init` überschreibt sie nicht,
  ein Update ist bewusst eine Handlung im Projekt.
