# Proposal

## Why

In einem Projekt mit `nachweis` arbeiten KI-Assistenten wie Claude Code mit, oft den größten Teil des Codes. Heute
erfahren sie die Regeln nur in den OpenSpec-Schritten: Beim Schreiben eines Vorschlags gibt OpenSpec die Regeln aus
`openspec/config.yaml` mit, beim Umsetzen nur die Aufgaben. Geprüft am 2026-12-07 in einem frisch eingerichteten
Projekt (OpenSpec 2.3.0, `nachweis` 1.2.1):

- **Außerhalb der OpenSpec-Schritte weiß der Assistent nichts von `nachweis`.** Weder `openspec init` noch
  `nachweis init` legen `AGENTS.md` oder `CLAUDE.md` an. Bei „behebe den Fehler“ oder „benenne den Test um“ fehlt
  jeder Hinweis auf Verweise, Revisionen und die Prüfung vor dem Pull Request.
- **Nichts verbietet, Nachweise zu erfinden.** Ein Assistent kann unter `nachweise/` einen Datensatz mit Prüfer
  und Urteil „bestanden“ anlegen, für eine Inspektion, die kein Mensch gemacht hat. Das Format ist leicht
  nachzuahmen. Im Abnahmeprotokoll stünde dann ein gefälschter Nachweis.
- **Die empfohlene Reihenfolge ist die schlechtere.** Die README sagt „erst `openspec init`, dann
  `nachweis init`“. Dann gibt es `openspec/config.yaml` schon, `init` lässt sie unverändert, und die Regeln müssen
  von Hand übernommen werden. Umgekehrt passt alles; `openspec init --language` bricht dann allerdings ab, weil die
  Datei schon existiert.

Dazu soll das Werkzeug veröffentlicht werden. Vorher klären wir, unter welchen Bedingungen die Dateien stehen, die
`init` in fremde Projekte schreibt, und testen, was die README verspricht: Windows, Linux und macOS mit Python ab
3.11. Die CI testet bisher nur Linux mit Python 3.12.

## What Changes

- **Anweisungen für KI-Assistenten:** `init` legt an, was fehlt:
  - eine `AGENTS.md` mit einem Abschnitt zu `nachweis` zwischen eigenen Marken;
  - eine `CLAUDE.md`, die `AGENTS.md` einbindet;
  - den Skill `nachweis` unter `.claude/skills/nachweis/` und `.agents/skills/nachweis/`, wie OpenSpec seine Skills
    ablegt.

  Der Abschnitt nennt die Regeln für Anforderungen und Verweise, die Prüfbefehle vor einem Pull Request und die
  Grenzen: Nachweis- und Freigabedatensätze legt nur ein Mensch an, Tags setzt nur ein Mensch. Gibt es `AGENTS.md`
  oder `CLAUDE.md` schon, bleiben sie unverändert, und die Ausgabe nennt, was zu übernehmen ist.
- **Skill vollständig:** Der Skill erklärt jeden Befehl und die Abläufe von der Anforderung bis zur Abnahme, dazu
  die Übernahme einer bestehenden Planung. Ein Test stellt sicher, dass jeder Befehl der Kommandozeile im Skill
  steht.
- **Anweisungen bleiben aktuell:** Abschnitt und Skill tragen die Werkzeugversion. `init` ersetzt sie, wenn sie
  von einer älteren Version stammen, im Abschnitt nur zwischen den Marken. `pruefen` gibt dann einen Hinweis.
- **Wirkung nachgewiesen:** Ein Mensch demonstriert in einem frischen Projekt, dass Claude Code nach den
  Anweisungen arbeitet, und legt den Datensatz dazu an.
- **Vorlagen ohne Bedingungen:** Was `init` aus seinen Vorlagen anlegt, steht unter CC0-1.0. Das Werkzeug bleibt
  Apache-2.0. Ein Kunde muss beim Weitergeben seines Projekts also keinen Lizenztext mitliefern, nur weil die
  Konventionen darin liegen.
- **Reihenfolge:** erst `nachweis init`, dann `openspec init --tools <assistent>` ohne `--language`. So steht es in
  README, Konventionen und der Ausgabe von `init`.
- **CI auf drei Systemen:** Tests unter Linux, Windows und macOS mit Python 3.11 und 3.13; der Nachweis selbst
  läuft wie bisher einmal unter Linux.
- **Messung:** einmal ein künstliches Projekt mit 500 Anforderungen durch `python -m nachweis ci`. Die Laufzeit
  steht im Pull Request und in der README.
- **Version 1.3.0.**

Bewusst nicht:

- **Eigene Slash-Befehle oder ein Skill je Befehl.** Ein Skill, den der Assistent bei Bedarf lädt, deckt alles ab
  und kostet sonst keinen Kontext.
- **`AGENTS.md` ohne Marken ergänzen.** Eine vorhandene Datei ohne unseren Abschnitt bleibt unverändert; der
  Abschnitt wird ausgegeben. Nur was zwischen unseren Marken steht, gehört dem Werkzeug.
- **Weitergabe ohne GitHub-Zugang** (ZIP, CI ohne Baustein). Das Repository wird nach diesem Release öffentlich;
  Installation und Baustein funktionieren dann überall.
- **Veröffentlichung auf PyPI.** Sie braucht ein eigenes Konto und kommt als eigener Schritt beim Veröffentlichen.
- **Anforderungen über mehrere Repositorys.** Ein Bestandteil aus einem anderen Repository wird wie ein Zulieferteil
  mit Integrationstests nachgewiesen.

## Capabilities

### New Capabilities

Keine.

### Modified Capabilities

- `einbindung`:
  - neu `ki-anweisungen`, `ki-skill-vollstaendig`, `ki-anweisungen-aktuell`, `ki-anweisungen-wirken` und
    `vorlagen-frei`;
  - Revision 2 von `init-grundausstattung`: Ausnahme für veraltete Anweisungen und der nächste Schritt
    `openspec init` ohne `--language`.

## Impact

- **Code:** `grundausstattung.py` mit neuen Vorlagen für Abschnitt und Skill, Versionsvergleich und Ersetzen
  zwischen Marken; ein Hinweis in `pruefen`. Die Verweise auf `init-grundausstattung` steigen auf Revision 2.
- **Paket:** Lizenztext CC0-1.0 bei den Vorlagen; `pyproject.toml` nennt `Apache-2.0 AND CC0-1.0`.
- **CI:** Testmatrix aus drei Systemen und zwei Python-Versionen. Solange das Repository privat ist, zählen
  Minuten unter macOS zehnfach; nach der Veröffentlichung sind sie frei.
- **Dokumente:** README (KI-Assistenten, Reihenfolge, Lizenz, erprobte Größe), Konventionen mit neuem Abschnitt
  zu KI-Assistenten, Changelog 1.3.0.
- **Nachweis durch einen Menschen:** Die Umsetzung braucht vor dem Merge den Demonstrationsdatensatz zu
  `ki-anweisungen-wirken`. Den legt Lukas an, nicht der Assistent.
- **Folge:** Danach ein eigener PR mit `SECURITY.md` und `CONTRIBUTING.md`, dann Veröffentlichung und Sperren für
  Issues und Pull Requests von außen.
