# Design

## Geprüfte Grundlagen

Am 2026-12-06 auf einem Windows-11-Rechner selbst ausprobiert. Mull lief in einem Docker-Container mit
Ubuntu 24.04 und clang 18. Alle Angaben ohne Quellenvermerk sind dort beobachtet.

| | mutmut (Python) | StrykerJS (JS/TS) | Mull (C/C++) |
|---|---|---|---|
| Version | 3.10.0 | core und vitest-runner 10.1.1, vitest 5.1.2, Node 22 | 0.39.1 mit LLVM 18 |
| Plattform | Windows nativ ab 3.9.0 (ein Prozess je Mutant), Linux, macOS | Windows, Linux, macOS | nur Linux und macOS, nur clang (LLVM 16–23); unter Windows über Docker oder WSL |
| Mutiert | in der Kopie `mutants/` | in der Kopie `.stryker-tmp/sandbox-*` | im Testprogramm (Compiler-Plugin), Quelle unberührt |
| Offenes Format | nein (Issue 272 „not planned“) | ja, Schemaversion 1.0 | ja, Reporter `Elements`, Schemaversion 1.7, gültig gegen das Schema |
| Welcher Test erkennt | nein; nur „Tests, die die Funktion aufrufen“ | `killedBy` mit Test-IDs, vollständig nur mit `disableBail: true` | nein; ein Ergebnis je Testprogramm |
| Welche Tests erreichen | Funktion → Tests | `coveredBy`, je Test | nein |
| Quelltext im Bericht | nein | ja (`source` je Datei) | ja (`source` je Datei) |
| Pfade | relativ | relativ zu `projectRoot` | absolut (im Container `/work/...`) |

## Entscheidungen

### Ein Eingabeformat

Intern gilt das Modell des offenen Formats: je Mutant Datei, Ort, `mutatorName`, `replacement`, Status und,
falls vorhanden, `killedBy` und `coveredBy`. Angenommen wird jede Schemaversion 1.x.

mutmut wird in dieses Modell übersetzt, aus seinem Arbeitsordner:

- `mutants/<datei>.py.meta`: `exit_code_by_key` und `source_span_by_key`.
- `mutants/mutmut-stats.json`: Tests je Funktion.

Diese Dateien sind keine dokumentierte Schnittstelle. Deshalb ist der Leser an mutmut 3.10 gebunden. Bei
fremdem Aufbau bricht er ab und nennt die Version, statt zu raten.

Statusübersetzung aus dem Exit-Code (mutmut `stats.py`):

| mutmut | Exit-Code | Status |
|---|---|---|
| killed | 1, 3 | `Killed` |
| survived | 0 | `Survived` |
| no tests | 5, 33 | `NoCoverage` |
| timeout | 24, 36, 255 | `Timeout` |
| caught by type check | 37 | `CompileError` (zählt nicht) |
| skipped | 34 | `Ignored` (zählt nicht) |
| segfault | -9, -11 | `RuntimeError` (zählt nicht) |
| alle anderen (suspicious) | – | `RuntimeError` (zählt nicht) |
| not checked | ohne Eintrag | `Pending` (Bericht unvollständig) |

Die Beschreibung der Änderung entsteht aus dem Vergleich der Originalfunktion mit der Mutante. mutmut legt beide
in der mutierten Kopie nebeneinander ab. Übernommen wird nur die erste geänderte Zeile vorher und nachher, gekürzt
auf 120 Zeichen.

### Wer die Werkzeuge startet

Das Projekt startet die Werkzeuge, `nachweis` liest nur, wie bei JUnit. Die Werkzeuge brauchen je Sprache eine
eigene Umgebung (Node, ein clang-Build in Docker). Ein Startbefehl in `nachweis` müsste das alles nachbauen und
würde trotzdem nicht jede Umgebung treffen. Der übliche Ablauf ist ein nächtlicher Job:

1. die Werkzeuge laufen lassen,
2. `python -m nachweis mutation` aufrufen,
3. `nachweise/mutation.json` committen.

### Zuordnung zu Tests

- **Vollständig** heißt: Der Bericht nennt zu jedem erkannten Mutanten alle erkennenden Tests. Das ist nur bei
  StrykerJS mit `disableBail: true` der Fall; die Einstellung steht im Bericht unter `config`.
  - Ohne `disableBail` nennt StrykerJS nur den ersten erkennenden Test. Dann wäre „von den Tests der Anforderung
    nicht erkannt“ möglicherweise falsch, deshalb gilt dort die gesamte Testsuite.
