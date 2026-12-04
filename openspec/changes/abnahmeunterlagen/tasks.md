# Tasks

## 1. Grundlagen

- [ ] 1.1 Beim Einlesen den ganzen Anforderungsblock (Titel, Text, `Needs:`, Szenarien) ohne Kennungszeile mitnehmen – bestehende Tests grün
- [ ] 1.2 Abschnitt `[projekt]` in `nachweis.toml` lesen (Name, Auftraggeber, Auftragnehmer; fehlende Angaben werden Leerzeilen) – `pytest` grün
- [ ] 1.3 Anforderungen eines beliebigen Git-Stands lesen (`git ls-tree`, `git show`), Ordner aus der `nachweis.toml` dieses Stands – Integrationstest mit echtem Git-Repository im Testordner, `python -m nachweis pruefen` grün

## 2. Baseline und Freigabe

- [ ] 2.1 Format des Freigabedatensatzes in `docs/konventionen.md` Abschnitt 6 beschreiben, Hinweis auf Lesezugriff; Beispiel unter `tests/daten/` – im PR sichtbar
- [ ] 2.2 Prüfung „Baseline nur mit belegter Freigabe“ in `python -m nachweis pruefen` – Tests (`utest` und `itest`) für `req~baseline-belegt~1`
- [ ] 2.3 CI: Checkout mit `fetch-depth: 0`, damit Prüfung und Matrix die Baselines sehen – CI-Lauf grün
- [ ] 2.4 Befehl `python -m nachweis freigabe [--baseline NAME]` mit Inhaltsverzeichnis je Fähigkeit und Änderungen gegenüber der vorigen Baseline – Tests für `req~freigabe-dokument~1`, `python -m nachweis pruefen` grün

## 3. Änderungsprotokoll

- [ ] 3.1 Zwei Stände vergleichen (neu, geändert, entfallen, Text geändert bei gleicher Revision; Leerraum vereinheitlicht) – Tests für `req~aenderungen-zwischen-staenden~1` (`utest` und `itest`) und `req~revision-ohne-sprung~1`
- [ ] 3.2 Befehl `python -m nachweis aenderungen --von STAND [--bis STAND]`, Ausgabe HTML und CSV – `python -m nachweis pruefen` grün

## 4. Abnahmeprotokoll

- [ ] 4.1 Befehl `python -m nachweis abnahme`: Protokoll und Matrix aus einem Lauf, offene Punkte, Mängelfelder, Abnahmeerklärung, Unterschriften – Tests für `req~abnahmeprotokoll~1`
- [ ] 4.2 Entwurfsvermerk bei ungespeicherten Änderungen oder fehlender Freigabe – Tests für `req~abnahme-vorbehalt~1`
- [ ] 4.3 Ablauf Freigabe → Tag → Änderung → Abnahme in `README.md` und `docs/konventionen.md` beschreiben – `python -m nachweis pruefen` und `python -m nachweis matrix --streng` grün

## Workflow follow-up

- Im selben PR nach der Umsetzung archivieren (`openspec archive abnahmeunterlagen`), damit gültige Anforderungen auf `main` nie unbelegt sind.
