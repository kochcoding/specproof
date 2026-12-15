"""Das Prüfzeugnis als PDF für Menschen: ``pruefzeugnis.pdf``.

Technik nach ADR 0003: ReportLab, A4 hoch, Schrift Vera aus dem Paket eingebettet, ``invariant=1``. Die PDF entsteht
aus dem Bericht desselben Laufs (``pruefzeugnis.bericht``), trägt also denselben Stand und dessen Prüfsumme.

Aufbau: Deckblatt (Stand, Prüfsumme, bei Vorbehalten der Kasten „Entwurf – nicht abnahmefähig“), Zusammenfassung,
offene Punkte, begründete Abweichungen, je Anforderung Ergebnis und Belege, Hinweise. Die Fußzeile jeder Seite
nennt Projekt, Commit und Seite; bei Vorbehalten steht davor „Entwurf“, damit keine einzelne Seite als
abnahmefähig durchgeht.
"""

from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from . import matrix
from .gestaltung import Gestaltung
from .dokumente import ENTWURF_ABNAHME, optionale_text
from .pruefzeugnis import ZUSAMMENFASSUNG

DATEI = "pruefzeugnis.pdf"
ENTWURF = "Entwurf"
SCHRIFT, FETT = "Vera", "VeraBd"
# Zeichen, die Vera nicht darstellt, ersetzt vor dem Satz (ADR 0003, Punkt 2). Ein Zeichen, das weder Vera kennt
# noch diese Tabelle ersetzt, erschiene als leeres Kästchen: Dann wächst die Tabelle.
ERSATZ = {"→": "->"}

RAND = 20 * mm
BREITE = A4[0] - 2 * RAND
GRAU = colors.HexColor("#57606a")
LINIE = colors.HexColor("#d0d7de")
ROT = colors.HexColor("#a40e26")
HINTERGRUND_ENTWURF = colors.HexColor("#fff1f0")
HINTERGRUND_KOPF = colors.HexColor("#f6f8fa")


def ersetze(text: str) -> str:
    for zeichen, ersatz in ERSATZ.items():
        text = text.replace(zeichen, ersatz)
    return text


def _schriften() -> None:
    if SCHRIFT in pdfmetrics.getRegisteredFontNames():
        return
    pdfmetrics.registerFont(TTFont(SCHRIFT, "Vera.ttf"))
    pdfmetrics.registerFont(TTFont(FETT, "VeraBd.ttf"))
    pdfmetrics.registerFontFamily(SCHRIFT, normal=SCHRIFT, bold=FETT, italic=SCHRIFT, boldItalic=FETT)


def nicht_darstellbar(text: str) -> set[str]:
    """Zeichen, die nach der Ersetzung keine Glyphe in Vera haben (Steuerzeichen ausgenommen)."""
    _schriften()
    glyphen = pdfmetrics.getFont(SCHRIFT).face.charToGlyph
    return {z for z in ersetze(text) if ord(z) >= 32 and ord(z) not in glyphen}


def _stil(name: str, **angaben) -> ParagraphStyle:
    vorgabe = {"fontName": SCHRIFT, "fontSize": 9.5, "leading": 12.5}
    return ParagraphStyle(name, **{**vorgabe, **angaben})


TITEL = _stil("titel", fontName=FETT, fontSize=22, leading=28, spaceAfter=14)
H2 = _stil("h2", fontName=FETT, fontSize=13, leading=16, spaceBefore=14, spaceAfter=6)
H3 = _stil("h3", fontName=FETT, fontSize=10.5, leading=13, spaceBefore=8, spaceAfter=2)
TEXT = _stil("text", spaceAfter=4)
ZELLE = _stil("zelle", fontSize=8, leading=10)
ZELLE_KOPF = _stil("zelle_kopf", fontName=FETT, fontSize=8, leading=10)
ANGABE = _stil("angabe", textColor=GRAU)
VERMERK = _stil("vermerk", fontName=FETT, fontSize=12, leading=15, textColor=ROT, spaceAfter=4)
GRUND = _stil("grund", leftIndent=10, bulletIndent=0, spaceAfter=2)
ERKLAERUNG = _stil("erklaerung", fontSize=8, leading=10, textColor=GRAU, spaceAfter=4)

ERKLAERUNG_BASELINE = "vom Auftraggeber freigegebener Stand der Anforderungen – das Soll"
ERKLAERUNG_COMMIT = "geprüfter Stand von Software, Tests und Nachweisen – das Ist"


def _p(text: str, stil: ParagraphStyle = TEXT) -> Paragraph:
    return Paragraph(escape(ersetze(str(text))), stil)


