"""Schreibt die Nachweismatrix als PDF im Querformat und als CSV (Excel-tauglich)."""

from __future__ import annotations

import csv
from pathlib import Path

from reportlab.lib.units import mm
from reportlab.platypus import CondPageBreak, Paragraph, Spacer
from xml.sax.saxutils import escape

from . import __version__, kennungen
from .dokumente import ENTWURF_ABNAHME, Projekt
from .gestaltung import Gestaltung
from .matrix import NICHT_ERFUELLT, Beleg, Matrix, METHODEN, Zeile
from .satz import (
    BREITE_QUER, FETT, GRAU, H2, KLEIN, PUNKT, QUER, Kopf, aussagen, erste_seite, kacheln, kennung_text, lesbar, logos, mit_symbol,
    p, setze, soll_ist, stil, tabelle,
)

# Neue Spalten nur hinten anfügen: Programme lesen die CSV früherer Versionen nach Spaltenposition.
SPALTEN = [
    "Kennung", "Revision", "Titel", "Methode", "Beleg", "Geprüfte Version", "Datum", "Ergebnis", "Verbindlichkeit", "Verlauf",
    "Mutation", "Bereich", "Kundenkennung",
]
BEREICH = SPALTEN.index("Bereich")
KUNDENKENNUNG = SPALTEN.index("Kundenkennung")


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
            ", ".join(z.kundenkennungen),
        ]
        for z in matrix.zeilen
    ]


# [impl->req~MAT-0006~6]
# [impl->req~MUT-0012~2]
# [impl->req~KUN-0005~1]
def schreibe_csv(matrix: Matrix, datei: Path) -> None:
    datei.parent.mkdir(parents=True, exist_ok=True)
    # utf-8-sig und Semikolon: So öffnet Excel mit deutscher Einstellung die Datei direkt richtig.
    with datei.open("w", encoding="utf-8-sig", newline="") as f:
        schreiber = csv.writer(f, delimiter=";")
        schreiber.writerow(SPALTEN)
        schreiber.writerows(zeilen_als_text(matrix))


ENTWURF = ENTWURF_ABNAHME
MATRIX_ZELLE = stil("matrix_zelle", fontSize=6.5, leading=8)
MATRIX_FETT = stil("matrix_fett", fontName=FETT, fontSize=6.5, leading=8)
MATRIX_GRAU = stil("matrix_grau", fontSize=6.5, leading=8, textColor=GRAU)
MATRIX_KOPF = stil("matrix_kopf", fontName=FETT, fontSize=6, leading=7.5, textColor=GRAU)
# Breiten in mm, gemessen an den längsten üblichen Werten („ABN-0001 Rev. 2“, „Integrationstest“, „2026-12-15“,
# „SHOULD NOT“, „Abnahmeunterlagen“) in 6,5 pt; None nimmt den Rest – die Spalte Beleg ist die längste.
BREITEN = {
    "Kennung": 24, "Titel": 28, "Methode": 20, "Beleg": None, "Geprüfte Version": 18.5, "Datum": 15, "Ergebnis": 23,
    "Verbindlichkeit": 17, "Verlauf": 20, "Mutation": 28, "Bereich": 25, "Kundenkennung": 22,
}
# Spaltenköpfe, die nicht in ihre Spalte passen, mit Trennstelle
KOPF_GETRENNT = {"Verbindlichkeit": "Verbind-<br/>lichkeit"}


def _zeilen(texte: list[str], art=MATRIX_ZELLE) -> Paragraph:
    return Paragraph("<br/>".join(escape(lesbar(t)) for t in texte if t), art)


