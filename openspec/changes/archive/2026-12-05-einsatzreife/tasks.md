# Tasks

## 1. Testzuordnung

- [x] 1.1 JUnit-XML einlesen ohne Abbruch bei gleichen Namen: alle Testfälle mit Gruppe und Ergebnis sammeln – Tests für `req~test-zuordnung~1`
- [x] 1.2 Zuordnung über Name oder `Gruppe.Name` (Gruppe ohne Variantenteile); „mehrdeutig“ mit Gruppen in Matrix (HTML, CSV) und Abnahmeprotokoll – Tests für `req~test-zuordnung~1`
- [x] 1.3 Varianten: pytest `[…]`, GoogleTest `/…` im Namen, Instanz- und Typteil in der Gruppe – Tests mit nachgebautem pytest- und GoogleTest-XML für `req~test-varianten~1`
- [x] 1.4 Konventionen (`docs/konventionen.md` und Vorlage): Abschnitt Testnamen mit erlaubten Zeichen, `Gruppe.Testname`, Varianten und Grenzen – `python -m nachweis pruefen` grün

## 2. Entwurfsgrund

- [x] 2.1 Stand behält die Pfade aus `git status --porcelain`; Konsole, Nachweismatrix, Freigabedokument und Abnahmeprotokoll nennen bis zu zehn und zählen den Rest – Tests für `req~entwurf-begruendet~1`, `python -m nachweis pruefen` grün

## 3. Beispielprojekt

- [x] 3.1 `beispiel/` anlegen: drei Anforderungen (Test, Messung, Inspektion), Code, Test, Protokolle, `nachweis.toml`, `.gitignore`, README mit dem Ablauf
- [x] 3.2 Integrationstest: Beispiel in frisches Git-Repository kopieren, Tests, `ci`, Freigabe, Tag `baseline/1.0`, Abnahme ohne Entwurf mit drei erfüllten Anforderungen – `itest` für `req~beispielprojekt~1`
- [x] 3.3 README: Abschnitt „Beispiel“ mit Verweis auf `beispiel/` – `python -m nachweis ci` grün

## 4. Release-Vorbereitung

- [x] 4.1 Changelog 1.0.0 um diese Änderung ergänzen; Datum = Tag des Releases

## Abschluss

- Im selben PR nach der Umsetzung archivieren (`openspec archive einsatzreife`), damit gültige Anforderungen auf `main` nie unbelegt sind.
