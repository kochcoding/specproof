# Tasks

## 1. Feldzeilen

- [ ] 1.1 Spezifikationen lesen: Zeilen `Verbindlichkeit:` und `Sichtbarkeit:` als eigene Angaben der Anforderung; ohne Zeile Stufe `MUST`; Aussage ohne Feld-, Kennungs- und Needs-Zeilen – Tests für `req~verbindlichkeit-feld~1`, `req~sichtbarkeit-feld~1`
- [ ] 1.2 Prüfung: unbekannter Wert, doppelte Zeile, Schlüsselwort in der Aussage außerhalb von Backticks – Tests für `req~verbindlichkeit-feld~1`, `req~sichtbarkeit-feld~1`, `python -m nachweis pruefen` grün

## 2. Bewertung je Stufe

- [ ] 2.1 Nachweisdatensätze: Urteil „nicht umsetzbar“ mit Pflichtfeld `begruendung` – Tests für `req~begruendung-datensatz~1`
- [ ] 2.2 Jüngster Datensatz je Anforderung und Methode, Gleichstand nach schlechtestem Urteil, übrige als Verlauf – Tests für `req~protokoll-verlauf~1`
- [ ] 2.3 Matrix: „umgesetzt“ aus Umsetzungsverweis oder anderem Beleg; Ergebnisse „begründet nicht umgesetzt“ und „optional“; Bewertung je Stufe – Tests für `req~stufe-should~1`, `req~stufe-may~1`, `req~unumsetzbar-bei-muss~1`
- [ ] 2.4 Matrix-Ausgabe: Spalten Verbindlichkeit und Verlauf hinter den bisherigen, Zusammenfassung mit allen fünf Ergebnissen – Tests für `req~matrix-ausgabe~2`

## 3. Prüfung und OpenSpec

- [ ] 3.1 Begründungen nicht an OpenFastTrace übergeben – Tests für `req~manuell-im-trace~2`
- [ ] 3.2 Lücken aus der `aspec`-Ausgabe je Anforderung bewerten; Ausnahme nur für begründete `SHOULD`/`SHOULD NOT` und `MAY` ohne Umsetzung; Ausgabe nennt sie – Tests für `req~luecke-bricht-ab~2`
- [ ] 3.3 OpenSpec mit `--json` aufrufen, nur die Warnung zu `SHALL or MUST` bei `SHOULD`, `SHOULD NOT`, `MAY` übergehen (Spezifikationen und Änderungsvorschläge); Befehl `validiere`; Test mit aufgezeichneter JSON-Ausgabe von 2.3.0 – Tests für `req~openspec-stufen~1`
- [ ] 3.4 Weitere Dateitypen lesen und als Langform mit Pfad und Zeile übergeben; `weitere_dateitypen` in `nachweis.toml` – Tests und `itest` für `req~weitere-dateitypen~1`, `python -m nachweis pruefen` grün

## 4. Dokumente

- [ ] 4.1 Lesbare Darstellung im Freigabedokument: Verbindlichkeit, Aussage, Nachweisarten in Worten, Szenarien als Tabelle – Tests für `req~lesbare-anforderung~1`
- [ ] 4.2 Abnahmeprotokoll: Abschnitt „Begründete Abweichungen“, optionale nur als Anzahl – Tests für `req~abweichungen-im-protokoll~1`
- [ ] 4.3 Befehl `export`: Deckblatt, Übersicht je Fähigkeit, Tabelle, Anhang, Druck-CSS, Matrix im selben Lauf – Tests für `req~export~1`, `req~lesbare-anforderung~1`
- [ ] 4.4 Option `--ohne-intern` – Tests für `req~export-filter~1`

## 5. Konventionen, Beispiel, Regeln

- [ ] 5.1 Konventionen (`docs/konventionen.md` und Vorlage): Feldzeilen, fünf Stufen mit Abschluss, Begründung, Sichtbarkeit, weitere Dateitypen, alte Schreibweise
- [ ] 5.2 Vorlagen von `init` und `openspec/config.yaml` (Regeln) auf das neue Format; Beispielanforderung mit `Verbindlichkeit: MUST`
- [ ] 5.3 Beispiel auf das neue Format; zusätzlich eine `SHOULD`-Anforderung mit Begründung und eine `MAY`-Anforderung ohne Umsetzung; README mit Schritt Export – `itest` für `req~beispielprojekt~2`
- [ ] 5.4 `AGENTS.md`: Schlüsselwörter englisch nur in der Zeile `Verbindlichkeit:`; vor jedem PR `python -m nachweis validiere` statt des direkten OpenSpec-Aufrufs; README entsprechend
- [ ] 5.5 Version 1.1.0 in `src/nachweis/__init__.py`, Changelog 1.1.0 – `pytest`, `python -m nachweis pruefen`, `python -m nachweis validiere` grün

## Abschluss

- Im selben PR nach der Umsetzung archivieren (`openspec archive ausbau-1-1`), damit gültige Anforderungen auf `main` nie unbelegt sind.
- Danach eigener, rein formaler Vorschlag: bestehende Anforderungen dieses Repositorys auf das neue Format, Revisionen unverändert.
