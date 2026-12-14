## MODIFIED Requirements

### Requirement: Grundausstattung ohne Überschreiben
`req~init-grundausstattung~3`

Verbindlichkeit: MUST

Der Befehl `python -m nachweis init` legt in einem Projekt `nachweis.toml`, die Ordner `nachweise/` und `freigaben/`, die Konventionen mit Werkzeugversion und die OpenSpec-Regeln an, verändert keine vorhandene Datei außer veralteten Anweisungen für KI-Assistenten, nennt bei einer vorhandenen Datei nur, was darin fehlt, und nennt als nächsten Schritt `openspec init` ohne Sprachoption.

Needs: impl, utest

#### Scenario: Leeres Projekt
- **WHEN** `init` in einem Ordner ohne diese Dateien läuft
- **THEN** sind alle angelegt, und die Ausgabe nennt jede als „angelegt“

#### Scenario: Vorhandene Datei
- **WHEN** `nachweis.toml` oder `openspec/config.yaml` schon existiert
- **THEN** bleibt die Datei unverändert, und die Ausgabe nennt sie als „vorhanden, unverändert“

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
- **THEN** nennt `nachweis.toml` als Quellen nur die Spezifikationen und keine JUnit-Dateien, und eine Beispielanforderung verlangt `Needs: meas`

#### Scenario: Nächster Schritt OpenSpec
- **WHEN** `init` läuft
- **THEN** nennt die Ausgabe `openspec init --tools` mit fester Version als nächsten Schritt, ohne `--language`, und begründet das mit der Sprache in `openspec/config.yaml`
