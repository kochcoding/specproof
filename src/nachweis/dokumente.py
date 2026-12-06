"""Druckfertige Dokumente: Freigabedokument, Änderungsprotokoll (HTML und CSV), Abnahmeprotokoll, Export."""

from __future__ import annotations

import csv
import html
import re
from dataclasses import dataclass
from pathlib import Path

from . import __version__, kennungen
from .aenderungen import Aenderungen
from .ausgabe import _CSS, _beleg_text, _klasse, _verlauf_text
from .matrix import BEGRUENDET, ERFUELLT, ERGEBNISSE, METHODEN, OPTIONAL, Matrix, Zeile
from .stand import Stand, entwurfsgrund

e = html.escape

ENTWURF_FREIGABE = "Entwurf – nicht freigabefähig"
ENTWURF_ABNAHME = "Entwurf – nicht abnahmefähig"
LEER = '<span class="leer"></span>'

_CSS_DOKUMENT = """
.leer { display: inline-block; min-width: 60mm; border-bottom: 1px solid #57606a; height: 1.1em; }
.faehigkeit { break-before: page; } .faehigkeit:first-of-type { break-before: auto; }
.anforderung { break-inside: avoid; border-top: 1px solid #d0d7de; padding: 6px 0; }
.anforderung h3 { font-size: 11pt; margin: 0 0 4px; } .anforderung h3 code { font-weight: 400; }
.text { white-space: pre-wrap; margin: 0; font: inherit; }
.unterschriften { display: grid; grid-template-columns: 1fr 1fr; gap: 24px; margin-top: 28px; break-inside: avoid; }
.unterschriften div p { margin: 22px 0 0; border-top: 1px solid #57606a; padding-top: 2px; color: #57606a; font-size: 9pt; }
.erklaerung p { margin: 6px 0; } .kasten { display: inline-block; width: 11px; height: 11px; border: 1px solid #1b1f24; margin-right: 8px; vertical-align: -1px; }
td.leerzeile { height: 22px; }
h2 { font-size: 13pt; margin: 18px 0 6px; }
.angaben { display: grid; grid-template-columns: max-content 1fr; gap: 2px 12px; margin: 4px 0; }
.angaben dt { color: #57606a; } .angaben dd { margin: 0; }
table.szenario { width: auto; min-width: 60%; margin: 4px 0 8px; }
table.szenario caption { text-align: left; font-weight: 600; padding: 2px 0; }
table.szenario th { width: 5.5em; background: none; font-family: ui-monospace, Consolas, monospace; }
.deckblatt { break-after: page; } .teil { break-before: page; }
.auszug { border: 2px solid #57606a; padding: 6px 10px; margin: 8px 0; font-weight: 700; }
"""

# Verlangte Nachweisarten in Worten (für Leser ohne OpenFastTrace-Kenntnis).
NACHWEISARTEN = {
    "impl": "Umsetzung",
    "utest": "automatischer Test",
    "itest": "automatischer Integrationstest",
    "negtest": "automatischer Negativtest",
    "insp": "Inspektion",
    "meas": "Messung",
    "demo": "Demonstration",
    "anal": "Analyse",
}


@dataclass(frozen=True)
class Projekt:
    name: str = ""
    auftraggeber: str = ""
    auftragnehmer: str = ""


def _wert(text: str) -> str:
    return e(text) if text else LEER


def _seite(titel: str, teile: list[str]) -> str:
    return "\n".join(
        [
            "<!DOCTYPE html>",
            '<html lang="de"><head><meta charset="utf-8">',
            f"<title>{e(titel)}</title><style>{_CSS}{_CSS_DOKUMENT}</style></head><body>",
            *teile,
            "</body></html>",
        ]
    )


# [impl->req~werkzeugversion-im-dokument~1]
def _kopf(projekt: Projekt, zeilen: list[tuple[str, str]]) -> str:
    alle = [("Projekt", projekt.name), ("Auftraggeber", projekt.auftraggeber), ("Auftragnehmer", projekt.auftragnehmer)]
    alle += zeilen
    alle.append(("Erzeugt mit", f"nachweis {__version__}"))
    return '<dl class="kopf">' + "".join(f"<dt>{e(k)}</dt><dd>{_wert(v)}</dd>" for k, v in alle) + "</dl>"


