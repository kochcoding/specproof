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

Drei Ergänzungen zu den beiden Werkzeugen:

1. OpenSpec kennt keine festen Kennungen (es erkennt Anforderungen am Namen der Überschrift). Deshalb trägt
   jede Anforderung eine OpenFastTrace-Kennung, und die Prüfung setzt das durch.
2. OpenFastTrace prüft nur, ob ein Beleg verknüpft ist, nicht ob er bestanden hat, und kennt keine
   manuellen Belege mit Prüfer und Datum. Das ergänzt der Nachweisgenerator.
3. Für Baseline-Freigabe, Änderungs- und Abnahmeprotokoll braucht es feste Vorlagen.

Das Werkzeug weist seine eigenen Anforderungen nach (`openspec/specs/`), statt an einem erfundenen
Musterprojekt erprobt zu werden. Andere Projekte binden es ein.

## Betrachtete Alternativen

Stand der Angaben: Dezember 2026.

| Alternative | Warum nicht |
|---|---|
| StrictDoc | Stärkste Kundendokumente (PDF, Excel, ReqIF), aber eigenes Format statt Markdown, Testergebnis-Import und Versionsvergleich noch experimentell, sehr hohes Änderungstempo. Naheliegende Alternative, wenn ein Auftraggeber ReqIF oder Excel verlangt. |
| TRLC + LOBSTER | Liest Testergebnisse; ein fehlender Teststatus gilt als bestanden und muss für Kundennachweise eigens ausgeschlossen werden ([Schemas](https://github.com/bmw-software-engineering/lobster/blob/main/documentation/schemas.md)). |
| Sphinx-Needs | Sehr umfangreich, aber aufwendig einzurichten; ReqIF-Austausch nur über eine kostenpflichtige Erweiterung ([Übersicht](https://x-as-code.useblocks.com/reference/index.html)). |
| GitHub Spec Kit, Kiro, BMAD | Kein Ersatz für OpenSpec als lebender Katalog; Kiro bindet an einen Anbieter. |
| ReqView, Azure DevOps, Jira + Xray, Polarion | Kommerzielle Werkzeuge mit eigenem Datenformat oder eigener Datenbank und Lizenzkosten je Nutzer; lohnen sich, wenn ein Auftraggeber es verlangt oder viele ohne Git-Kenntnisse mitschreiben. |

## Folgen

- Lizenzkosten: keine (OpenSpec MIT, OpenFastTrace GPL-3.0 als eigenständiges Programm).
- Das Austauschformat von OpenFastTrace kann sich mit einer neuen Hauptversion ändern; das Lesen seiner
  Ausgabe ist deshalb an einer Stelle gekapselt (`oft.lies_aspec`).
- OpenSpec entwickelt sich schnell; die Version ist festgelegt und wird bewusst angehoben.