# [impl->req~MAT-0006~6]
# [impl->req~MUT-0012~2]
# [impl->req~MAT-0005~3]
# [impl->req~EIN-0006~2]
# [impl->req~ABN-0007~1]
# [impl->req~ABN-0012~1]
# [impl->req~PRZ-0008~2]
# [impl->req~KUN-0005~1]
def schreibe_pdf(
    matrix: Matrix,
    datei: Path,
    titel: str = "Nachweismatrix",
    projekt: Projekt = Projekt(),
    vorbehalte: list[str] | None = None,
    gestaltung: Gestaltung = Gestaltung(),
) -> Path:
    """Die Matrix als PDF auf A4 quer: erste Seite mit Kopf und Zählung je Ergebnis, dann eine Zeile je Anforderung
    in der Reihenfolge der CSV. Kennung und Revision stehen in einer Spalte; die Spalte Bereich nur mit Legende,
    die Spalte Kundenkennung nur, wenn eine Anforderung eine trägt."""
    s = matrix.stand
    vorbehalte = list(vorbehalte or [])
    kopf = Kopf(
        art=titel or "Nachweismatrix",
        projekt=projekt.name,
        auftraggeber=projekt.auftraggeber,
        auftragnehmer=projekt.auftragnehmer,
        baseline=s.baseline,
        commit=s.commit,
        tags=tuple(s.tags),
        zeitpunkt=s.zeitpunkt,
        erzeugt_mit=f"nachweis {__version__}",
        entwurf=bool(vorbehalte),
    )
    anzahl = matrix.anzahl()
    inhalt: list = [*erste_seite(kopf, bool(logos(gestaltung)))]
    if vorbehalte:
        inhalt += [Spacer(1, 5 * mm), aussagen([(NICHT_ERFUELLT, ENTWURF, " ".join(vorbehalte))], BREITE_QUER)]
    inhalt += [
        Spacer(1, 5 * mm),
        soll_ist(kopf, BREITE_QUER),
        Spacer(1, 4 * mm),
        p(f"{kennungen.anzahl_text(len(matrix.zeilen))} je Ergebnis", H2),
        kacheln(anzahl, BREITE_QUER),
        CondPageBreak(45 * mm),
        p("Anforderungen", H2),
    ]
    # Bereich nur mit Legende, Kundenkennung nur mit Kundenkennungen: leer kosteten sie in der breiten Tabelle nur Platz.
    weglassen = {"Bereich"} - ({"Bereich"} if matrix.mit_bereich else set())
    weglassen |= set() if matrix.mit_kundenkennung else {"Kundenkennung"}
    namen = [n for n in ("Kennung", *SPALTEN[2:]) if n not in weglassen]
    zeilen: list[list] = [[Paragraph(KOPF_GETRENNT.get(n, escape(n)), MATRIX_KOPF) for n in namen]]
    for z in matrix.zeilen:
        belege = [_beleg_text(b) for b in z.belege] + ([z.hinweis] if z.hinweis else [])
        zellen = [
            p(kennung_text(z.kennung, z.revision), MATRIX_FETT),
            p(z.titel, MATRIX_ZELLE),
            p(", ".join(z.methoden), MATRIX_ZELLE),
            _zeilen(belege),
            _zeilen(_versionen(z)),
            _zeilen(_daten(z)),
            mit_symbol(z.ergebnis, MATRIX_ZELLE, 2.4 * mm),
            p(z.stufe, MATRIX_ZELLE),
            _zeilen([_verlauf_text(b) for b in z.verlauf], MATRIX_GRAU),
            _zeilen(z.mutation.split(" | "), MATRIX_GRAU),
        ]
        if matrix.mit_bereich:
            zellen.append(p(z.bereich, MATRIX_ZELLE))
        if matrix.mit_kundenkennung:
            zellen.append(p(", ".join(z.kundenkennungen), MATRIX_ZELLE))
        zeilen.append(zellen)
    breiten = [BREITEN[n] for n in namen]
    eng = [("VALIGN", (0, 1), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 2), ("RIGHTPADDING", (0, 0), (-1, -1), 2)]
    inhalt.append(tabelle(zeilen, breiten, eng, breite=BREITE_QUER))
    if matrix.hinweise:
        inhalt += [Spacer(1, 4 * mm), p("Hinweise", H2)]
        inhalt += [Paragraph(escape(lesbar(h)), PUNKT, bulletText="•") for h in matrix.hinweise]
    inhalt += [Spacer(1, 3 * mm), p("Dieselben Zeilen stehen zum Filtern und Sortieren in nachweismatrix.csv.", KLEIN)]
    setze(datei, kopf, gestaltung, inhalt, QUER)
    return datei