def _vermerk(text: str, gruende: list[str]) -> str:
    liste = "".join(f"<li>{e(g)}</li>" for g in gruende)
    return f'<div class="entwurf">{e(text)}<ul>{liste}</ul></div>'


def _unterschrift(rolle: str) -> str:
    return f"<div><strong>{e(rolle)}</strong><p>Ort, Datum</p><p>Name in Druckbuchstaben</p><p>Unterschrift</p></div>"


def ohne_markdown(text: str) -> str:
    text = re.sub(r"^#{1,6}\s+", "", text, flags=re.MULTILINE)
    return text.replace("**", "").replace("`", "")


def _schreibe(datei: Path, inhalt: str) -> Path:
    datei.parent.mkdir(parents=True, exist_ok=True)
    datei.write_text(inhalt, encoding="utf-8")
    return datei


def nachweisarten_in_worten(needs: tuple[str, ...]) -> str:
    return ", ".join(NACHWEISARTEN.get(n, n) for n in needs)


def _mehrzeilig(text: str) -> str:
    return f'<div class="text">{e(ohne_markdown(text))}</div>'


# [impl->req~lesbare-anforderung~1]
def anforderung_lesbar(a: kennungen.Anforderung, kopf: str = "h3", zusatz: str = "", anker: str = "") -> str:
    """Eine Anforderung ohne Markdown: Verbindlichkeit, Aussage und Nachweisarten als eigene Angaben,
    Szenarien als Tabelle mit Schlüsselwort und Text."""
    t = a.teile
    kennung, revision = a.kennungen[0].rsplit("~", 1)
    angaben = [("Verbindlichkeit", e(a.stufe)), ("Aussage", _mehrzeilig(t.aussage))]
    if t.needs:
        angaben.append(("Nachweis", e(nachweisarten_in_worten(t.needs))))
    if a.intern:
        angaben.append(("Sichtbarkeit", "intern"))
    id_angabe = f' id="{e(anker)}"' if anker else ""
    teile = [
        f'<div class="anforderung"{id_angabe}>'
        f"<{kopf}><code>{e(kennung)}</code> · Revision {e(revision)} – {e(a.titel)}</{kopf}>",
        '<dl class="angaben">' + "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in angaben) + "</dl>",
    ]
    for s in t.szenarien:
        zeilen = "".join(f"<tr><th>{e(wort)}</th><td>{e(ohne_markdown(text))}</td></tr>" for wort, text in s.schritte)
        teile.append(f'<table class="szenario"><caption>Szenario: {e(ohne_markdown(s.titel))}</caption><tbody>{zeilen}</tbody></table>')
    teile.append(zusatz)
    teile.append("</div>")
    return "".join(teile)


# ---------------------------------------------------------------- Änderungsprotokoll

_ABSCHNITTE = (
    ("neu", "Neu"),
    ("geaendert", "Geändert"),
    ("entfallen", "Entfallen"),
    ("text_geaendert", "Text geändert bei gleicher Revision"),
)
_ZUSAMMENFASSUNG = {
    "neu": "neu",
    "geaendert": "geändert",
    "entfallen": "entfallen",
    "text_geaendert": "mit geändertem Text bei gleicher Revision",
}


def _alle(anzahl: int) -> str:
    return "die <strong>eine Anforderung</strong>" if anzahl == 1 else f"alle <strong>{anzahl} Anforderungen</strong>"


def _alle_erfuellt(anzahl: int) -> str:
    if anzahl == 1:
        return "die Anforderung ist erfüllt"
    return f"alle {anzahl} Anforderungen sind erfüllt" if anzahl else "es gibt keine Anforderungen"


