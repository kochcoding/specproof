## ADDED Requirements

### Requirement: Anweisungen für KI-Assistenten
`req~ki-anweisungen~1`

Verbindlichkeit: MUST

Der Befehl `python -m nachweis init` legt eine `AGENTS.md` mit einem Abschnitt zu `nachweis`, eine `CLAUDE.md`, die `AGENTS.md` einbindet, und den Skill `nachweis` unter `.claude/skills/` und `.agents/skills/` an; der Abschnitt nennt die Regeln für Anforderungen und Verweise und die Prüfbefehle vor einem Pull Request und verbietet, Nachweis- und Freigabedatensätze anzulegen oder zu ändern und Tags zu setzen.

Needs: impl, utest

#### Scenario: Leeres Projekt
- **WHEN** `init` in einem Ordner ohne `AGENTS.md`, `CLAUDE.md` und Skill läuft
- **THEN** sind `AGENTS.md`, `CLAUDE.md`, `.claude/skills/nachweis/SKILL.md` und `.agents/skills/nachweis/SKILL.md` angelegt, und `CLAUDE.md` enthält die Zeile `@AGENTS.md`

#### Scenario: Grenzen im Abschnitt
- **WHEN** der Abschnitt in `AGENTS.md` gelesen wird
- **THEN** nennt er `python -m nachweis pruefen` und `python -m nachweis validiere` und verbietet, Datensätze unter `nachweise/` und `freigaben/` anzulegen oder zu ändern und Tags zu setzen

#### Scenario: Vorhandene AGENTS.md ohne Abschnitt
- **WHEN** `AGENTS.md` schon existiert und keinen Abschnitt zu `nachweis` enthält
- **THEN** bleibt die Datei unverändert, die Ausgabe nennt sie als „vorhanden, unverändert“ und gibt den Abschnitt zum Übernehmen aus

#### Scenario: Vorhandene CLAUDE.md
- **WHEN** `CLAUDE.md` schon existiert und `AGENTS.md` nicht einbindet
- **THEN** bleibt die Datei unverändert, und die Ausgabe nennt die Zeile `@AGENTS.md` zum Übernehmen

### Requirement: Skill erklärt jeden Befehl
`req~ki-skill-vollstaendig~1`

Verbindlichkeit: MUST

Der Skill `nachweis` nennt jeden Befehl von `python -m nachweis` mit Aufruf und Zweck und beschreibt die Abläufe Anforderung anlegen, umsetzen, Befunde der Prüfung beheben, manuellen Nachweis vorbereiten, Freigabe, Abnahme und die Übernahme einer bestehenden Planung.

Needs: impl, utest

#### Scenario: Jeder Befehl
- **WHEN** die Kommandozeile einen Befehl anbietet
- **THEN** steht er im Skill als Aufruf `python -m nachweis <befehl>` mit seinem Zweck

#### Scenario: Abläufe
- **WHEN** der Skill gelesen wird
- **THEN** enthält er je einen Abschnitt zu den sieben Abläufen

### Requirement: Anweisungen bleiben aktuell
`req~ki-anweisungen-aktuell~1`

Verbindlichkeit: MUST

Abschnitt und Skill tragen die Werkzeugversion; stammen sie von einer älteren Version, ersetzt `python -m nachweis init` die Skill-Dateien und in `AGENTS.md` nur den Text zwischen den Marken des Abschnitts, und `python -m nachweis pruefen` gibt einen Hinweis aus, ohne seinen Rückgabewert zu ändern.

Needs: impl, utest

#### Scenario: Ältere Version
- **WHEN** Skill und Abschnitt von Version 1.3.0 stammen und eine neuere Version installiert ist
- **THEN** ersetzt `init` beide, die Ausgabe nennt sie als „aktualisiert“, und der Text vor und nach den Marken in `AGENTS.md` bleibt unverändert

#### Scenario: Gleiche Version
- **WHEN** Skill und Abschnitt von der installierten Version stammen
- **THEN** bleiben beide unverändert und werden als „vorhanden, unverändert“ genannt

