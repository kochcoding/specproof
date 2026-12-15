# Tasks

## 0. Vorbereitung

- [ ] 0.1 PR #50 ist gemergt; den Branch der Umsetzung `feat/dokumente-als-pdf` von `main` anlegen.
- [ ] 0.2 Vorschlag archivieren (`openspec archive dokumente-als-pdf`), ADR 0004 auf „angenommen“.

## 1. Gemeinsame Bausteine

- [ ] 1.1 Bausteine des Prüfzeugnisses für alle Dokumente nutzbar machen: Stile, Symbole, Kennung, Zeitpunkt,
  erste Seite, Kopf ab Seite 2, Fußzeile, Logos, Unterschriftsblock, Kästchen (ABN-0012, PRZ-0008).
- [ ] 1.2 `kopfzeile` und `fusszeile` aus `[projekt]` lesen, `interne` in `[pruefzeugnis]` prüfen; Meldungen
  von `pruefen` und Gründe von `abnahme` und `freigabe` (PRZ-0008, PRZ-0009).
- [ ] 1.3 Tests: Szenarien von ABN-0012, PRZ-0008 Revision 2, PRZ-0009 Revision 2; danach `pruefen` und `validiere` grün.

## 2. Freigabedokument

- [ ] 2.1 Freigabedokument als PDF mit Wortlaut und Unterschrift (ABN-0001, ABN-0009).
- [ ] 2.2 Teil „Änderungen gegenüber …“ aus dem bestehenden Vergleich, auch „Text geändert, Revision gleich“
  (ABN-0003, ABN-0004).
- [ ] 2.3 Befehl `aenderungen` und das Änderungsprotokoll entfernen.
- [ ] 2.4 Tests: Szenarien von ABN-0001, ABN-0003, ABN-0004 und ABN-0009 (Revision 2), die Tests mit echtem Git
  aus `test_aenderungen.py` auf das Freigabedokument umstellen; danach `pruefen` und `validiere` grün.

## 3. Abnahmeprotokoll

- [ ] 3.1 Abnahmeprotokoll als PDF (ABN-0005; ABN-0006, ABN-0007 und ABN-0008 bleiben erfüllt).
- [ ] 3.2 Tests: Szenarien von ABN-0005 Revision 3, die bestehenden Tests zu ABN-0006 bis ABN-0008 lesen die
  PDF; danach `pruefen` und `validiere` grün.

## 4. Nachweismatrix

- [ ] 4.1 Matrix als PDF im Querformat, CSV unverändert (MAT-0005, MAT-0006, MUT-0012).
- [ ] 4.2 Tests: Szenarien von MAT-0005 Revision 3 und MAT-0006 Revision 5, die bestehenden Tests der Matrix lesen
  die PDF; danach `pruefen` und `validiere` grün.

## 5. Prüfzeugnis

- [ ] 5.1 Bericht mit `aussage`, `nachweisarten`, `szenarien`; PDF zeigt sie in den Einzelheiten; Formatversion 1
  mit Vermerk (PRZ-0010).
- [ ] 5.2 Übersicht mit den Spalten Nachweis und Seite, die Seite als Verweis in der PDF (PRZ-0005).
- [ ] 5.3 Auszug mit `interne = false` in Bericht, PDF und `sichte` (PRZ-0011).
- [ ] 5.4 Befehl `export` und das Exportdokument entfernen.
- [ ] 5.5 Tests: Szenarien von PRZ-0005 Revision 4, PRZ-0010 und PRZ-0011, die Tests des Exports zum Auszug auf das Prüfzeugnis
  umstellen; danach `pruefen` und `validiere` grün.

## 6. Einbindung

- [ ] 6.1 `ci` ohne `trace.html`, Option `pruefen --html` entfernen.
- [ ] 6.2 Release-Anhang mit den PDF-Dateien, `aktion/action.yml` und Workflow (EIN-0014).
- [ ] 6.3 Werkzeugversion auf der ersten Seite jedes Dokuments (EIN-0006).
- [ ] 6.4 Tests: Szenarien von EIN-0006 Revision 2 und EIN-0014 Revision 3; danach `pruefen` und `validiere` grün.

## 7. Vorlagen, Dokumente, Beispiel

- [ ] 7.1 Vorlagen `nachweis.toml` und `nachweis-ohne-code.toml`: `kopfzeile` und `fusszeile` in `[projekt]`,
  `interne` in `[pruefzeugnis]`; Skill (Befehle, Einstellungen, Abläufe Freigabe und Abnahme).
- [ ] 7.2 Konventionen (beide Kopien gleich): Dokumente, Freigabe als PDF, neue Felder des Berichts, Auszug.
- [ ] 7.3 README: Dokumente, Befehle, Bild der Matrix, Laufzeit neu gemessen.
- [ ] 7.4 Beispiel: Anleitung mit Freigabe als PDF, ohne Schritte `aenderungen` und `export`; Integrationstest
  (EIN-0007 Revision 6); danach `pruefen` und `validiere` grün.
- [ ] 7.5 ADR 0004 mit den Folgen ergänzen.

## 8. Abschluss

- [ ] 8.1 `pytest`, `python -m nachweis pruefen` und `python -m nachweis validiere` grün bis auf die Inspektion.
- [ ] 8.2 PR mit `Closes #52`; die CI ist bis zur Inspektion rot.
- [ ] 8.3 Lukas sichtet nach design.md und legt die Inspektion zu PRZ-0006 Revision 3 im PR an.