def _aenderungen_teile(a: Aenderungen, ueberschrift: str = "h2") -> list[str]:
    teile = [
        f"<p>Von <code>{e(a.von)}</code> bis <code>{e(a.bis)}</code>: "
        + ", ".join(f"{len(getattr(a, feld))} {_ZUSAMMENFASSUNG[feld]}" for feld, _ in _ABSCHNITTE)
        + f", {a.unveraendert} unverändert.</p>"
    ]
    for feld, name in _ABSCHNITTE:
        eintraege = getattr(a, feld)
        if not eintraege:
            continue
        teile.append(f"<{ueberschrift}>{e(name)}</{ueberschrift}>")
        if feld == "text_geaendert":
            teile.append(
                "<p>Der Text hat sich geändert, die Revision nicht. Das ist bei einer reinen Umformulierung erlaubt – "
                "bitte prüfen, ob die Bedeutung gleich geblieben ist.</p>"
            )
        teile.append("<table><thead><tr><th>Kennung</th><th>Revision</th><th>Titel</th></tr></thead><tbody>")
        for x in eintraege:
            revision = " → ".join(r for r in (x.revision_alt, x.revision_neu) if r)
            if feld == "text_geaendert":
                revision = x.revision_neu
            teile.append(f'<tr><td class="k">{e(x.kennung)}</td><td>{e(revision)}</td><td>{e(x.titel)}</td></tr>')
        teile.append("</tbody></table>")
    return teile


# [impl->req~aenderungen-zwischen-staenden~1]
def schreibe_aenderungen(a: Aenderungen, ordner: Path, projekt: Projekt) -> tuple[Path, Path]:
    titel = "Änderungsprotokoll"
    teile = [f"<h1>{titel}</h1>", _kopf(projekt, [("Von", a.von), ("Bis", a.bis)]), *_aenderungen_teile(a)]
    html_datei = _schreibe(ordner / "aenderungen.html", _seite(titel, teile))
    csv_datei = ordner / "aenderungen.csv"
    with csv_datei.open("w", encoding="utf-8-sig", newline="") as f:
        schreiber = csv.writer(f, delimiter=";")
        schreiber.writerow(["Änderung", "Kennung", "Revision alt", "Revision neu", "Titel"])
        for feld, name in _ABSCHNITTE:
            for x in getattr(a, feld):
                schreiber.writerow([name, x.kennung, x.revision_alt, x.revision_neu, x.titel])
    return html_datei, csv_datei


# ---------------------------------------------------------------- Freigabedokument


# [impl->req~freigabe-dokument~1]
# [impl->req~entwurf-begruendet~1]
def schreibe_freigabe(
    anforderungen: list[kennungen.Anforderung],
    stand: Stand,
    baseline: str,
    projekt: Projekt,
    datei: Path,
    aenderungen: Aenderungen | None = None,
) -> Path:
    titel = "Freigabe des Anforderungsstands"
    gueltig = [a for a in anforderungen if len(a.kennungen) == 1]
    faehigkeiten: dict[str, list[kennungen.Anforderung]] = {}
    for a in gueltig:
        faehigkeiten.setdefault(a.faehigkeit, []).append(a)

    teile = [f"<h1>{e(titel)}</h1>"]
    if stand.entwurf:
        teile.append(_vermerk(ENTWURF_FREIGABE, [entwurfsgrund(stand)]))
    teile.append(_kopf(projekt, [("Baseline", baseline), ("Commit", stand.commit), ("Erstellt", stand.zeitpunkt)]))
    teile.append(
        f"<p>Dieses Dokument führt {_alle(len(gueltig))} des Stands <code>{e(stand.commit)}</code> "
        "im Wortlaut auf. Maßgeblich ist der Text im Repository zu diesem Commit.</p>"
    )
    teile.append("<h2>Inhalt</h2><ul>")
    teile += [f'<li><a href="#f-{e(name)}">{e(name)}</a> ({len(liste)})</li>' for name, liste in faehigkeiten.items()]
    if aenderungen is not None:
        teile.append(f'<li><a href="#aenderungen">Änderungen gegenüber {e(aenderungen.von)}</a></li>')
    teile.append('<li><a href="#freigabe">Freigabe</a></li></ul>')

    if aenderungen is not None:
        teile.append(f'<h2 id="aenderungen">Änderungen gegenüber {e(aenderungen.von)}</h2>')
        teile += _aenderungen_teile(aenderungen, "h3")

    for name, liste in faehigkeiten.items():
        teile.append(f'<section class="faehigkeit" id="f-{e(name)}"><h2>{e(name)}</h2>')
        teile += [anforderung_lesbar(a) for a in liste]
        teile.append("</section>")

    teile.append(
        f'<section class="erklaerung" id="freigabe"><h2>Freigabe</h2><p>Der Auftraggeber gibt den oben aufgeführten '
        f"Anforderungsstand ({kennungen.anzahl_text(len(gueltig))}, Commit <code>{e(stand.commit)}</code>) als Baseline "
        f"<code>{e(baseline)}</code> frei.</p>"
        f'<div class="unterschriften">{_unterschrift("Auftraggeber")}</div></section>'
    )
    return _schreibe(datei, _seite(titel, teile))


