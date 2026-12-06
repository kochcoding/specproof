# Proposal

## Why

Nach dem Stand 1.0.0 kamen beim Durchsehen des Beispiels und der Dokumente Fragen auf, die vor dem
breiten Einsatz geklärt sein sollen (Besprechung vom 06.12.2026):

1. **Schlüsselwort im Satz.** Heute steht `SHALL` mitten im deutschen Satz („Die Prüfung SHALL … melden“).
   Das liest sich schlecht, und für Kollegen ohne gutes Englisch ist es eine Hürde. Außerdem kennt das
   Werkzeug nur „muss“. Gebraucht werden auch „sollte“ und „darf“, mit klarer Regel, wann sie erfüllt sind.
   `SHALL` und `SHOULD` sind leicht zu verwechseln.
2. **Wiederholte Protokolle.** Liegen zu einer Anforderung ein durchgefallenes und ein späteres bestandenes
   Messprotokoll vor, zählt heute das durchgefallene. Gelten soll das jüngste: Fällt eine Prüfung in einer
   Version durch und besteht nach der Nachbesserung, ist die Anforderung erfüllt.
3. **Dokumente für Menschen.** Das Freigabedokument zeigt Rohtext mit Markdown-Zeichen, `Needs:` und
   `WHEN`/`THEN`. Es fehlt ein zusammenhängendes, druckfertiges Dokument mit Übersicht, das man einem Kunden
   geben kann, und die Möglichkeit, interne Anforderungen daraus wegzulassen.
4. **Verweise in weiteren Sprachen.** OpenFastTrace 4.12.1 liest Verweise nicht aus Assembler, VHDL,
   Arduino-Sketches, Linkerskripten, CMake, Make und PowerShell (geprüft am 06.12.2026). Solche Projekte
   können ihre Umsetzung heute nicht belegen.

## What Changes

- **Verbindlichkeit als eigene Zeile.** Jede Anforderung trägt eine Zeile `Verbindlichkeit:` mit genau
  einem Wert: `MUST`, `MUST NOT`, `SHOULD`, `SHOULD NOT` oder `MAY`. Die Aussage selbst bleibt
  schlüsselwortfrei und in normalem Deutsch. `MUST` ersetzt `SHALL`; beides bedeutet nach RFC 2119
  dasselbe. Die alte Schreibweise (`SHALL` im Satz, ohne Zeile) bleibt in allen 1.x-Versionen gültig und
  gilt als `MUST`.
- **Fünf Stufen mit klarem Abschluss:**
  - `MUST` / `MUST NOT`: offen bis Umsetzung und Test bestanden; keine begründete Ausnahme.
  - `SHOULD` / `SHOULD NOT`: offen bis Umsetzung und Test bestanden **oder** ein Nachweis belegt, dass es
    nicht geht („begründet nicht umgesetzt“).
  - `MAY`: wird nicht gewertet, solange nichts umgesetzt ist („optional“); falls umgesetzt, muss der Test
    bestehen.
- **Begründung als Nachweisdatensatz.** Neues Urteil „nicht umsetzbar“ mit Pflichtfeld `begruendung`.
  Das Abnahmeprotokoll führt begründete Abweichungen in einem eigenen Abschnitt, damit der Kunde sie sieht
  und mit unterschreibt.
- **OpenSpec-Prüfung über das Werkzeug.** OpenSpec meldet `SHOULD` und `MAY` als Warnung, und der strenge
  Modus scheitert daran. `nachweis` übergeht genau diese Warnung bei diesen Stufen; alles andere bleibt
  streng. Neuer Befehl `python -m nachweis validiere`.
- **Das jüngste Protokoll zählt.** Je Anforderung und Methode wertet die Matrix den jüngsten Datensatz;
  ältere stehen als Verlauf daneben.
- **Lesbare Darstellung und Export.** Freigabedokument und neuer Export zeigen Anforderungen ohne
  Markdown-Zeichen, mit Verbindlichkeit, Aussage und Nachweisarten in Worten. Der Befehl
  `python -m nachweis export` schreibt ein druckfertiges Dokument: Deckblatt, Übersicht je Fähigkeit,
  Tabelle aller Anforderungen, Anhang mit Details.
- **Filter für den Kunden.** Optionale Zeile `Sichtbarkeit: intern`; `export --ohne-intern` lässt solche
  Anforderungen weg. Ohne die Zeile ist eine Anforderung für den Kunden bestimmt.
- **Weitere Dateitypen.** `nachweis` liest Verweise selbst aus Dateien, die OpenFastTrace nicht liest, und
  übergibt sie wie die manuellen Nachweise.
- **Konventionen, Vorlagen, Beispiel und Regeln** auf das neue Format; Version 1.1.0.

## Capabilities

### New Capabilities

### Modified Capabilities
- `nachweiskette`: Prüfung der Zeilen `Verbindlichkeit:` und `Sichtbarkeit:`, Verweise aus weiteren
  Dateitypen, Lücken bei begründeten und optionalen Anforderungen.
- `nachweismatrix`: Bewertung je Stufe, Begründung als Datensatz, jüngstes Protokoll zählt, neue Spalten
  und Ergebnisse.
- `abnahmeunterlagen`: begründete Abweichungen im Abnahmeprotokoll, lesbare Darstellung, Export mit Filter.
- `einbindung`: OpenSpec-Prüfung mit Stufen, Übergabe manueller Nachweise ohne Begründungen, Beispiel im
  neuen Format.

## Impact

- Code: Lesen der Spezifikationen, Prüfung, Bewertung in der Matrix, manuelle Nachweise, OpenSpec-Aufruf,
  Dokumente; neue Befehle `validiere` und `export`.
- Bestehende Projekte laufen ohne Änderung weiter: alte Schreibweise gültig, Verweise und Datensätze
  unverändert. Zwei sichtbare Unterschiede:
  - Hat eine Anforderung ein älteres durchgefallenes und ein jüngeres bestandenes Protokoll derselben
    Methode, ist sie künftig erfüllt statt nicht erfüllt. Das ist gewollt.
  - Die CSV der Matrix bekommt die Spalten Verbindlichkeit und Verlauf **hinter** den bisherigen; deren
    Reihenfolge bleibt.
- Regeln für Beiträge (`AGENTS.md`), `openspec/config.yaml` und die Vorlagen von `init` beschreiben das
  neue Format. Vor jedem PR läuft `python -m nachweis validiere` statt des direkten OpenSpec-Aufrufs.
- Keine neue Laufzeitabhängigkeit.
- Nicht Teil dieser Änderung:
  - die Umstellung der eigenen, bestehenden Anforderungen dieses Repositorys auf das neue Format; sie
    folgt als eigener, rein formaler Vorschlag, damit dieser lesbar bleibt;
  - ein Filter für Freigabedokument, Matrix und Abnahmeprotokoll;
  - Mutationstests (geplant für 1.2.0 und 1.3.0).
