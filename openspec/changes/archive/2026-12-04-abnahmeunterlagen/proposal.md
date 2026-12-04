# Proposal

## Why

Die Nachweismatrix belegt, welche Anforderung erfüllt ist. Für ein Kundenprojekt fehlen noch die drei
formalen Zeitpunkte drumherum:

1. **Freigabe:** Der Kunde bestätigt den Anforderungsstand, gegen den geliefert wird (Baseline).
2. **Änderung:** Ändert sich danach etwas, muss sichtbar sein, was sich gegenüber der Freigabe geändert hat.
3. **Abnahme:** Der Kunde bestätigt die Lieferung gegen diesen Stand, mit offenen Punkten und Mängeln.

Heute regelt `docs/konventionen.md` das nur in Worten („Ein Tag ohne Freigabedokument ist keine
Baseline“). Nichts prüft es, und die Dokumente schreibt man von Hand – mit dem Risiko, dass Kennungen,
Revisionen oder Commit im Dokument nicht zum Repository passen.

## What Changes

- Neuer Befehl `python -m nachweis freigabe`: erzeugt das **Freigabedokument** mit dem vollständigen
  Anforderungsstand (Kennung, Revision, Titel, Text, Szenarien), Projekt, Baseline-Bezeichnung, Commit und
  Unterschriftsfeld. Gibt es eine frühere Baseline, stehen die Änderungen ihr gegenüber mit darin.
- **Freigabedatensatz** unter `freigaben/`: Je Baseline eine TOML-Datei mit Baseline, Commit, Datum,
  freigegeben von und dem unterschriebenen Dokument (PDF oder Mail) daneben.
- `python -m nachweis pruefen` meldet jeden Tag `baseline/*` ohne passenden Freigabedatensatz, mit
  abweichendem Commit oder ohne das genannte Dokument.
- Neuer Befehl `python -m nachweis aenderungen --von <stand> [--bis <stand>]`: erzeugt das
  **Änderungsprotokoll** (neu, geändert, entfallen) als HTML und CSV. Eine Textänderung ohne
  Revisionssprung wird gesondert ausgewiesen.
- Neuer Befehl `python -m nachweis abnahme`: erzeugt das **Abnahmeprotokoll** und im selben Lauf die
  Nachweismatrix. Nicht erfüllte und nicht geprüfte Anforderungen stehen als offene Punkte darin; dazu
  Felder für weitere Mängel, die Abnahmeerklärung und die Unterschriften beider Seiten.
- Die CI holt die volle Historie mit Tags, damit Prüfung und Matrix die Baselines sehen.

## Capabilities

### New Capabilities
- `abnahmeunterlagen`: Erzeugt Freigabedokument, Änderungsprotokoll und Abnahmeprotokoll aus dem
  Repository und prüft, dass jede Baseline durch eine Freigabe belegt ist.

### Modified Capabilities

## Impact

- Neuer Code im Paket `nachweis`: Anforderungen eines beliebigen Git-Stands lesen, Freigabedatensätze
  prüfen, drei Dokumente ausgeben.
- `nachweis.toml` bekommt einen Abschnitt `[projekt]` (Name, Auftraggeber, Auftragnehmer).
- Neues Verzeichnis `freigaben/` in Projekten, die das Werkzeug nutzen. Es enthält unterschriebene
  Kundendokumente: Wer das Repository lesen darf, sieht sie.
- CI-Workflow: `actions/checkout` mit `fetch-depth: 0`.
- Keine neue Laufzeitabhängigkeit.
- Nicht Teil dieser Änderung: echtes PDF, digitale Signatur, Verwaltung von Mängeln über die Zeit,
  Vertragsvorlagen, ein wiederverwendbarer CI-Baustein für andere Projekte (eigener Vorschlag).
