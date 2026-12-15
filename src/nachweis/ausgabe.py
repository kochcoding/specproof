"""Schreibt die Nachweismatrix als druckfertiges HTML und als CSV (Excel-tauglich)."""

from __future__ import annotations

import csv
import html
from pathlib import Path

from . import __version__, kennungen
from .stand import entwurfsgrund
from .matrix import BEGRUENDET, ERFUELLT, ERGEBNISSE, NICHT_ERFUELLT, OPTIONAL, Beleg, Matrix, METHODEN, Zeile

# Neue Spalten nur hinten anfügen: Programme lesen die CSV früherer Versionen nach Spaltenposition.
SPALTEN = [
    "Kennung", "Revision", "Titel", "Methode", "Beleg", "Geprüfte Version", "Datum", "Ergebnis", "Verbindlichkeit", "Verlauf",
    "Mutation", "Bereich",
]
BEREICH = SPALTEN.index("Bereich")
ENTWURF = "Entwurf – nicht abnahmefähig"


def _beleg_text(b: Beleg) -> str:
    art = METHODEN.get(b.art, b.art)
    text = f"{art}: {b.bezeichnung} – {b.ergebnis}"
    text += f" ({b.pruefer})" if b.pruefer else ""
    return text + (f": {b.begruendung}" if b.begruendung else "")


def _verlauf_text(b: Beleg) -> str:
    art = METHODEN.get(b.art, b.art)
    return f"{art}: {b.bezeichnung} vom {b.datum} – {b.ergebnis}"


def _versionen(z: Zeile) -> list[str]:
    return sorted({b.version for b in z.belege if b.version})


def _daten(z: Zeile) -> list[str]:
    return sorted({b.datum for b in z.belege if b.datum})


def _feld(werte: list[str]) -> str:
    return " | ".join(w for w in werte if w)


def zeilen_als_text(matrix: Matrix) -> list[list[str]]:
    return [
        [
            z.kennung,
            z.revision,
            z.titel,
            ", ".join(z.methoden),
            _feld([_beleg_text(b) for b in z.belege] + ([z.hinweis] if z.hinweis else [])),
            _feld(_versionen(z)),
            _feld(_daten(z)),
            z.ergebnis,
            z.stufe,
            _feld([_verlauf_text(b) for b in z.verlauf]),
            z.mutation,
            z.bereich,
        ]
        for z in matrix.zeilen
    ]


# [impl->req~matrix-ausgabe~4]
# [impl->req~mutation-in-matrix~2]
def schreibe_csv(matrix: Matrix, datei: Path) -> None:
    datei.parent.mkdir(parents=True, exist_ok=True)
    # utf-8-sig und Semikolon: So öffnet Excel mit deutscher Einstellung die Datei direkt richtig.
    with datei.open("w", encoding="utf-8-sig", newline="") as f:
        schreiber = csv.writer(f, delimiter=";")
        schreiber.writerow(SPALTEN)
        schreiber.writerows(zeilen_als_text(matrix))


_CSS = """
@page { size: A4 landscape; margin: 14mm; }
body { font: 10pt/1.4 system-ui, -apple-system, "Segoe UI", sans-serif; color: #1b1f24; margin: 0 auto; max-width: 1200px; padding: 16px; }
h1 { font-size: 16pt; margin: 0 0 4px; }
.kopf { display: grid; grid-template-columns: max-content 1fr; gap: 2px 16px; margin: 8px 0 12px; }
.kopf dt { color: #57606a; } .kopf dd { margin: 0; font-family: ui-monospace, Consolas, monospace; }
.entwurf { border: 2px solid #b42318; color: #b42318; font-weight: 700; padding: 6px 10px; margin: 8px 0; }
.summe { margin: 8px 0 12px; } .summe span { margin-right: 16px; }
table { border-collapse: collapse; width: 100%; }
th, td { border: 1px solid #d0d7de; padding: 4px 6px; text-align: left; vertical-align: top; }
th { background: #f6f8fa; } tr { break-inside: avoid; }
td.k { font-family: ui-monospace, Consolas, monospace; white-space: nowrap; }
.e-erfuellt { color: #1a7f37; font-weight: 600; } .e-nicht-erfuellt { color: #b42318; font-weight: 700; }
.e-nicht-geprueft { color: #9a6700; font-weight: 600; }
.e-begruendet { color: #57606a; font-weight: 600; } .e-optional { color: #57606a; }
.verlauf, .mutation { color: #57606a; } .mutation li { white-space: normal; }
ul { margin: 0; padding-left: 16px; } .hinweise { margin-top: 12px; color: #57606a; }
"""