def _tabelle(kopf: list[str], zeilen: list[list[str]], breiten_mm: list[float | None]) -> Table:
    """Tabelle mit Kopfzeile, die auf jeder Seite wiederkehrt. Eine Breite ``None`` nimmt den Rest der Zeile; die
    festen Breiten fassen Datum, Commit und Ergebnis in Schriftgröße 8 ohne Umbruch."""
    fest = sum(b for b in breiten_mm if b is not None) * mm
    breiten = [b * mm if b is not None else BREITE - fest for b in breiten_mm]
    daten = [[_p(k, ZELLE_KOPF) for k in kopf]] + [[_p(w, ZELLE) for w in z] for z in zeilen]
    tabelle = Table(daten, colWidths=breiten, repeatRows=1, hAlign="LEFT")
    tabelle.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), HINTERGRUND_KOPF),
                ("GRID", (0, 0), (-1, -1), 0.5, LINIE),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("TOPPADDING", (0, 0), (-1, -1), 3),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
                ("LEFTPADDING", (0, 0), (-1, -1), 3),
                ("RIGHTPADDING", (0, 0), (-1, -1), 3),
            ]
        )
    )
    return tabelle


def _kennung(a: dict) -> str:
    return f"{a['kennung']}~{a['revision']}"


def _deckblatt(daten: dict) -> list:
    projekt, s = daten["projekt"], daten["stand"]
    teile: list = [_p("Prüfzeugnis", TITEL)]
    if s["vorbehalte"]:
        kasten = [_p(ENTWURF_ABNAHME, VERMERK)] + [
            Paragraph(escape(ersetze(g)), GRUND, bulletText="•") for g in s["vorbehalte"]
        ]
        rahmen = Table([[kasten]], colWidths=[BREITE])
        rahmen.setStyle(
            TableStyle(
                [
                    ("BOX", (0, 0), (-1, -1), 1.5, ROT),
                    ("BACKGROUND", (0, 0), (-1, -1), HINTERGRUND_ENTWURF),
                    ("LEFTPADDING", (0, 0), (-1, -1), 8),
                    ("TOPPADDING", (0, 0), (-1, -1), 6),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                ]
            )
        )
        teile += [rahmen, Spacer(1, 10)]
    # Baseline und Commit mit einer Erklärung darunter: Wer das Werkzeug nicht kennt, soll sehen, dass die Baseline
    # das Soll ist und der Commit das geprüfte Ist (Inspektion zu req~PRZ-0006~1).
    angaben = [
        ("Projekt", projekt["name"], None),
        ("Auftraggeber", projekt["auftraggeber"], None),
        ("Auftragnehmer", projekt["auftragnehmer"], None),
        ("Baseline", s["baseline"], ERKLAERUNG_BASELINE),
        ("Commit", s["commit"], ERKLAERUNG_COMMIT),
        ("Zeitpunkt", s["zeitpunkt"], None),
        ("Abnahmefähig", "nein – Gründe im Kasten oben" if s["vorbehalte"] else "ja", None),
        ("Erzeugt mit", daten["erzeugt_mit"], None),
    ]
    zeilen = [
        [_p(k, ANGABE), [_p(v or "nicht angegeben")] + ([_p(e, ERKLAERUNG)] if e else [])] for k, v, e in angaben
    ]
    tabelle = Table(zeilen, colWidths=[32 * mm, BREITE - 32 * mm], hAlign="LEFT")
    tabelle.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0)]))
    teile += [tabelle, Spacer(1, 10)]
    teile += [
        _p("Prüfsumme des Berichts pruefzeugnis.json aus demselben Lauf:", ANGABE),
        _p(daten["pruefsumme"], _stil("pruefsumme", fontSize=8.5, leading=11)),
        Spacer(1, 10),
        _p(
            "Dieses Prüfzeugnis zeigt, was der genannte Stand belegt hat: das Ergebnis jeder Anforderung und die "
            "Belege dazu – Tests sowie Inspektionen, Messungen, Demonstrationen und Analysen eines Prüfers. Der "
            "Bericht pruefzeugnis.json enthält dieselben Angaben für Werkzeuge; „python -m nachweis sichte "
            "pruefzeugnis.json“ prüft seine Prüfsumme."
        ),
        PageBreak(),
    ]
    return teile


def _zusammenfassung(daten: dict) -> list:
    summe = daten["zusammenfassung"]
    zeilen = [[e, str(summe[k])] for k, e in ZUSAMMENFASSUNG.items()]
    zeilen.append(["Anforderungen gesamt", str(summe["anzahl"])])
    return [_p("Zusammenfassung", H2), _tabelle(["Ergebnis", "Anzahl"], zeilen, [60, 20])]


def _offene_punkte(daten: dict) -> list:
    offen = [a for a in daten["anforderungen"] if a["ergebnis"] not in matrix.ABGESCHLOSSEN]
    teile: list = [_p("Offene Punkte", H2)]
    if not offen:
        return teile + [_p("Keine – jede Anforderung ist erfüllt, begründet nicht umgesetzt oder optional.")]
    zeilen = [[a["kennung"], str(a["revision"]), a["titel"], a["ergebnis"]] for a in offen]
    return teile + [_tabelle(["Kennung", "Revision", "Titel", "Ergebnis"], zeilen, [50, 17, None, 26])]


