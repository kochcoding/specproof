# ADR 0001 – Basis: OpenSpec, OpenFastTrace und eigener Nachweisgenerator

- **Status:** angenommen
- **Datum:** 04.12.2026

## Kontext

Für Kunden- und Entwicklungsprojekte (Anwendungssoftware, Embedded-Firmware, auch Projekte ohne Software)
brauchen wir einen Anforderungskatalog, kontrollierte Änderungen und am Ende einen Nachweis, dass jede
Anforderung erfüllt ist. Vorgaben: werkzeugneutral (keine Bindung an einen Anbieter oder KI-Assistenten),
Text im Git, Open Source oder günstig, wenig Aufwand für ein kleines Team.

## Entscheidung

| Baustein | Aufgabe |
|---|---|
| **OpenSpec** | Anforderungen schreiben; Änderungen als Vorschlag vor dem Code; datiertes Änderungsarchiv |
| **OpenFastTrace** | Feste Kennungen mit Revision; prüft die Kette Anforderung → Umsetzung → Test |
| **Eigenes Paket `nachweis`** | Prüft Kennungen und Vollständigkeit; erzeugt die Nachweismatrix mit Ergebnissen |

Drei Nachbesserungen gegenüber dem bloßen Einsatz der beiden Werkzeuge:

1. OpenSpec kennt keine festen Kennungen (es erkennt Anforderungen am Namen der Überschrift). Deshalb trägt
   jede Anforderung eine OpenFastTrace-Kennung, und die Prüfung setzt das durch.
2. OpenFastTrace prüft nur, ob ein Beleg verknüpft ist, nicht ob er bestanden hat, und kennt keine
   manuellen Belege mit Prüfer und Datum. Das ergänzt der Nachweisgenerator.
3. Für Baseline-Freigabe, Änderungs- und Abnahmeprotokoll braucht es feste Vorlagen.

Das Werkzeug weist seine eigenen Anforderungen nach (`openspec/specs/`), statt an einem erfundenen
Musterprojekt erprobt zu werden. Andere Projekte binden es ein.

## Betrachtete Alternativen

| Alternative | Warum nicht |
|---|---|
| StrictDoc | Stärkste Kundendokumente (PDF, Excel, ReqIF), aber eigenes Format statt Markdown, Testergebnis-Import und Versionsvergleich noch experimentell, sehr hohes Änderungstempo. **Plan B**, wenn ein Kunde ReqIF oder Excel verlangt. |
| TRLC + LOBSTER | Liest Testergebnisse, zählt einen durchgefallenen Test aber trotzdem als Abdeckung; fehlender Status gilt als „ok“. |
| Sphinx-Needs | Mächtig, aber schwer; Kundenabgleich (ReqIF) kostenpflichtig. |
| GitHub Spec Kit, Kiro, BMAD | Kein Ersatz für OpenSpec als lebender Katalog; Kiro bindet an einen Anbieter. |
| ReqView, Azure DevOps, Jira + Xray, Polarion | Daten in fremder Datenbank oder hohe Kosten; lohnt erst, wenn ein Kunde es verlangt oder viele ohne Git-Kenntnisse mitschreiben. |

Details, Quellen und Preise: [`docs/recherche/`](../recherche/).

## Folgen

- Lizenzkosten: keine (OpenSpec MIT, OpenFastTrace GPL-3.0 als eigenständiges Programm).
- Eigenaufwand (eigene Schätzung, nicht belegt): 10–15 Personentage einmalig, 1–2 je Quartal Pflege.
- OpenFastTrace 5.0 (geplant Q4 2027) ersetzt das aspec-Format; das Lesen ist an einer Stelle gekapselt.
- OpenSpec ändert sich schnell (zehn Releases in sechs Wochen bis 12/2026); die Version ist festgelegt
  und wird bewusst angehoben.