# ---------------------------------------------------------------- Abnahmeprotokoll

ERKLAERUNG = (
    "Abnahme erteilt.",
    "Abnahme erteilt; die aufgeführten Mängel werden nachgebessert.",
    "Abnahme verweigert wegen der aufgeführten wesentlichen Mängel.",
)


def optionale_text(anzahl: int) -> str:
    if anzahl == 1:
        return "1 optionale Anforderung nicht umgesetzt"
    return f"{anzahl} optionale Anforderungen nicht umgesetzt"


# [impl->req~abweichungen-im-protokoll~1]
def _abweichungen(m: Matrix) -> list[str]:
    """Abschnitt „Begründete Abweichungen“; optionale Anforderungen nur als Anzahl."""
    begruendet = [z for z in m.zeilen if z.ergebnis == BEGRUENDET]
    teile = ["<h2>Begründete Abweichungen</h2>"]
    if begruendet:
        teile.append(
            "<table><thead><tr><th>Kennung</th><th>Titel</th><th>Begründung</th><th>Methode</th><th>Prüfer</th>"
            "<th>Datum</th></tr></thead><tbody>"
        )
        teile += [
            f'<tr><td class="k">{e(z.kennung)}~{e(z.revision)}</td><td>{e(z.titel)}</td><td>{e(b.begruendung)}</td>'
            f"<td>{e(METHODEN.get(b.art, b.art))}</td><td>{e(b.pruefer)}</td><td>{e(b.datum)}</td></tr>"
            for z in begruendet
            for b in z.begruendungen
        ]
        teile.append("</tbody></table>")
    else:
        teile.append("<p>Keine.</p>")
    optional = m.anzahl()[OPTIONAL]
    if optional:
        teile.append(f"<p>{e(optionale_text(optional))}.</p>")
    return teile


