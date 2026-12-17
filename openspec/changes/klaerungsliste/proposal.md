# Proposal

## Why

Beim Aufnehmen eines Lastenhefts entstehen offene Punkte, die nicht das Team erledigt, sondern jemand anderes
klären oder liefern muss (#12): Fragen an den Auftraggeber, Annahmen, die er bestätigen soll, Widersprüche in
seinen Unterlagen und Unterlagen, die er liefern muss. `nachweis` kennt diese Punkte nicht. Der Skill sagt nur
„offene Frage oder Aufgabe → Issue“.

Das reicht in Kundenprojekten nicht:

- **Der Auftraggeber sieht das Repository nicht.** Er bekommt nur die daraus erzeugten Dokumente. Ein Issue oder
  eine Datei im Repository erreicht ihn also nie; was er klären soll, muss in einem Dokument stehen, das man ihm
  schicken kann.
- **Ein offener Punkt hängt an Anforderungen.** Ob eine Frage vor der Freigabe einer Baseline beantwortet sein
  muss und welche Anforderungen sie betrifft, sieht heute nur, wer die Liste pflegt. Der Unterzeichner erfährt
  es nicht.
- **Jedes Projekt erfindet sein eigenes Format.** Projekte führen solche Listen von Hand, jedes anders, und
  kein Befehl liest sie: Tippfehler in Bezügen, vergessene Antworten und überfällige Punkte fallen niemandem auf.

## What Changes

- **Klärungsliste:** Der Abschnitt `[klaerungen]` in `nachweis.toml` nennt mit `datei` eine Markdown-Datei mit
  einer Tabelle. Spalten nach Namen: `Nr`, `Art`, `Punkt`, `Zuständig`, `Status` als Pflicht, `Bezug`, `Frist`
  und `Antwort` wahlweise, weitere Spalten werden übergangen. Art ist Frage, Annahme, Widerspruch oder
  Zulieferung; Status ist offen, geklärt oder entfällt. Ein Punkt wird nie gelöscht, nur abgeschlossen.
- **Prüfung in `python -m nachweis pruefen`:** Befunde für Fehler der Datei, doppelte Nummern, unbekannte Werte,
  abgeschlossene Punkte ohne Antwort, Bezüge auf Kennungen, die es nicht gibt, und, wenn eine Liste der
  Beteiligten eingestellt ist, Zuständige, die nicht darin stehen. Überfällige offene Punkte nennt die Prüfung
  als Hinweis, ohne zu scheitern.
- **Übersicht je Zuständigem:** neu `python -m nachweis klaerungen`. Der Befehl gibt die offenen Punkte nach
  Zuständigem gruppiert aus, überfällige zuerst, und schreibt sie als PDF `klaerungen.pdf` im Stil der übrigen
  Dokumente. Mit `--zustaendig` entsteht eine PDF nur mit den Punkten eines Zuständigen, zum Verschicken.
- **Freigabedokument:** Gibt es eine Klärungsliste, führt das Freigabedokument alle offenen Punkte im Abschnitt
  „Offene Klärungen“ auf; die mit Frist dieser Baseline stehen vorn und hervorgehoben. Die Freigabe hindert das
  nicht: Der Auftraggeber unterschreibt in Kenntnis der offenen Punkte.
- **Skill:** Die Regel „offene Frage oder Aufgabe → Issue“ wird geteilt: Klärung mit Dritten → Klärungsliste,
  eigene Aufgabe des Teams → Issue. Neuer Ablauf „Klärungen führen“: Ein KI-Assistent legt Punkte an und
  schreibt Antworten nur ein, die ein Mensch gegeben hat.
- **Freiwillig:** Ohne Abschnitt `[klaerungen]` ändert sich nichts. `init` legt keine Liste an; die Vorlage von
  `nachweis.toml` nennt den Abschnitt als Kommentar.

Bewusst nicht:

- **Aufgaben des eigenen Teams.** Dafür gibt es Issues mit zugewiesener Person; `nachweis` baut keine zweite
  Aufgabenverwaltung.
- **Klärungen im Prüfzeugnis und Abnahmeprotokoll.** Klärungen betreffen, was gelten soll; das klärt die
  Freigabe. Die Abnahme belegt, ob es erfüllt ist. Der Bericht `pruefzeugnis.json` bleibt in Formatversion 3.
- **Erinnerungen, Mails, Zuweisung an GitHub-Nutzer.** Die PDF verschickt ein Mensch.
- **Geklärte Punkte in der Übersicht.** Eine Antwort, die eine Anforderung ändert, erscheint als Änderung im
  Freigabedokument der nächsten Baseline; die Liste selbst bleibt im Repository nachvollziehbar.
- **Import aus Excel oder eine Liste je Beteiligtem.** Eine Datei je Projekt.

## Capabilities

### New Capabilities

- `klaerungsliste`: neu `KLA-0001` bis `KLA-0009` – Format, Prüfung der Einträge, Bezüge, Beteiligte, Fristen,
  Übersicht, PDF der Übersicht, Abschnitt im Freigabedokument, Skill.

### Modified Capabilities

Keine. Die Kommandozeile, die Vorlage von `nachweis.toml` und der Skill wachsen, ohne dass sich eine bestehende
Anforderung ändert: Die Tests zu `EIN-0010` und `EIN-0017` verlangen jeden Befehl und jede Einstellung im Skill
ohnehin.

## Impact

- **Code:** neu `klaerungen.py` (Einstellung, Tabelle lesen, Prüfung, Fristen), Aufruf aus `pruefung.py`;
  Übersicht und Befehl `klaerungen` in `__main__.py`; PDF der Übersicht und Abschnitt im Freigabedokument in
  `dokumente.py`.
- **Vorlagen:** `nachweis.toml.vorlage` und `nachweis-ohne-code.toml.vorlage` (Abschnitt `[klaerungen]` als
  Kommentar), `skill.md.vorlage` (Regel geteilt, Ablauf „Klärungen führen“, Befehl, Einstellungen),
  `konventionen.md.vorlage`.
- **Dokumente:** Konventionen (neuer Abschnitt 14 Klärungsliste), README, CHANGELOG 1.8.0. Das Beispielprojekt
  bekommt eine kleine Liste mit einem offenen und einem geklärten Punkt.
- **Dieses Repository:** Legende um `KLA = "Klärungsliste"` ergänzt. Es hat selbst keine Klärungsliste.
- **Verträglichkeit:** Nebenversion. Bestehende Projekte ändern nichts; der Bericht `pruefzeugnis.json` bleibt
  gleich. Mit 1.9.0 zieht `python -m nachweis umziehen` die Liste nach `nachweis/` (Vorschlag `ordner-nachweis`,
  Entscheidung 6).
