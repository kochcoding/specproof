# Sicherheit

## Unterstützte Versionen

Sicherheitskorrekturen gibt es für die jeweils neueste Version (siehe [CHANGELOG.md](CHANGELOG.md)). Ältere
Versionen bekommen keine Korrekturen; bitte auf die neueste wechseln.

## Eine Lücke melden

Bitte **kein öffentliches Issue** anlegen. Melde die Lücke vertraulich über GitHub: im Repository unter
**Security** → **Report a vulnerability**. Nur die Pflegenden sehen die Meldung.

Hilfreich sind:

- betroffene Version oder Commit,
- was ein Angreifer tun kann und unter welchen Voraussetzungen,
- Schritte zum Nachstellen, wenn möglich mit einem kleinen Beispielprojekt.

Wir antworten im Meldeweg, stimmen eine Korrektur mit dir ab und nennen dich auf Wunsch im
[CHANGELOG.md](CHANGELOG.md), sobald die Korrektur veröffentlicht ist.

## Worauf `nachweis` achtet

- **OpenFastTrace** wird zur Laufzeit von seinem offiziellen Release geladen und beim Herunterladen gegen die
  SHA-256-Prüfsumme im Code geprüft (`src/nachweis/oft.py`). Weicht sie ab, wird das Archiv verworfen. Wer
  mit `NACHWEIS_OFT` ein eigenes Programm angibt, verantwortet dessen Herkunft selbst.
- **OpenSpec** läuft über `npx` immer in fester Version und mit `DO_NOT_TRACK=1`.
- **Abhängigkeiten:** Dependabot prüft jede Woche die Python-Pakete und die GitHub Actions und meldet bekannte
  Lücken. An jedem Release hängt eine SBOM (`sbom.cdx.json`, CycloneDX) mit allen Bestandteilen, Versionen
  und Lizenzen, auch OpenFastTrace und OpenSpec.
- **Der GitHub-Baustein** (`aktion/`) braucht Schreibrechte nur, um Dokumente an ein Release zu hängen
  (`permissions: contents: write`), und nur bei einem veröffentlichten Release.
- **Die Prüfsumme des Prüfzeugnisses** deckt nachträgliche Änderungen am Bericht auf; sie ist keine Signatur.
  Dass ein Bericht echt ist, belegt sein Fundort, etwa das Release ([Konventionen](docs/konventionen.md),
  Abschnitt 8).

Eine Lücke in OpenFastTrace oder OpenSpec selbst bitte dort melden, wo diese Programme gepflegt werden.
