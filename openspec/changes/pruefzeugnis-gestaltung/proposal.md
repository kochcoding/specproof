# Proposal

## Why

Bei der Inspektion des Prüfzeugnisses zu 1.4.0 am 15.12.2026 waren alle verlangten Angaben auffindbar, die
Gestaltung überzeugte nicht (#40):

- Bei Tests wiederholt jede Zeile Commit und Datum, und die Spalte Prüfer ist leer.
- Das Prüfzeugnis dieses Repositorys hat 70 Einzeltabellen auf 15 Seiten, ohne Übersicht.
- Das Deckblatt ist zu zwei Dritteln leer.
- Der Zeitpunkt steht als `2026-12-15T08:45:52+00:00`.
- Kennungen stehen in zwei Schreibweisen.

Dazu kommt der Bezug zum Release (#42). Geprüft wird meist ein Release-Kandidat, also ein getaggter Stand.
Bericht und PDF nennen aber nur Baseline und Commit, keinen Tag. Bei der Demonstration zu EIN-0016 meldete
die KI deshalb, dass die Version des Bestandteils nur angenommen sei. Am Release hängen außerdem nur Bericht
und PDF, nicht Matrix und Abnahmeprotokoll aus demselben Lauf.

Ein Muster der neuen PDF hat Lukas am 15.12.2026 gesehen und für gut befunden. Er will die Gestaltung in 1.5.0
so weit einstellbar haben, dass ein Projekt sie ohne Programmieren anpasst: Logos von Auftraggeber und
Auftragnehmer sowie eigene Kopf- und Fußzeile. Ein KI-Assistent soll die Einstellungen auf Zuruf setzen
können.

## What Changes

- **Neue Gestaltung der PDF** nach dem Muster:
  - Deckblatt mit dem Urteil in zwei getrennten Aussagen: Sind die Anforderungen abgeschlossen? Ist der Stand
    abnahmefähig? Dazu Soll (Baseline) und Ist (Tag und Commit), ein lesbarer Zeitpunkt, die Zählung je
    Ergebnis, die offenen Punkte und die Prüfsumme.
  - Dann eine Übersicht mit einer Zeile je Anforderung, nach Bereich gruppiert, danach die begründeten
    Abweichungen und die Einzelheiten.
  - Bei Tests nur Name und Ergebnis; Commit und Datum des Testlaufs stehen einmal.
  - Jedes Ergebnis als Wort und als Symbol, dessen Form das Ergebnis unterscheidet: Haken, Kreuz, Ring,
    Strich, gestrichelter Ring. So ist es auch schwarz-weiß lesbar.
  - Kopf- und Fußzeile auf jeder Seite mit Stand, Tag, Commit, Dokument-ID (die ersten zwölf Zeichen der
    Prüfsumme) und Seitenzahl.
  - Kennungen überall in einer Schreibweise: „SAF-0001 Rev. 1“.
- **Gestaltung einstellbar** in `nachweis.toml`:
  - `[projekt]`: `logo_auftraggeber` und `logo_auftragnehmer` (PNG oder JPG). Zeigen beide auf dasselbe
    Bild, etwa in einem internen Projekt, erscheint es einmal.
  - `[pruefzeugnis]`: eigene `kopfzeile` und `fusszeile` (je eine Zeile Klartext), `nach_bereich`
    (Übersicht gruppieren) und `einzelheiten` (Teil mit den Einzelheiten).
  - Die Einstellungen ändern den Bericht nicht, also auch nicht seine Prüfsumme. `pruefen` meldet eine
    fehlende Logodatei, eine zu lange Zeile und einen Schalter, der kein Wahrheitswert ist.
- **Tag im Bericht:** Der Bericht nennt unter `stand.tags` die Tags des geprüften Commits, ohne die
  Baseline-Tags. Das bleibt Formatversion 2, die erst mit 1.5.0 erscheint. Auch `sichte`, die Nachweismatrix
  und das Abnahmeprotokoll nennen den Tag neben dem Commit.
- **Alle Dokumente am Release:** Neben Prüfzeugnis-PDF und -Bericht hängt der Baustein auch
  `nachweismatrix.html`, `nachweismatrix.csv` und `abnahmeprotokoll.html` aus demselben Lauf an. Die
  Bedingung bleibt: nur bei abnahmefähigem Stand ohne offene Anforderung.
- **Sichtung eines Bestandteils:** Der Skill verlangt, die Version der Stückliste mit dem Tag im Bericht zu
  vergleichen. Fehlt der Tag, ist das eine Auffälligkeit, und die Version gilt nicht als belegt.
- **Skill erklärt die Einstellungen:** jede Einstellung aus `nachweis.toml` mit Abschnitt, Bedeutung und
  Beispiel. Damit kann ein KI-Assistent sie auf Zuruf setzen. Die Vorlagen von `init` enthalten den
  Abschnitt `[pruefzeugnis]` mit den Vorgaben.

Bewusst nicht:

- **Eigene Farben, Schriften und freie Vorlagen.** Jedes Prüfzeugnis sieht gleich aus, bleibt vergleichbar und
  lässt sich zuverlässig testen.
- **Interne Anforderungen in der PDF ausblenden.** PDF und Bericht müssen dieselben Zahlen zeigen. Interne
  Anforderungen bleiben gekennzeichnet. Einen Auszug für den Kunden liefert
  `python -m nachweis export --ohne-intern`.
- **Querformat.** Mit den bereinigten Spalten passt alles auf A4 hoch (Muster mit 73 Anforderungen).
- **Abschalten der festen Angaben** in Kopf- und Fußzeile: Entwurfsvermerk, Stand, Dokument-ID und Seite
  sind der Nachweis.
- **Logos in Matrix, Freigabedokument, Abnahmeprotokoll und Export.** Kommt, wenn ein Anwender es braucht.
  Die Einstellung steht deshalb in `[projekt]` und nicht in `[pruefzeugnis]`.
- **MCP-Server** als Schnittstelle für KI-Assistenten: #47, später.

## Capabilities

### New Capabilities

Keine.

### Modified Capabilities

- `pruefzeugnis`:
  - Revision 3 von PRZ-0001 (Tags im Bericht), PRZ-0004 (Tag in `sichte`) und PRZ-0005 (neue Gestaltung).
  - Revision 2 von PRZ-0006 (lesbar, mit Release und Urteil).
  - Neu: PRZ-0007 (Ergebnis ohne Farbe erkennbar), PRZ-0008 (Gestaltung einstellbar), PRZ-0009
    (Einstellungen geprüft).
- `einbindung`:
  - Revision 2 von EIN-0014 (alle Dokumente am Release) und EIN-0015 (Tag mit Stückliste vergleichen).
  - Neu: EIN-0017 (Skill erklärt die Einstellungen).
- `nachweismatrix`: Revision 2 von MAT-0005 (Tag neben dem Commit).
- `abnahmeunterlagen`: Revision 2 von ABN-0005 (Tag neben dem Commit).

## Impact

- **Code:**
  - Tags ermitteln: `stand.py`.
  - Bericht und `sichte`: `pruefzeugnis.py`.
  - PDF neu: `pdf.py`, auf Basis des Musters.
  - Einstellungen lesen und prüfen: `pruefung.py`, `generator.py`.
  - Release-Anhang: `__main__.py`, `anhang.py`, `aktion/action.yml`.
  - Tag in Matrix und Abnahmeprotokoll: `ausgabe.py`, `dokumente.py`.
- **Vorlagen:** `nachweis.toml`, `nachweis-ohne-code.toml`, `konventionen.md`, `skill.md`.
- **Dokumente:** Konventionen (Abschnitt 8: Feld `stand.tags`, Gestaltung; Abschnitt 12: Tag und Stückliste),
  README, Skill, Changelog 1.5.0.
- **Beispiel:** Die PDF des Bestandteils wird aus ihrem unveränderten Bericht neu gesetzt. Die Prüfsumme in der
  Stückliste gilt dem Bericht und bleibt gleich.
- **Nachweis durch einen Menschen:** PRZ-0006 steigt auf Revision 2. Damit ist eine neue Inspektion fällig,
  die Lukas an den PDFs aus der CI anlegt.
- **Abhängigkeiten:** keine neuen. ReportLab bringt Pillow für PNG schon mit.