# [impl->req~abnahmeprotokoll~1]
# [impl->req~abnahme-vorbehalt~1]
def schreibe_abnahme(
    m: Matrix, projekt: Projekt, vorbehalte: list[str], datei: Path, matrix_datei: str = "nachweismatrix.html"
) -> Path:
    titel = "Abnahmeprotokoll"
    s = m.stand
    anzahl = m.anzahl()
    teile = [f"<h1>{titel}</h1>"]
    if vorbehalte:
        teile.append(_vermerk(ENTWURF_ABNAHME, vorbehalte))
    teile.append(_kopf(projekt, [("Baseline", s.baseline), ("Commit", s.commit), ("Erstellt", s.zeitpunkt)]))
    teile.append(
        f"<p>Grundlage ist die Nachweismatrix <code>{e(matrix_datei)}</code> aus demselben Lauf "
        f"(Commit <code>{e(s.commit)}</code>, erstellt {e(s.zeitpunkt)}).</p>"
        f'<div class="summe"><strong>{kennungen.anzahl_text(len(m.zeilen))}:</strong> '
        + "".join(f'<span class="{_klasse(x)}">{anzahl[x]} {e(x)}</span>' for x in ERGEBNISSE)
        + "</div>"
    )

    offen = m.offene()
    teile.append("<h2>Offene Punkte aus der Nachweismatrix</h2>")
    if offen:
        teile.append("<table><thead><tr><th>Kennung</th><th>Revision</th><th>Titel</th><th>Ergebnis</th></tr></thead><tbody>")
        teile += [
            f'<tr><td class="k">{e(z.kennung)}</td><td>{e(z.revision)}</td><td>{e(z.titel)}</td>'
            f'<td class="{_klasse(z.ergebnis)}">{e(z.ergebnis)}</td></tr>'
            for z in offen
        ]
        teile.append("</tbody></table>")
    elif anzahl[ERFUELLT] == len(m.zeilen):
        teile.append(f"<p>Keine – {_alle_erfuellt(len(m.zeilen))}.</p>")
    else:
        teile.append("<p>Keine – jede Anforderung ist erfüllt, begründet nicht umgesetzt oder optional.</p>")
    teile += _abweichungen(m)

    teile.append(
        "<h2>Weitere Mängel</h2><table><thead><tr><th>Nr.</th><th>Beschreibung</th><th>Einstufung</th>"
        "<th>Frist zur Nachbesserung</th></tr></thead><tbody>"
    )
    einstufung = '<span class="kasten"></span>wesentlich<br><span class="kasten"></span>unwesentlich'
    teile += [
        f'<tr><td class="leerzeile">{n}</td><td></td><td>{einstufung}</td><td></td></tr>' for n in range(1, 6)
    ]
    teile.append("</tbody></table>")

    teile.append('<section class="erklaerung"><h2>Abnahmeerklärung</h2>')
    teile += [f'<p><span class="kasten"></span>{e(x)}</p>' for x in ERKLAERUNG]
    teile.append(
        f'<div class="unterschriften">{_unterschrift("Auftraggeber")}{_unterschrift("Auftragnehmer")}</div></section>'
    )
    return _schreibe(datei, _seite(titel, teile))


# ---------------------------------------------------------------- Export

AUSZUG = "Auszug ohne interne Anforderungen"


def _anker(a: kennungen.Anforderung) -> str:
    return "a-" + kennungen.ohne_revision(a.kennungen[0]).replace("~", "-")


def _anhang_zusatz(z: Zeile | None) -> str:
    if z is None:
        return ""
    angaben = [("Ergebnis", f'<span class="{_klasse(z.ergebnis)}">{e(z.ergebnis)}</span>')]
    belege = [b for b in z.belege if b not in z.begruendungen]
    if belege or z.hinweis:
        liste = "".join(f"<li>{e(_beleg_text(b))}</li>" for b in belege)
        liste += f"<li><em>{e(z.hinweis)}</em></li>" if z.hinweis else ""
        angaben.append(("Belege", f"<ul>{liste}</ul>"))
    if z.verlauf:
        angaben.append(("Verlauf", "<ul>" + "".join(f"<li>{e(_verlauf_text(b))}</li>" for b in z.verlauf) + "</ul>"))
    for b in z.begruendungen:
        angaben.append(
            (
                "Begründung",
                f"{e(b.begruendung)}<br><small>{e(METHODEN.get(b.art, b.art))}: {e(b.bezeichnung)} · "
                f"{e(b.pruefer)} · {e(b.datum)}</small>",
            )
        )
    return '<dl class="angaben">' + "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in angaben) + "</dl>"


