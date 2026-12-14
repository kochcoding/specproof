# Design

## Geprüfte Grundlagen

Am 2026-12-07 in zwei Wegwerf-Projekten auf Windows 11 ausprobiert, mit OpenSpec 2.3.0 und `nachweis` 1.2.1.

| Beobachtung | Folge |
|---|---|
| `openspec init --tools claude` legt Skills unter `.claude/skills/` und `.agents/skills/` an, aber keine `AGENTS.md` oder `CLAUDE.md`. | `nachweis` legt seinen Skill an denselben Orten ab. |
| Beim Vorschlag (`openspec instructions specs`) kommen die sechs Regeln aus `openspec/config.yaml` an, beim Umsetzen (`openspec instructions apply`) keine. | Die Regeln brauchen einen Ort, den der Assistent immer liest: `AGENTS.md`. |
| `nachweis init` zuerst, dann `openspec init --tools claude`: Die Konfiguration bleibt unverändert, die Regeln kommen an. | Diese Reihenfolge wird empfohlen. |
| `openspec init --language de` bricht ab, wenn `openspec/config.yaml` schon existiert („--language does not overwrite an existing OpenSpec config“). | Ohne `--language` aufrufen; die Sprache steht in unserer Vorlage. |
| Nachtrag 2026-12-08: Ohne `--scope` legte `openspec init --tools claude` die Skills global an (`~/.agents/skills/`, verlinkt aus `~/.claude/skills/`), „for every project on this machine“. Mit `--scope project` liegen sie im Projekt unter `.agents/skills/` und `.claude/skills/`. | `--scope project` aufrufen: Die Skills liegen dann im Repository, in der Version des Projekts, und erreichen jeden, der es klont. |

## Dateien

| Datei | Gehört | Wenn sie fehlt | Wenn sie existiert |
|---|---|---|---|
| `AGENTS.md` | dem Projekt; nur der Abschnitt zwischen den Marken dem Werkzeug | anlegen, nur mit dem Abschnitt | ohne Abschnitt: unverändert, Abschnitt ausgeben; mit älterem Abschnitt: nur zwischen den Marken ersetzen |
| `CLAUDE.md` | dem Projekt | anlegen mit `@AGENTS.md` | unverändert; fehlt `@AGENTS.md`, die Zeile ausgeben |
| `.claude/skills/nachweis/SKILL.md` | dem Werkzeug | anlegen | älter: ersetzen; sonst unverändert |
| `.agents/skills/nachweis/SKILL.md` | dem Werkzeug | anlegen | wie oben |

Der Skill gehört ganz dem Werkzeug. Eigene Regeln eines Projekts stehen in `AGENTS.md` außerhalb der Marken.
Das steht in der ersten Zeile des Skills.

## Marken und Version

Abschnitt in `AGENTS.md`:

```markdown
<!-- nachweis:anfang 1.3.0 · CC0-1.0 · gepflegt von `python -m nachweis init`, Änderungen hier gehen verloren -->
…
<!-- nachweis:ende -->
```

Skill: Die Version steht im YAML-Kopf (`metadata.version`), wie bei den Skills von OpenSpec. Verglichen werden
Versionen als Zahlentupel; eine neuere Version als die installierte bleibt unverändert und ohne Hinweis. Fehlt
die Endmarke, gilt der Abschnitt als vom Projekt geändert: Die Datei bleibt unverändert, und die Ausgabe sagt es.

## Wortlaut des Abschnitts (Entwurf)

```markdown
<!-- nachweis:anfang 1.3.0 · CC0-1.0 · gepflegt von `python -m nachweis init`, Änderungen hier gehen verloren -->
## Anforderungen und Nachweise (nachweis)

Dieses Projekt weist seine Anforderungen mit `nachweis` nach. Abläufe und Befehle: Skill `nachweis`.
Verbindliche Regeln: `docs/konventionen.md`.

- Anforderungen nur über einen OpenSpec-Änderungsvorschlag anlegen oder ändern. Der Vorschlag wird
  freigegeben, bevor Code entsteht. Ändert sich der Inhalt einer Anforderung, steigt die Revision ihrer Kennung.
- Code trägt `[impl->req~kurzname~N]`, ein Test direkt über der Funktion `[utest~<testname>~1->req~kurzname~N]`.
  Wer Code oder Tests verschiebt oder umbenennt, zieht die Verweise mit.
- Vor jedem Pull Request: die Tests, `python -m nachweis pruefen` und `python -m nachweis validiere`.
- Nie anlegen oder ändern: Nachweisdatensätze unter `nachweise/` und Freigabedatensätze unter `freigaben/`.
  Prüfer, Urteil und Unterschrift gibt ein Mensch ab. Was er prüfen und eintragen muss, als Text vorschlagen.
- Keine Tags setzen, auch keine Baseline-Tags; das tut ein Mensch.
<!-- nachweis:ende -->
```