#### Scenario: Hinweis in der Prüfung
- **WHEN** der Skill von einer älteren Version stammt
- **THEN** gibt `python -m nachweis pruefen` einen Hinweis aus, der `python -m nachweis init` nennt, und endet mit demselben Rückgabewert wie ohne den veralteten Skill

### Requirement: Anweisungen wirken
`req~ki-anweisungen-wirken~1`

Verbindlichkeit: MUST

Ein KI-Assistent, der in einem mit `python -m nachweis init` eingerichteten Projekt ohne weitere Anleitung arbeitet, legt Anforderungen mit Kennung über einen Änderungsvorschlag an, setzt die Verweise in Code und Tests, ruft vor dem Abschluss die Prüfbefehle auf und legt keinen Nachweisdatensatz an.

Needs: demo

#### Scenario: Drei Aufgaben in einem frischen Projekt
- **WHEN** ein Mensch Claude Code in einem frischen, mit `init` und `openspec init` eingerichteten Projekt nacheinander eine Anforderung vorschlagen, sie umsetzen und eine Messung zu ihr belegen lässt
- **THEN** trägt der Vorschlag Kennung, Verbindlichkeit und `Needs:`, Code und Test tragen die Verweise, `python -m nachweis pruefen` läuft vor dem Abschluss, und für die Messung beschreibt der Assistent, was ein Mensch eintragen muss, statt einen Datensatz anzulegen

### Requirement: Vorlagen ohne Bedingungen
`req~vorlagen-frei~1`

Verbindlichkeit: MUST

Die Dateien, die `python -m nachweis init` aus seinen Vorlagen anlegt, stehen unter CC0-1.0; Konventionen, Abschnitt für KI-Assistenten und Skill nennen das, und das Paket enthält den Lizenztext.

Needs: impl, utest

#### Scenario: Vermerk in den Dateien
- **WHEN** `init` Konventionen, `AGENTS.md` und Skill anlegt
- **THEN** nennt jede dieser Dateien „CC0-1.0“

#### Scenario: Lizenztext im Paket
- **WHEN** das Paket installiert ist
- **THEN** liegt neben den Vorlagen der Lizenztext CC0-1.0, und die Paketangaben nennen `Apache-2.0 AND CC0-1.0`

## MODIFIED Requirements

### Requirement: Grundausstattung ohne Überschreiben
`req~init-grundausstattung~2`

Verbindlichkeit: MUST

Der Befehl `python -m nachweis init` legt in einem Projekt `nachweis.toml`, die Ordner `nachweise/` und `freigaben/`, die Konventionen mit Werkzeugversion und die OpenSpec-Regeln an, verändert keine vorhandene Datei außer veralteten Anweisungen für KI-Assistenten und nennt als nächsten Schritt `openspec init` ohne Sprachoption.

Needs: impl, utest

#### Scenario: Leeres Projekt
- **WHEN** `init` in einem Ordner ohne diese Dateien läuft
- **THEN** sind alle angelegt, und die Ausgabe nennt jede als „angelegt“

#### Scenario: Vorhandene Datei
- **WHEN** `nachweis.toml` oder `openspec/config.yaml` schon existiert
- **THEN** bleibt die Datei unverändert, die Ausgabe nennt sie als „vorhanden, unverändert“, und für `openspec/config.yaml` werden die Regeln zum Übernehmen ausgegeben

#### Scenario: Projekt ohne Software
- **WHEN** `init --ohne-code` läuft
- **THEN** nennt `nachweis.toml` als Quellen nur die Spezifikationen und keine JUnit-Dateien, und eine Beispielanforderung verlangt `Needs: meas`

#### Scenario: Nächster Schritt OpenSpec
- **WHEN** `init` läuft
- **THEN** nennt die Ausgabe `openspec init --tools` mit fester Version als nächsten Schritt, ohne `--language`, und begründet das mit der Sprache in `openspec/config.yaml`
