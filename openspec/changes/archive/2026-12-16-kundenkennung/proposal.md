# Proposal

## Why

Ein Auftraggeber liefert seine Anforderungen meist in einem eigenen Dokument mit eigenen Kennungen, etwa
„LH-017“ oder „Kap. 4.2.1“ (#6). Im Projekt bekommen Anforderungen Kennungen mit Bereichskürzel, und das hat
Gründe: Kundennummern ändern sich mit der nächsten Fassung des Kundendokuments, haben je Auftraggeber ein
anderes Format, und eine Kundenanforderung wird oft auf mehrere Anforderungen verteilt.

Heute steht die Kundenkennung von Hand in der Überschrift. Ob jede Anforderung des Kundendokuments
aufgegriffen ist, prüft niemand, und das Prüfzeugnis zeigt die Zuordnung nicht. Bei der Abnahme sucht der
Auftraggeber aber seine eigenen Nummern. Eine Kundenanforderung, die unterwegs stillschweigend verloren ging,
ist genau die Lücke, die ein Nachweiswerkzeug schließen soll.

Vorbild ist das Attribut `ReqIF.ForeignID` des Austauschformats ReqIF: eine fremde Kennung als Attribut der
eigenen Anforderung, nicht als ihr Name.

## What Changes

- **Feldzeile `Kundenkennung:`** in einer Anforderung, wie heute `Sichtbarkeit:`: eine oder mehrere
  Kennungen aus dem Kundendokument, durch Kommas getrennt. Die Zeile gehört nicht zur Aussage. Eine
  Anforderung mit Kundenkennung darf nicht intern sein, denn sie gehört in jeden Auszug für den Kunden.
- **Liste des Kundendokuments:** Der Abschnitt `[kundendokument]` in `nachweis.toml` nennt den Namen des
  Dokuments und eine CSV-Datei mit dessen Kennungen, wahlweise mit Titel und mit einem Grund, aus dem eine
  Kennung entfällt, etwa „Kapitelüberschrift ohne eigene Anforderung“. Die Datei lässt sich aus Excel
  speichern oder aus einem Anforderungswerkzeug exportieren.
- **Abgleich in `python -m nachweis pruefen`:** Eine Kundenkennung, die nicht in der Liste steht oder dort
  entfällt, ist ein Befund (die Prüfung scheitert). Eine Kennung der Liste, die keine Anforderung aufgreift,
  nennt die Prüfung als Hinweis; `pruefen` besteht dabei, solange ein Projekt seine Anforderungen noch schreibt.
  (Berichtigt bei der Umsetzung: `python -m nachweis ci` setzt `--streng` und endet wie bei einer offenen
  Anforderung mit 1 – die CI eines Projekts mit diesem Befehl wird also rot, bis die Kennung aufgegriffen ist
  oder entfällt. Der frühere Satz „Die CI bleibt dabei grün“ galt nur für `pruefen`.)
- **Nicht aufgegriffen heißt offen:** Für das Urteil „Anforderungen abgeschlossen“ zählt eine nicht
  aufgegriffene Kennung wie eine offene Anforderung. Das Prüfzeugnis nennt sie unter den offenen Punkten, und
  `ci` hängt dann keine Dokumente an ein Release. Wer eine Kennung bewusst nicht umsetzt, trägt in der Liste
  einen Grund ein; der steht dann schriftlich im Freigabedokument und im Prüfzeugnis.
- **In allen Dokumenten:** Freigabedokument, Abnahmeprotokoll, Nachweismatrix und Prüfzeugnis nennen bei
  jeder Anforderung ihre Kundenkennungen neben der eigenen Kennung. Die Nachweismatrix bekommt dafür die
  Spalte Kundenkennung hinter Bereich.
- **Zuordnung im Prüfzeugnis:** ein Abschnitt Kundendokument mit je Kennung Titel, aufgreifenden
  Anforderungen und Ergebnis, damit der Auftraggeber bei der Abnahme seine Nummern wiederfindet.
- **Abdeckung im Freigabedokument:** derselbe Abschnitt ohne Ergebnis, dazu entfallene und nicht
  aufgegriffene Kennungen gesondert. Der Auftraggeber bestätigt beides mit der Freigabe.
- **Bericht `pruefzeugnis.json` in der Formatversion 3:** je Anforderung `kundenkennungen`, dazu der Abschnitt
  `kundendokument`. `python -m nachweis sichte` liest die Formatversionen 1 bis 3.
- **Freiwillig:** Ein Projekt ohne Zeilen `Kundenkennung:` und ohne Abschnitt `[kundendokument]` merkt
  nichts – bis auf die Formatversion des Berichts.

Bewusst nicht:

- **Import aus ReqIF, Word oder Excel.** Die Liste ist der gemeinsame Nenner: Sie entsteht aus jedem Format,
  und ein späterer Import erzeugt genau diese Liste. Ein verlässlicher ReqIF-Import braucht echte Kundendateien
  zum Testen; er kommt als eigene Version, wenn ein Projekt ihn braucht.
- **Mehrere Kundendokumente je Projekt.** Ein Abschnitt, eine Liste. Kennungen aus zwei Dokumenten könnten
  gleich lauten; das braucht ein Präfix je Dokument und kommt, wenn ein Projekt es braucht.
- **Vergleich zweier Fassungen des Kundendokuments.** Eine neue Fassung ist eine neue Liste; was dann nicht
  mehr passt, meldet der Abgleich.
- **Eigene Änderungsliste der Zuordnung im Freigabedokument.** Eine geänderte Zeile `Kundenkennung:` erscheint
  dort schon heute unter „Text geändert, Revision gleich“.

## Capabilities

### New Capabilities

- `kundendokument`: neu `KUN-0001` bis `KUN-0007` – Feldzeile, Liste, Abgleich, Urteil, Anzeige in den
  Dokumenten, Zuordnung im Prüfzeugnis, Abdeckung im Freigabedokument.

### Modified Capabilities

- `nachweismatrix`: Revision 6 von `MAT-0006` (Spalte Kundenkennung hinter Bereich).
- `pruefzeugnis`: Revision 4 von `PRZ-0001` (Formatversion 3 mit Kundenkennungen und Kundendokument) und
  `PRZ-0004` (Sichten der Formatversionen 1 bis 3, nicht aufgegriffene Kennungen unter „Offen“).
- `einbindung`: Revision 4 von `EIN-0014` (kein Release-Anhang bei nicht aufgegriffener Kennung).

## Impact

- **Code:** Feldzeile lesen und prüfen (`kennungen.py`), Liste lesen und abgleichen (neu `kundendokument.py`,
  Aufruf aus `pruefung.py`), Urteil und Release-Anhang (`generator.py`, `ablauf.py`), Bericht Format 3 und
  Sichten (`pruefzeugnis.py`), Spalte in der Matrix (`ausgabe.py`), Anzeige und Abschnitte in den PDFs
  (`dokumente.py`, `pdf.py`).
- **Vorlagen:** `nachweis.toml.vorlage` (Abschnitt `[kundendokument]` als Kommentar), `skill.md.vorlage`
  (Einstellung und Ablauf „Kundendokument übernehmen“), `konventionen.md.vorlage`.
- **Dokumente:** Konventionen (Abschnitt 2 Feldzeile, Abschnitt 8 Format 3 und Abschnitt Kundendokument),
  README, CHANGELOG 1.6.0. Das Beispielprojekt bekommt eine kleine Liste mit einer entfallenen Kennung.
- **Dieses Repository:** Legende um `KUN = "Kundendokument"` ergänzt. Es hat selbst kein Kundendokument.
- **Verträglichkeit:** Bestehende Projekte ändern nichts. Programme, die `pruefzeugnis.json` lesen, sehen die
  Formatversion 3; die Felder der Version 2 bleiben unverändert. Wer die CSV der Matrix nach Spaltenposition
  liest, findet die bisherigen Spalten an derselben Stelle.