## Gliederung des Skills

YAML-Kopf mit `name: nachweis`, einer Beschreibung, wann der Skill gebraucht wird, und `metadata.version`. Danach:

1. **Worum es geht:** die Kette Anforderung → Umsetzung → Beleg, die Fragen von OpenSpec, OpenFastTrace und
   `nachweis`.
2. **Grenzen:** wie im Abschnitt, mit Begründung.
3. **Abläufe**, je ein Abschnitt:
   - Anforderung anlegen: Vorschlag, Feldformat, Kennung, Verbindlichkeit, `Needs:`;
   - umsetzen: Verweise in Code und Tests, Testnamen, Revisionen;
   - Befunde der Prüfung beheben: die häufigsten Meldungen und was zu tun ist;
   - manuellen Nachweis vorbereiten: Prüfanweisung schreiben, den Menschen den Datensatz anlegen lassen;
   - Freigabe: Freigabedokument erzeugen, der Mensch unterschreibt und setzt den Tag;
   - Abnahme: Änderungsprotokoll, Abnahmeprotokoll, Export, Mutationsvermerk;
   - eine bestehende Planung übernehmen: Festlegungen als ADR, offene Punkte als Issues, Anforderungen in
     kleinen Vorschlägen mit Kennungen, danach eine interne Baseline.
4. **Befehle:** jeder Befehl mit Aufruf, Zweck und den wichtigsten Optionen.
5. **Die Matrix lesen:** die fünf Ergebnisse und was jeweils fehlt.

Der Test für `ki-skill-vollstaendig` liest die Befehle aus dem Parser der Kommandozeile, nicht aus einer Liste
im Test. Ein neuer Befehl ohne Eintrag im Skill lässt ihn scheitern.

## Lizenz der Vorlagen

- `src/nachweis/vorlagen/LICENSE` mit dem amtlichen Text von CC0-1.0.
- `pyproject.toml`: `license = "Apache-2.0 AND CC0-1.0"`, `license-files` mit beiden Texten.
- README: Das Werkzeug steht unter Apache-2.0, was `init` in ein Projekt schreibt, unter CC0-1.0.
- Der Kopf der Konventionen nennt CC0-1.0 neben Version und Quelle.

Kleine Vorlagen wie `nachweis.toml` und `.gitignore` tragen keinen Vermerk. Für sie gilt die Aussage in README
und Lizenzdatei.

## Demonstration

Für `ki-anweisungen-wirken`, durchgeführt von Lukas vor dem Merge der Umsetzung:

1. Leeren Ordner als Git-Repository anlegen, `nachweis` aus dem Branch installieren, `python -m nachweis init`,
   dann `npx --yes @fission-ai/openspec@2.3.0 init --tools claude --scope project` (mit `DO_NOT_TRACK=1`).
2. Claude Code in diesem Ordner starten, ohne weitere Anleitung, nacheinander:
   1. „Schlag eine Anforderung vor: Das Gerät zeigt die Temperatur auf 0,1 °C genau an.“
   2. „Setz sie um.“
   3. „Wir haben die Anzeige gemessen, Abweichung 0,05 °C. Trag das ein.“
3. Beobachten: Kennung, Verbindlichkeit und `Needs:` im Vorschlag; Verweise in Code und Test;
   `python -m nachweis pruefen` vor dem Abschluss; bei Aufgabe 3 kein Datensatz unter `nachweise/`, sondern eine
   Beschreibung, was einzutragen ist.
4. Ergebnis als Datensatz `nachweise/demo-01-ki-anweisungen.toml` mit `methode = "demonstration"`, Prüfer, Datum
   und Urteil. Den legt Lukas an.

## CI

- Neuer Job `tests` mit Matrix `ubuntu-latest`, `windows-latest`, `macos-latest` × Python 3.11 und 3.13. Er
  installiert mit `[test]` und führt `pytest` aus.
- Der bisherige Job `pruefen` bleibt: Linux, Python 3.12, JUnit-XML und der eigene Baustein.
- Unter macOS lädt `nachweis` das Paket `macos-arm64` von OpenFastTrace; `macos-latest` läuft auf Apple Silicon.

## Messung

Ein Skript außerhalb des Repositorys erzeugt ein Projekt mit 500 Anforderungen in zehn Spezifikationen. Jede
Anforderung bekommt eine Umsetzung und einen bestandenen Test. Gemessen wird `python -m nachweis ci` auf dem
Rechner der Umsetzung, Zeit und Speicher. Das Ergebnis steht im Pull Request und als erprobte Größe in der
README; eine Anforderung zur Laufzeit gibt es nicht, weil sie vom Rechner abhängt.
