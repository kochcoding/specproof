# Design

## Context

Kennungen, Revisionen, Commit und Nachweisergebnisse stehen bereits im Repository. Die Dokumente für
Freigabe, Änderung und Abnahme sind deshalb Ansichten auf diese Daten – sie sollen nicht von Hand
abgeschrieben werden. Baselines sind laut `docs/konventionen.md` Git-Tags `baseline/<x.y>`; Tags setzt
ein Mensch, nie das Werkzeug.

## Goals / Non-Goals

**Goals:**
- Jedes Dokument nennt den Commit, aus dem es entstanden ist, und trägt bei nicht committeten Änderungen
  sichtbar einen Entwurfsvermerk.
- Die Regel „kein Tag ohne Freigabe“ wird geprüft statt nur beschrieben.
- Was der Kunde freigibt, ist Wort für Wort der Text aus der Spezifikation.

**Non-Goals:**
- Echtes PDF (druckfertiges HTML, „Drucken als PDF“ im Browser – wie bei der Matrix).
- Digitale Signatur, Versand an den Kunden.
- Mängelverwaltung über die Zeit: Mängel werden bei der Abnahme auf dem Protokoll eingetragen.
- Vertrags- oder AGB-Vorlagen.

## Decisions

**Erzeugte Dokumente statt Vorlagen zum Ausfüllen.** Kennungen, Texte und Ergebnisse kommen aus dem
Repository; von Hand ausgefüllt werden nur Unterschriften, Datum und bei der Abnahme die Mängel.
Verworfen: Word- oder Markdown-Vorlagen – doppelte Pflege und Abschreibfehler bei Kennungen und Revisionen.

**Ablauf einer Freigabe.**
1. Auf einem committeten Stand `python -m nachweis freigabe --baseline baseline/1.0` aufrufen und das
   Dokument an den Kunden geben.
2. Nach der Unterschrift das Dokument und einen Freigabedatensatz unter `freigaben/` ablegen (per PR).
3. Ein Mensch setzt den Tag `baseline/1.0` auf den Commit, den Dokument und Datensatz nennen.

Der Datensatz kommt in einem späteren Commit als dem freigegebenen; das ist richtig so, denn er nennt den
freigegebenen Commit ausdrücklich.

**Freigabedatensatz als TOML** (`freigaben/<name>.toml`), gleiches Muster wie die manuellen Nachweise:

    baseline        = "baseline/1.0"
    commit          = "a3f9c2e81b07"         # mindestens 7 Zeichen
    datum           = 2026-12-10
    freigegeben_von = "M. Muster, Muster GmbH"
    dokument        = "baseline-1.0-unterschrieben.pdf"   # liegt neben dem Datensatz

Die Prüfung vergleicht den Commit, auf den der Tag zeigt, mit dem Commit im Datensatz (Präfixvergleich).
So fällt auch ein nachträglich verschobener Tag auf.

**Alte Stände lesen ohne Checkout.** Spezifikationen eines Stands werden mit `git ls-tree` und `git show
<stand>:<pfad>` gelesen; das Arbeitsverzeichnis bleibt unberührt. Der Ordner der Spezifikationen kommt aus
der `nachweis.toml` desselben Stands, damit ein umgezogener Ordner nicht alles als „entfallen“ zeigt.

**Was als „geändert“ zählt.** Verglichen wird der ganze Anforderungsblock (Titel, Text, `Needs:`,
Szenarien) ohne die Kennungszeile, mit vereinheitlichtem Leerraum. Ist die Revision gestiegen, ist die
Anforderung „geändert“. Ist der Text anders, die Revision aber gleich, steht sie gesondert unter „Text
geändert, Revision gleich“. Das ist erlaubt (reine Umformulierung), soll aber vor einer Freigabe jemand
bewusst ansehen.

**Abnahmeprotokoll und Matrix aus einem Lauf.** `abnahme` schreibt beide Dokumente mit demselben Stand
(Commit, Zeitpunkt). Das Protokoll verweist auf die Matrix und übernimmt deren Zusammenfassung.

**Entwurfsvermerk bei der Abnahme.** Das Protokoll ist „Entwurf – nicht abnahmefähig“, wenn
nicht committete Änderungen bestehen oder die genannte Baseline keinen gültigen Freigabedatensatz hat.
Es wird trotzdem erzeugt, damit man es vorab durchsehen kann.

**Abnahmeerklärung** mit drei Ankreuzfeldern: „Abnahme erteilt“, „Abnahme erteilt; die aufgeführten Mängel
werden nachgebessert“, „Abnahme verweigert wegen der aufgeführten wesentlichen Mängel“. Mängel werden als
„wesentlich“ oder „unwesentlich“ eingestuft. Die Formulierung ist ein Vorschlag, keine Rechtsberatung, und
gegen den jeweiligen Vertrag zu prüfen.

**Projektangaben** stehen in `nachweis.toml` unter `[projekt]` (`name`, `auftraggeber`, `auftragnehmer`).
Fehlt eine Angabe, steht im Dokument eine Leerzeile zum Ausfüllen.

## Risks / Trade-offs

- [Die CI klont ohne Tags und Historie] → `fetch-depth: 0` im Checkout; ein Test der Prüfung läuft gegen
  ein echtes Git-Repository mit Tag.
- [Unterschriebene Kundendokumente liegen im Repository] → Kundenprojekte sind private Repositories;
  in `docs/konventionen.md` steht ausdrücklich, dass Lesezugriff auch Zugriff auf die Freigaben bedeutet.
- [Abweichende Darstellung von Markdown im Freigabedokument] → Text und Szenarien werden ohne
  Markdown-Auszeichnung wiedergegeben, Zeilen bleiben erhalten; maßgeblich ist der Text im Repository
  zum genannten Commit.
- [Große Spezifikationen machen das Freigabedokument lang] → Inhaltsverzeichnis je Fähigkeit;
  druckfertig mit Seitenumbruch vor jeder Fähigkeit.
