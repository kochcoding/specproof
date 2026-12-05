"""Druckfertige Dokumente: Freigabedokument, Änderungsprotokoll (HTML und CSV), Abnahmeprotokoll."""

from __future__ import annotations

import csv
import html
import re
from dataclasses import dataclass
from pathlib import Path

from . import __version__, kennungen
from .aenderungen import Aenderungen
from .ausgabe import _CSS, _klasse
from .matrix import ERFUELLT, ERGEBNISSE, Matrix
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
"""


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
        for a in liste:
            kennung, revision = a.kennungen[0].rsplit("~", 1)
            teile.append(
                f'<div class="anforderung"><h3><code>{e(kennung)}</code> · Revision {e(revision)} – {e(a.titel)}</h3>'
                f'<div class="text">{e(ohne_markdown(a.text))}</div></div>'
            )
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

    offen = [z for z in m.zeilen if z.ergebnis != ERFUELLT]
    teile.append("<h2>Offene Punkte aus der Nachweismatrix</h2>")
    if offen:
        teile.append("<table><thead><tr><th>Kennung</th><th>Revision</th><th>Titel</th><th>Ergebnis</th></tr></thead><tbody>")
        teile += [
            f'<tr><td class="k">{e(z.kennung)}</td><td>{e(z.revision)}</td><td>{e(z.titel)}</td>'
            f'<td class="{_klasse(z.ergebnis)}">{e(z.ergebnis)}</td></tr>'
            for z in offen
        ]
        teile.append("</tbody></table>")
    else:
        teile.append(f"<p>Keine – {_alle_erfuellt(len(m.zeilen))}.</p>")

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