# [impl->req~export~1]
# [impl->req~export-filter~1]
# [impl->req~lesbare-anforderung~1]
def schreibe_export(
    m: Matrix,
    anforderungen: list[kennungen.Anforderung],
    projekt: Projekt,
    vorbehalte: list[str],
    datei: Path,
    titel: str = "Anforderungen und Nachweise",
    ohne_intern: bool = False,
    matrix_datei: str = "nachweismatrix.html",
) -> Path:
    """Ein zusammenhängendes Dokument aus Deckblatt, Übersicht je Fähigkeit, Tabelle und Anhang.

    Mit ``ohne_intern`` fehlen Anforderungen mit ``Sichtbarkeit: intern`` überall; das Deckblatt sagt das, nennt aber
    keine Anzahl (sonst verrät der Auszug, dass es interne Anforderungen gibt und wie viele).
    """
    s = m.stand
    zeilen = {z.kennung: z for z in m.zeilen}
    eintraege = [
        (a, zeilen.get(kennungen.ohne_revision(a.kennungen[0]))) for a in anforderungen if len(a.kennungen) == 1
    ]
    if ohne_intern:
        eintraege = [(a, z) for a, z in eintraege if not a.intern]
    faehigkeiten: dict[str, list[tuple[kennungen.Anforderung, Zeile | None]]] = {}
    for a, z in eintraege:
        faehigkeiten.setdefault(a.faehigkeit, []).append((a, z))

    def zaehle(liste: list[tuple[kennungen.Anforderung, Zeile | None]]) -> list[int]:
        return [sum(1 for _, z in liste if z is not None and z.ergebnis == x) for x in ERGEBNISSE]

    # Deckblatt
    teile = [f'<section class="deckblatt"><h1>{e(titel)}</h1>']
    if vorbehalte:
        teile.append(_vermerk(ENTWURF_ABNAHME, vorbehalte))
    if ohne_intern:
        teile.append(f'<div class="auszug">{AUSZUG}</div>')
    teile.append(_kopf(projekt, [("Baseline", s.baseline), ("Commit", s.commit), ("Erstellt", s.zeitpunkt)]))
    teile.append(
        f"<p>Dieses Dokument führt {_alle(len(eintraege))} mit ihren Nachweisen auf. Grundlage ist die Nachweismatrix "
        f"<code>{e(matrix_datei)}</code> aus demselben Lauf.</p>"
        '<h2>Inhalt</h2><ul><li><a href="#uebersicht">Übersicht je Fähigkeit</a></li>'
        '<li><a href="#tabelle">Anforderungen</a></li><li><a href="#anhang">Anhang: Anforderungen im Einzelnen</a></li>'
        "</ul></section>"
    )

    # Übersicht je Fähigkeit
    kopf = "".join(f"<th>{e(x)}</th>" for x in ERGEBNISSE)
    teile.append(
        f'<section class="teil" id="uebersicht"><h2>Übersicht je Fähigkeit</h2><table class="uebersicht"><thead><tr>'
        f"<th>Fähigkeit</th><th>Anforderungen</th>{kopf}</tr></thead><tbody>"
    )
    for name, liste in faehigkeiten.items():
        werte = "".join(f"<td>{n}</td>" for n in zaehle(liste))
        teile.append(f'<tr><td><a href="#f-{e(name)}">{e(name)}</a></td><td>{len(liste)}</td>{werte}</tr>')
    summe = "".join(f"<td>{n}</td>" for n in zaehle(eintraege))
    teile.append(f"</tbody><tfoot><tr><th>Gesamt</th><th>{len(eintraege)}</th>{summe}</tr></tfoot></table></section>")

    # Tabelle aller Anforderungen
    teile.append(
        '<section class="teil" id="tabelle"><h2>Anforderungen</h2><table class="anforderungen"><thead><tr>'
        "<th>Kennung</th><th>Titel</th><th>Verbindlichkeit</th><th>Aussage</th><th>Nachweis</th><th>Ergebnis</th>"
        "</tr></thead><tbody>"
    )
    for a, z in eintraege:
        ergebnis = z.ergebnis if z else ""
        teile.append(
            f'<tr><td class="k"><a href="#{_anker(a)}">{e(a.kennungen[0])}</a></td><td>{e(a.titel)}</td>'
            f"<td>{e(a.stufe)}</td><td>{_mehrzeilig(a.teile.aussage)}</td>"
            f"<td>{e(nachweisarten_in_worten(a.teile.needs))}</td>"
            f'<td class="{_klasse(ergebnis)}">{e(ergebnis)}</td></tr>'
        )
    teile.append("</tbody></table></section>")

    # Anhang je Anforderung
    teile.append('<section class="teil" id="anhang"><h2>Anhang: Anforderungen im Einzelnen</h2>')
    for name, liste in faehigkeiten.items():
        teile.append(f'<h3 id="f-{e(name)}">{e(name)}</h3>')
        teile += [anforderung_lesbar(a, "h4", _anhang_zusatz(z), _anker(a)) for a, z in liste]
    teile.append("</section>")
    return _schreibe(datei, _seite(titel, teile))
