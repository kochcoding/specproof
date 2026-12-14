# einbindung Specification

## Purpose

Die Einbindung macht das Werkzeug in anderen Projekten nutzbar: ein fester Ablauf für jede CI, ein
Baustein für GitHub, eine Grundausstattung für neue Projekte. Sie sorgt dafür, dass manuelle Nachweise
auch in der Prüfung als Beleg zählen.

## Requirements

### Requirement: Manuelle Nachweise zählen in der Prüfung
`req~manuell-im-trace~2`

Verbindlichkeit: MUST

Die Prüfung übergibt jeden manuellen Nachweisdatensatz mit dem Urteil „bestanden“ oder „nicht bestanden“, der die aktuelle Revision einer Anforderung nennt, OpenFastTrace als Beleg seiner Nachweisart; Datensätze zu älteren Revisionen und Datensätze mit dem Urteil „nicht umsetzbar“ übergibt sie nicht.

Needs: impl, utest, itest

#### Scenario: Anforderung nur mit Messprotokoll
- **WHEN** eine Anforderung `Needs: meas` verlangt und ein Datensatz mit Methode „messung“ ihre aktuelle Revision nennt
- **THEN** meldet die Prüfung für diese Anforderung keine Lücke

#### Scenario: Revisionssprung ohne neues Protokoll
- **WHEN** die Anforderung auf Revision 2 steigt und nur ein Datensatz zu Revision 1 vorliegt
- **THEN** meldet die Prüfung die Anforderung als unbelegt

#### Scenario: Altes Protokoll bleibt liegen
- **WHEN** neben dem Datensatz zur aktuellen Revision einer zu einer älteren Revision liegt
- **THEN** meldet die Prüfung deswegen keinen Befund

#### Scenario: Begründung ist kein Beleg für OpenFastTrace
- **WHEN** ein Datensatz mit dem Urteil „nicht umsetzbar“ die aktuelle Revision einer Anforderung nennt
- **THEN** erscheint er nicht unter den Belegen, die OpenFastTrace übergeben werden

### Requirement: Ein Ablauf für jede CI
`req~ci-ablauf~1`

Verbindlichkeit: MUST

Der Befehl `python -m nachweis ci` validiert nacheinander die OpenSpec-Spezifikationen mit fester Version und abgeschalteter Nutzungsdatenübermittlung, prüft die Nachweiskette und schreibt Abnahmeprotokoll und Nachweismatrix; er führt alle Schritte auch nach einem Fehlschlag aus und endet mit einem Rückgabewert ungleich 0, wenn ein Schritt fehlschlägt.

Needs: impl, utest

#### Scenario: Alles in Ordnung
- **WHEN** Validierung und Prüfung bestehen und jede Anforderung erfüllt ist
- **THEN** endet der Befehl mit 0 und Abnahmeprotokoll und Matrix liegen im Ausgabeordner

#### Scenario: Prüfung schlägt fehl
- **WHEN** die Prüfung eine Lücke meldet
- **THEN** werden Abnahmeprotokoll und Matrix trotzdem geschrieben, und der Befehl endet mit einem Wert ungleich 0

#### Scenario: Keine Nutzungsdaten
- **WHEN** der Befehl OpenSpec aufruft
- **THEN** sind in dessen Umgebung `DO_NOT_TRACK=1` und `OPENSPEC_TELEMETRY=0` gesetzt

### Requirement: Flacher Klon wird abgelehnt
`req~flacher-checkout~1`

Verbindlichkeit: MUST

Der Befehl `python -m nachweis ci` bricht mit Rückgabewert 2 und einer Meldung ab, die Grund und Abhilfe nennt, wenn das Repository ohne vollständige Historie geklont ist.

Needs: impl, utest

#### Scenario: CI klont nur den letzten Commit
- **WHEN** das Repository flach geklont ist
- **THEN** bricht der Befehl ab, bevor er etwas prüft, und die Meldung nennt `fetch-depth: 0`

### Requirement: GitHub-Baustein in fester Version
`req~ci-baustein~1`

Verbindlichkeit: MUST

Der GitHub-Baustein installiert das Werkzeug in genau der Version, in der er eingebunden ist, führt `python -m nachweis ci` aus und legt die erzeugten Dokumente als Artefakt ab, auch wenn ein Schritt fehlschlägt.

Needs: impl, utest

#### Scenario: Eingebunden mit Versionsangabe
- **WHEN** ein Projekt den Baustein mit `@v1.0.0` einbindet
- **THEN** installiert der Baustein das Werkzeug aus seinem eigenen Ordner in dieser Version

