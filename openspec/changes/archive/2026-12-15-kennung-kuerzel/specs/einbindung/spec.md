## MODIFIED Requirements

### Requirement: Grundausstattung ohne Überschreiben
`req~init-grundausstattung~4`

Verbindlichkeit: MUST

Der Befehl `python -m nachweis init` legt in einem Projekt `nachweis.toml` mit der Standardlegende der Bereichskürzel, die Ordner `nachweise/` und `freigaben/`, die Konventionen mit Werkzeugversion und die OpenSpec-Regeln an, verändert keine vorhandene Datei außer veralteten Anweisungen für KI-Assistenten, nennt bei einer vorhandenen Datei nur, was darin fehlt, und nennt als nächsten Schritt `openspec init` ohne Sprachoption.

Needs: impl, utest

#### Scenario: Leeres Projekt
- **WHEN** `init` in einem Ordner ohne diese Dateien läuft
- **THEN** sind alle angelegt, und die Ausgabe nennt jede als „angelegt“

#### Scenario: Standardlegende
- **WHEN** `init` in einem Ordner ohne `nachweis.toml` läuft, mit oder ohne `--ohne-code`
- **THEN** enthält `nachweis.toml` den Abschnitt `[kuerzel]` mit den Kürzeln `FNC`, `PFM`, `INF`, `SAF`, `SEC`, `REL`, `USE`, `MNT` und `REG` und je einem Bereich, und `python -m nachweis pruefen` meldet zur Legende keinen Befund

#### Scenario: Vorhandene Datei
- **WHEN** `nachweis.toml` oder `openspec/config.yaml` schon existiert
- **THEN** bleibt die Datei unverändert, und die Ausgabe nennt sie als „vorhanden, unverändert“, auch wenn `nachweis.toml` keinen Abschnitt `[kuerzel]` hat

#### Scenario: OpenSpec-Regeln fehlen
- **WHEN** `openspec/config.yaml` existiert und eine Regel aus der Vorlage nicht enthält
- **THEN** gibt die Ausgabe die Regeln zum Übernehmen aus

#### Scenario: OpenSpec-Regeln vorhanden
- **WHEN** `openspec/config.yaml` existiert und jede Regel aus der Vorlage enthält
- **THEN** gibt die Ausgabe zu dieser Datei keinen Hinweis

#### Scenario: Vorhandene .gitignore
- **WHEN** `.gitignore` existiert und die Zeile `ausgabe/` oder `.cache/` fehlt
- **THEN** nennt die Ausgabe die fehlenden Zeilen zum Aufnehmen, und enthält die Datei beide, gibt es zu ihr keinen Hinweis

#### Scenario: Zweiter Aufruf
- **WHEN** `init` zweimal nacheinander in einem leeren Ordner läuft
- **THEN** nennt der zweite Aufruf jede Datei als „vorhanden, unverändert“ und gibt außer den nächsten Schritten keinen Hinweis

#### Scenario: Projekt ohne Software
- **WHEN** `init --ohne-code` läuft
- **THEN** nennt `nachweis.toml` als Quellen nur die Spezifikationen und keine JUnit-Dateien, und eine Beispielanforderung mit dem Kurznamen `FNC-0001` verlangt `Needs: meas`

#### Scenario: Nächster Schritt OpenSpec
- **WHEN** `init` läuft
- **THEN** nennt die Ausgabe `openspec init --tools` mit fester Version als nächsten Schritt, ohne `--language`, und begründet das mit der Sprache in `openspec/config.yaml`

### Requirement: Beispielprojekt belegt die Anleitung
`req~beispielprojekt~5`

Verbindlichkeit: MUST

Das Repository enthält ein Beispielprojekt im Format mit Zeile `Verbindlichkeit:` mit je einer Anforderung mit automatischem Test, Messung, Inspektion, begründeter Abweichung, ohne Umsetzung und zu einem Bestandteil aus einem anderen Repository, und ein Integrationstest spielt damit den Ablauf aus dem README in einem frischen Git-Repository durch, einschließlich Mutationslauf und Prüfzeugnis.

Needs: itest

#### Scenario: Inhalt des Beispiels
- **WHEN** die Spezifikation des Beispiels gelesen wird
- **THEN** enthält sie vier Anforderungen der Stufe `MUST` (Test, Messung, Inspektion, Bestandteil), eine der Stufe `SHOULD` mit Begründungsdatensatz und eine der Stufe `MAY` ohne Umsetzung

#### Scenario: Kennungen mit Kürzel
- **WHEN** die Spezifikation und `nachweis.toml` des Beispiels gelesen werden
- **THEN** enthält `nachweis.toml` die Standardlegende, und jede Anforderung trägt eine Kennung im Format `<KÜRZEL>-<NNNN>` mit einem Kürzel daraus

#### Scenario: Bestandteil
- **WHEN** das Beispiel gelesen wird
- **THEN** enthält es eine Stückliste mit dem Bestandteil und einen Inspektionsdatensatz zur Anforderung des Bestandteils, der Bericht und PDF des Prüfzeugnisses als Anhang nennt, der Bericht des Bestandteils hat die Formatversion 1, und `python -m nachweis sichte` endet für ihn mit 0

#### Scenario: Ablauf bis zur Abnahme
- **WHEN** der Integrationstest das Beispiel mit Tests, `python -m nachweis ci`, Freigabedokument, Freigabedatensatz und Tag `baseline/1.0` durchspielt
- **THEN** endet `python -m nachweis ci` mit 0, das Abnahmeprotokoll zur Baseline `baseline/1.0` trägt keinen Entwurfsvermerk und nennt vier erfüllte Anforderungen, eine begründete Abweichung und eine optionale Anforderung, und `python -m nachweis sichte` meldet für den Bericht dieses Laufs „Abnahmefähig: ja“

#### Scenario: Mutationslauf
- **WHEN** der Integrationstest im Beispiel mutmut und danach `python -m nachweis mutation` aufruft und den Vermerk committet
- **THEN** endet der Befehl mit 0, und die Matrix des nächsten Laufs von `python -m nachweis ci` nennt bei der Anforderung mit automatischem Test einen gültigen Vermerk mit der Zuordnung „gesamte Testsuite“

#### Scenario: Export
- **WHEN** der Integrationstest nach der Abnahme `python -m nachweis export` aufruft
- **THEN** endet der Befehl mit 0, und das Exportdokument enthält alle sechs Anforderungen

#### Scenario: Beispiel bleibt außerhalb der eigenen Nachweiskette
- **WHEN** die Nachweiskette dieses Repositorys geprüft wird
- **THEN** erscheinen die Kennungen des Beispiels darin nicht