def _klasse(ergebnis: str) -> str:
    return {
        ERFUELLT: "e-erfuellt", NICHT_ERFUELLT: "e-nicht-erfuellt", BEGRUENDET: "e-begruendet", OPTIONAL: "e-optional"
    }.get(ergebnis, "e-nicht-geprueft")


# [impl->req~matrix-ausgabe~4]
# [impl->req~mutation-in-matrix~2]
# [impl->req~versionsstempel~1]
# [impl->req~werkzeugversion-im-dokument~1]
# [impl->req~entwurf-begruendet~1]
def schreibe_html(matrix: Matrix, datei: Path, titel: str = "Nachweismatrix") -> None:
    e = html.escape
    s = matrix.stand
    anzahl = matrix.anzahl()
    teile = [
        "<!DOCTYPE html>",
        '<html lang="de"><head><meta charset="utf-8">',
        f"<title>{e(titel)}</title><style>{_CSS}</style></head><body>",
        f"<h1>{e(titel)}</h1>",
    ]
    if s.entwurf:
        teile.append(f'<div class="entwurf">{ENTWURF}: {e(entwurfsgrund(s))}</div>')
    teile.append(
        '<dl class="kopf">'
        f"<dt>Baseline</dt><dd>{e(s.baseline)}</dd>"
        f"<dt>Geprüfter Commit</dt><dd>{e(s.commit)}</dd>"
        f"<dt>Erstellt</dt><dd>{e(s.zeitpunkt)}</dd>"
        f"<dt>Erzeugt mit</dt><dd>nachweis {e(__version__)}</dd></dl>"
    )
    teile.append(
        f'<div class="summe"><strong>{kennungen.anzahl_text(len(matrix.zeilen))}:</strong> '
        + "".join(f'<span class="{_klasse(x)}">{anzahl[x]} {e(x)}</span>' for x in ERGEBNISSE)
        + "</div>"
    )
    # Die Spalte Bereich nur mit Legende: leer kostete sie in der breiten Tabelle nur Platz.
    spalten = SPALTEN if matrix.mit_bereich else SPALTEN[:BEREICH]
    teile.append("<table><thead><tr>" + "".join(f"<th>{e(c)}</th>" for c in spalten) + "</tr></thead><tbody>")
    for z in matrix.zeilen:
        belege = "".join(f"<li>{e(_beleg_text(b))}</li>" for b in z.belege)
        if z.hinweis:
            belege += f"<li><em>{e(z.hinweis)}</em></li>"
        versionen = "<br>".join(e(v) for v in _versionen(z))
        daten = "<br>".join(e(d) for d in _daten(z))
        verlauf = "".join(f"<li>{e(_verlauf_text(b))}</li>" for b in z.verlauf)
        mutation = "".join(f"<li>{e(t)}</li>" for t in z.mutation.split(" | ") if t)
        teile.append(
            "<tr>"
            f'<td class="k">{e(z.kennung)}</td><td>{e(z.revision)}</td><td>{e(z.titel)}</td>'
            f"<td>{e(', '.join(z.methoden))}</td><td><ul>{belege}</ul></td>"
            f'<td class="k">{versionen}</td><td>{daten}</td>'
            f'<td class="{_klasse(z.ergebnis)}">{e(z.ergebnis)}</td>'
            f'<td class="k">{e(z.stufe)}</td><td class="verlauf"><ul>{verlauf}</ul></td>'
            f'<td class="mutation"><ul>{mutation}</ul></td>'
            + (f"<td>{e(z.bereich)}</td>" if matrix.mit_bereich else "")
            + "</tr>"
        )
    teile.append("</tbody></table>")
    if matrix.hinweise:
        teile.append('<div class="hinweise"><strong>Hinweise</strong><ul>')
        teile += [f"<li>{e(h)}</li>" for h in matrix.hinweise]
        teile.append("</ul></div>")
    teile.append("</body></html>")
    datei.parent.mkdir(parents=True, exist_ok=True)
    datei.write_text("\n".join(teile), encoding="utf-8")
