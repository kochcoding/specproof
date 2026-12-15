# Proposal

## Why

Bei der Sichtung des neuen Prüfzeugnisses am 15.12.2026 fragte Lukas, wo der Wortlaut einer Anforderung
steht. Er hatte ihn als PDF erwartet. Heute ist das Prüfzeugnis die einzige PDF. Freigabedokument,
Änderungsprotokoll, Abnahmeprotokoll, Nachweismatrix und Export entstehen als HTML und werden nur über den
Browser zur PDF.

Lukas hat entschieden (#52):

- Jedes Dokument für Menschen entsteht als PDF, nie als HTML, auch die Nachweismatrix. Mit PDF können Leser
  umgehen, und es wirkt wie ein Dokument.
- Die Dokumente werden verdichtet, damit kein Leser dasselbe zweimal bekommt. Zwei der sechs Dokumente sind im
  Kern Doppelungen:
  - Das Änderungsprotokoll gehört zur nächsten Freigabe. Das Freigabedokument führt die Änderungen gegenüber
    der vorigen Baseline schon heute auf.
  - Der Export zeigt Wortlaut und Belege. Die Belege zeigt das Prüfzeugnis, den Wortlaut bekommt es dazu.
- Das kommt in 1.5.0, vor der Veröffentlichung. Mit der Veröffentlichung wären der Wegfall zweier Befehle und
  der Wechsel der Dateinamen ein Bruch für jeden Nutzer.

Der Hauptgrund für HTML ist entfallen: Es kam ohne Abhängigkeit aus. Seit 1.4.0 setzt ReportLab ohnehin das
Prüfzeugnis (ADR 0003).

## What Changes

- **Vier Dokumente, alle als PDF:**

  | Dokument | Datei | Inhalt |
  |---|---|---|
  | Freigabedokument | `freigabe-<baseline>.pdf` | Wortlaut aller Anforderungen, die Änderungen gegenüber der vorigen Baseline, Freigabe mit Unterschrift des Auftraggebers |
  | Abnahmeprotokoll | `abnahmeprotokoll.pdf` | wie heute: Zusammenfassung, offene Punkte, begründete Abweichungen, weitere Mängel, Abnahmeerklärung, Unterschriften beider Seiten |
  | Nachweismatrix | `nachweismatrix.pdf` (A4 quer) und `nachweismatrix.csv` | wie heute, eine Zeile je Anforderung |
  | Prüfzeugnis | `pruefzeugnis.pdf` und `pruefzeugnis.json` | wie heute, dazu je Anforderung der Wortlaut: Aussage, verlangte Nachweisarten, Szenarien; die Übersicht nennt je Anforderung die Art des Nachweises und die Seite der Einzelheiten |

- **Gemeinsame Gestaltung:** Alle vier sehen aus wie das Prüfzeugnis aus 1.5.0.
  - Gleich sind Schrift, Farben, die Schreibweise der Kennung („SAF-0001 Rev. 1“) und die Symbole der
    Ergebnisse.
  - Die erste Seite nennt Art des Dokuments, Projekt, Parteien mit Logos, Stand und Zeitpunkt.
  - Die Fußzeile jeder Seite nennt Stand und Seite, bei einem Entwurf davor „ENTWURF“.
  - Logos, eigene Kopf- und Fußzeile gelten für alle Dokumente. `kopfzeile` und `fusszeile` wandern deshalb
    von `[pruefzeugnis]` nach `[projekt]`. `[pruefzeugnis]` erschien noch in keiner Version; einen Übergang
    braucht es nicht.
- **Auszug für den Kunden:** Mit `interne = false` in `[pruefzeugnis]` lassen Bericht und PDF des Prüfzeugnisses
  die internen Anforderungen weg. Das übernimmt die Aufgabe von `export --ohne-intern`. Bericht und PDF zeigen
  dabei weiter dieselben Zahlen.
- **Wortlaut im Bericht:** `pruefzeugnis.json` nennt je Anforderung Aussage, verlangte Nachweisarten und
  Szenarien. Das bleibt Formatversion 2, die erst mit 1.5.0 erscheint. Aus einem Bericht der Formatversion 1
  entsteht die PDF mit dem Vermerk „Wortlaut nicht im Bericht“.
- **Wegfall:**
  - die Befehle `aenderungen` und `export`, das Änderungsprotokoll als HTML und CSV und das Exportdokument;
  - die Option `pruefen --html` und die Datei `trace.html`, der eigene Bericht von OpenFastTrace;
  - jedes HTML im Ausgabeordner.
- **Release:** Der Baustein hängt `pruefzeugnis.pdf`, `pruefzeugnis.json`, `abnahmeprotokoll.pdf`,
  `nachweismatrix.pdf` und `nachweismatrix.csv` an.
- **Freigabe:** Unterschrieben wird die PDF. Der Freigabedatensatz nennt sie unter `dokument`, etwa
  `baseline-1.0-unterschrieben.pdf`.

Bewusst nicht:

- **HTML zusätzlich zur PDF.** Zwei Formate desselben Dokuments müssten gleich bleiben und getestet werden.
  Wer filtern will, nimmt die CSV der Matrix.
- **Änderungen zwischen beliebigen Ständen.** Das Freigabedokument vergleicht mit der vorigen Baseline. Wer
  vor einer neuen Baseline sehen will, was sich geändert hat, erzeugt das Freigabedokument der kommenden
  Baseline als Entwurf.
- **Auszug für Freigabedokument und Abnahmeprotokoll.** Sie bleiben wie heute vollständig, interne
  Anforderungen sind darin gekennzeichnet.
- **Eigene Farben, Schriften, Vorlagen** – wie beim Prüfzeugnis.

## Capabilities

### New Capabilities

Keine.

### Modified Capabilities

- `abnahmeunterlagen`:
  - Revision 2 von ABN-0001 (Freigabedokument als PDF), ABN-0003 (Änderungen im Freigabedokument, neuer
    Titel), ABN-0004 (Textänderung im Freigabedokument) und ABN-0009 (ohne Markdown im Freigabedokument und
    im Prüfzeugnis).
  - Revision 3 von ABN-0005 (Abnahmeprotokoll als PDF).
  - Neu: ABN-0012 (alle Dokumente als PDF).
  - Entfällt: ABN-0010 und ABN-0011 (Export). Sie gehen in PRZ-0010 und PRZ-0011 auf.
- `nachweismatrix`: Revision 3 von MAT-0005 und Revision 5 von MAT-0006 (Matrix als PDF und CSV, neuer Titel).
- `einbindung`: Revision 2 von EIN-0006 (vier Dokumente), Revision 6 von EIN-0007 (Beispiel ohne Export) und
  Revision 3 von EIN-0014 (Dateien am Release).
- `pruefzeugnis`:
  - Revision 4 von PRZ-0005 (Übersicht mit Nachweis und Seite).
  - Revision 3 von PRZ-0006 (Inspektion aller vier Dokumente).
  - Revision 2 von PRZ-0008 (Gestaltung für alle Dokumente) und PRZ-0009 (Prüfung der Einstellungen).
  - Neu: PRZ-0010 (Wortlaut im Prüfzeugnis) und PRZ-0011 (Auszug ohne interne Anforderungen).

## Impact

- **Code:**
  - Gemeinsame Bausteine aus `pdf.py` für alle Dokumente.
  - Freigabedokument und Abnahmeprotokoll als PDF statt `dokumente.py`.
  - Matrix als PDF statt `ausgabe.py`.
  - Wortlaut und Auszug im Bericht: `pruefzeugnis.py`.
  - Befehle `aenderungen`, `export` und `pruefen --html` entfernen: `__main__.py`, `generator.py`.
  - Release-Anhang: `anhang.py`, `aktion/action.yml`.
- **Vorlagen:** `nachweis.toml`, `nachweis-ohne-code.toml` (`kopfzeile`, `fusszeile` in `[projekt]`,
  `interne` in `[pruefzeugnis]`), `konventionen.md`, `skill.md`.
- **Dokumente:** ADR 0004, Konventionen, README (auch das Bild der Matrix), Skill, Changelog 1.5.0.
- **Beispiel:** Die Anleitung legt die unterschriebene Freigabe als PDF ab. Der Schritt „Export“ entfällt.
- **Tests:** Die Tests der HTML-Dokumente lesen künftig die PDF, wie beim Prüfzeugnis mit pypdf.
- **Nachweis durch einen Menschen:** PRZ-0006 steigt auf Revision 3. Lukas sichtet alle vier Dokumente im
  PR der Umsetzung.
- **Abhängigkeiten:** keine neuen.