#### Scenario: Fehlschlag
- **WHEN** `python -m nachweis ci` fehlschlägt
- **THEN** liegen die Dokumente trotzdem als Artefakt am CI-Lauf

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

### Requirement: Dokumente nennen die Werkzeugversion
`req~werkzeugversion-im-dokument~1`

Verbindlichkeit: MUST

Nachweismatrix, Freigabedokument, Änderungsprotokoll und Abnahmeprotokoll nennen die Version des Werkzeugs, mit der sie erzeugt wurden.

Needs: impl, utest

#### Scenario: Version im Kopf
- **WHEN** eines der vier Dokumente erzeugt wird
- **THEN** steht im Kopf „erzeugt mit nachweis“ und die Version aus dem Paket

### Requirement: Beispielprojekt belegt die Anleitung
`req~beispielprojekt~3`

Verbindlichkeit: MUST

Das Repository enthält ein Beispielprojekt im Format mit Zeile `Verbindlichkeit:` mit je einer Anforderung mit automatischem Test, Messung, Inspektion, begründeter Abweichung und ohne Umsetzung, und ein Integrationstest spielt damit den Ablauf aus dem README in einem frischen Git-Repository durch, einschließlich eines Mutationslaufs mit mutmut.

Needs: itest

#### Scenario: Inhalt des Beispiels
- **WHEN** die Spezifikation des Beispiels gelesen wird
- **THEN** enthält sie drei Anforderungen der Stufe `MUST` (Test, Messung, Inspektion), eine der Stufe `SHOULD` mit Begründungsdatensatz und eine der Stufe `MAY` ohne Umsetzung

#### Scenario: Ablauf bis zur Abnahme
- **WHEN** der Integrationstest das Beispiel mit Tests, `python -m nachweis ci`, Freigabedokument, Freigabedatensatz und Tag `baseline/1.0` durchspielt
- **THEN** endet `python -m nachweis ci` mit 0, und das Abnahmeprotokoll zur Baseline `baseline/1.0` trägt keinen Entwurfsvermerk und nennt drei erfüllte Anforderungen, eine begründete Abweichung und eine optionale Anforderung

#### Scenario: Mutationslauf
- **WHEN** der Integrationstest im Beispiel mutmut und danach `python -m nachweis mutation` aufruft und den Vermerk committet
- **THEN** endet der Befehl mit 0, und die Matrix des nächsten Laufs von `python -m nachweis ci` nennt bei der Anforderung mit automatischem Test einen gültigen Vermerk mit der Zuordnung „gesamte Testsuite“

#### Scenario: Export
- **WHEN** der Integrationstest nach der Abnahme `python -m nachweis export` aufruft
- **THEN** endet der Befehl mit 0, und das Exportdokument enthält alle fünf Anforderungen

#### Scenario: Beispiel bleibt außerhalb der eigenen Nachweiskette
- **WHEN** die Nachweiskette dieses Repositorys geprüft wird
- **THEN** erscheinen die Kennungen des Beispiels darin nicht

### Requirement: OpenSpec-Validierung kennt die Stufen
`req~openspec-stufen~1`

Verbindlichkeit: MUST

Die Validierung in `python -m nachweis ci` und im Befehl `python -m nachweis validiere` ruft OpenSpec in fester Version, im strengen Modus und ohne Nutzungsdatenübermittlung auf und übergeht nur die Warnung, dass eine Anforderung kein `SHALL` oder `MUST` enthält, und diese nur bei Anforderungen der Stufen `SHOULD`, `SHOULD NOT` und `MAY`; jeder andere Befund lässt die Validierung mit einem Rückgabewert ungleich 0 scheitern.

Needs: impl, utest

#### Scenario: Sollte-Anforderung
- **WHEN** eine Spezifikation eine Anforderung mit `Verbindlichkeit: SHOULD` enthält und sonst keinen Befund hat
- **THEN** endet `python -m nachweis validiere` mit 0

#### Scenario: Anforderung ohne Stufe und ohne Schlüsselwort
- **WHEN** eine Anforderung weder eine Zeile `Verbindlichkeit:` noch `SHALL` oder `MUST` enthält
- **THEN** endet die Validierung mit einem Wert ungleich 0 und gibt die Warnung von OpenSpec aus

#### Scenario: Anderer Befund
- **WHEN** OpenSpec einen anderen Befund meldet, etwa einen zu kurzen Abschnitt `## Purpose`
- **THEN** endet die Validierung mit einem Wert ungleich 0 und gibt den Befund aus

#### Scenario: Änderungsvorschlag
- **WHEN** ein Änderungsvorschlag eine Anforderung der Stufe `MAY` hinzufügt
- **THEN** übergeht die Validierung die Warnung zu dieser Anforderung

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