- **Test-IDs:** Die IDs in `killedBy` und `coveredBy` sind laufende Nummern und ändern sich zwischen Läufen.
  Aufgelöst wird über `testFiles` zu Datei und Name. Die Datei ist die Gruppe, der Name der Testname; zugeordnet
  wird nach denselben Regeln wie bei JUnit.
  - Bei vitest ab 5 stimmen beide Formen mit dem JUnit-XML überein (geprüft).
  - Bei vitest 2–4 trennt der Stryker-Runner die Teile anders. Diese Versionen sind deshalb nicht unterstützt.
- **Mull und mutmut** zählen über die gesamte Testsuite. Eine testgenaue Zuordnung wäre möglich, kostet aber
  einen Lauf je Test:
  - Mull: Schleife mit `--gtest_filter`, Unity `-n` oder CppUTest `-sn`; geprüft, die Vereinigung ergibt den
    Gesamtbericht.
  - mutmut: über eine undokumentierte Umgebungsvariable.
  - Beides ist für später notiert.
- **`Timeout`** gilt wie bei StrykerJS als erkannt. In einem von neun Läufen kippten bei StrykerJS drei Mutanten
  zufällig auf `Timeout`. Der Vermerk ist darum ein Hinweis, keine Messung mit Toleranz.

### Umfang

- **Python:** Der Umfang kommt aus dem Syntaxbaum (`ast`). Gezählt wird der erste Knoten, der in der Zeile des
  Verweises oder danach beginnt, einschließlich Dekoratoren, bis `end_lineno`.
- **C, C++, JavaScript und TypeScript:** Ab der ersten Codezeile wird bis zum ersten `{` oder `;` auf oberster
  Ebene gesucht. Bei `{` geht der Umfang bis zur passenden Klammer, bei `;` bis dort. Übersprungen werden
  Kommentare (`//`, `/* */`), Zeichenketten (`'`, `"`, `` ` ``) und Zeichenkonstanten.
  - Regex-Literale mit Klammern in JavaScript werden nicht erkannt. Das ist selten und wird in den Konventionen
    erwähnt.
- **Andere Dateitypen:** Der Umfang ist „nicht bestimmt“; die Werkzeuge mutieren diese Dateien ohnehin nicht.
- **Zuordnung eines Mutanten:** Ein Mutant gehört zu einer Stelle, wenn er in derselben Datei liegt und seine
  Startzeile im Umfang liegt.

### Vermerk und Gültigkeit

- **Prüfsumme:** SHA-256 über den Text des Umfangs, Zeilenenden auf LF vereinheitlicht. Gespeichert wird sie je
  Verweis (Umsetzung und Test), zusammen mit der Art und dem Namen des Verweises, nicht mit der Zeile. So bleibt
  verschobener Code gültig.
- **Gültigkeit in der Matrix:** Zu jedem Verweis der Anforderung wird der aktuelle Umfang bestimmt und die
  Prüfsumme verglichen.
- **Abgleich des Berichts mit dem Stand:** Enthält ein Bericht `source`, wird es mit dem aktuellen Dateiinhalt
  verglichen, Zeilenenden vereinheitlicht. Bei Abweichung zählt die Datei nicht.

### Arbeitskopien

- **StrykerJS:** In einem von neun Läufen blieb `.stryker-tmp/sandbox-*` liegen. Im Log stand nur eine
  INFO-Zeile. Der nächste vitest-Lauf hat die Tests darin mitgezählt.
- **mutmut:** Es legt `mutants/tests/` an. pytest sammelt das ohne `testpaths` mit ein.
- **Folge:** Gleichnamige Tests machen Verweise mehrdeutig oder mischen Ergebnisse aus der instrumentierten Kopie
  hinein. Testergebnisse, deren Gruppe mit `.stryker-tmp/`, `mutants/` oder `mutants.` beginnt, zählen deshalb
  nicht; die Konsole nennt ihre Zahl.

## Offene Risiken

- mutmut ändert seine Ergebnisdateien ohne Ankündigung. Abhilfe: feste Version, klarer Abbruch, aufgezeichnete
  Testdaten.
- Mull veröffentlicht etwa jede Woche eine neue Version. Das Elements-Format ist stabil; der Leser verlässt sich
  nur auf die Pflichtfelder des Schemas.
- Mull meldet mit `--dry-run` jeden Mutanten als `Killed` (laut Quelltext). Die Konventionen verbieten
  `--dry-run` für Berichte.
- Firmware-Code muss für die Tests auf dem Entwicklungsrechner auch mit clang bauen.