def _abweichungen(daten: dict) -> list:
    teile: list = [_p("Begründete Abweichungen", H2)]
    zeilen = [
        [_kennung(a), b["begruendung"], matrix.METHODEN.get(b["art"], b["art"]), b["pruefer"], b["datum"]]
        for a in daten["anforderungen"]
        if a["ergebnis"] == matrix.BEGRUENDET
        for b in a["belege"]
        if b["ergebnis"] == matrix.B_UNUMSETZBAR
    ]
    if zeilen:
        teile.append(_tabelle(["Kennung", "Begründung", "Methode", "Prüfer", "Datum"], zeilen, [50, None, 25, 22, 20]))
    else:
        teile.append(_p("Keine."))
    optional = daten["zusammenfassung"]["optional"]
    if optional:
        teile += [Spacer(1, 4), _p(optionale_text(optional) + ".")]
    return teile


def _anforderungen(daten: dict) -> list:
    teile: list = [_p("Anforderungen im Einzelnen", H2)]
    for a in daten["anforderungen"]:
        # Bereich nur mit Legende; ein Bericht der Formatversion 1 hat das Feld nicht.
        angaben = [f"Bereich: {a['bereich']}"] if a.get("bereich") else []
        angaben += [f"Verbindlichkeit: {a['stufe']}"] + (["intern"] if a["intern"] else []) + [f"Ergebnis: {a['ergebnis']}"]
        block: list = [_p(f"{_kennung(a)} – {a['titel']}", H3), _p(" · ".join(angaben))]
        if a["belege"]:
            zeilen = [
                [matrix.METHODEN.get(b["art"], b["art"]), b["name"], b["ergebnis"], b["version"], b["datum"], b["pruefer"]]
                for b in a["belege"]
            ]
            kopf = ["Art", "Name", "Ergebnis", "Version", "Datum", "Prüfer"]
            block.append(_tabelle(kopf, zeilen, [25, None, 26, 25, 20, 22]))
        else:
            block.append(_p("Keine Belege.", ANGABE))
        teile.append(KeepTogether(block))
    return teile


def _hinweise(daten: dict) -> list:
    if not daten["hinweise"]:
        return []
    return [_p("Hinweise", H2)] + [Paragraph(escape(ersetze(h)), GRUND, bulletText="•") for h in daten["hinweise"]]


def _leinwand(fusszeile: str, entwurf: bool) -> type[Canvas]:
    """Leinwand, die erst am Ende die Fußzeile mit „Seite n von m“ auf jede Seite schreibt."""

    class Leinwand(Canvas):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            self._seiten: list[dict] = []

        def showPage(self):
            self._seiten.append(dict(self.__dict__))
            self._startPage()

        def save(self):
            anzahl = len(self._seiten)
            for zustand in self._seiten:
                self.__dict__.update(zustand)
                links = RAND
                if entwurf:
                    self.setFont(FETT, 8)
                    self.setFillColor(ROT)
                    self.drawString(links, 12 * mm, ENTWURF)
                    links += pdfmetrics.stringWidth(ENTWURF + "  ", FETT, 8)
                self.setFont(SCHRIFT, 8)
                self.setFillColor(GRAU)
                self.drawString(links, 12 * mm, ersetze(fusszeile))
                self.drawRightString(A4[0] - RAND, 12 * mm, f"Seite {self._pageNumber} von {anzahl}")
                super().showPage()
            super().save()

    return Leinwand


# [impl->req~PRZ-0005~2]
def schreibe(daten: dict, datei: Path, gestaltung: Gestaltung = Gestaltung()) -> Path:
    """Schreibt die PDF aus einem Bericht (``pruefzeugnis.bericht``)."""
    _schriften()
    datei.parent.mkdir(parents=True, exist_ok=True)
    projekt, s = daten["projekt"], daten["stand"]
    fusszeile = " · ".join(t for t in (projekt["name"], f"Commit {s['commit']}") if t)
    dokument = SimpleDocTemplate(
        str(datei),
        pagesize=A4,
        leftMargin=RAND,
        rightMargin=RAND,
        topMargin=RAND,
        bottomMargin=RAND + 4 * mm,
        title=ersetze(f"Prüfzeugnis {projekt['name']}".strip()),
        author="nachweis",
        creator=daten["erzeugt_mit"],
        subject=f"Commit {s['commit']}",
        invariant=1,
    )
    inhalt = [
        *_deckblatt(daten),
        *_zusammenfassung(daten),
        *_offene_punkte(daten),
        *_abweichungen(daten),
        *_anforderungen(daten),
        *_hinweise(daten),
    ]
    dokument.build(inhalt, canvasmaker=_leinwand(fusszeile, bool(s["vorbehalte"])))
    return datei
