"""Das Prüfzeugnis als PDF für Menschen: ``pruefzeugnis.pdf``.

Technik nach ADR 0003: ReportLab, A4 hoch, Schrift Vera aus dem Paket eingebettet, ``invariant=1``. Die PDF entsteht
aus dem Bericht desselben Laufs (``pruefzeugnis.bericht``), trägt also denselben Stand und dessen Prüfsumme. Die
Gestaltung – Logos, eigene Kopf- und Fußzeile, zwei Schalter – kommt aus ``nachweis.toml`` und ändert den Bericht
nicht (``gestaltung``).

Aufbau nach dem Muster vom 15.12.2026 (#40):

- Deckblatt: Logos, Projekt und Parteien, das Urteil in zwei Aussagen (Anforderungen abgeschlossen? Stand
  abnahmefähig?), Soll, Ist und Zeitpunkt, je Ergebnis eine Kachel, die offenen Punkte, Dokument-ID und Prüfsumme.
- Übersicht: eine Zeile je Anforderung, mit Legende nach Bereich gruppiert.
- Begründete Abweichungen, dann die Anforderungen im Einzelnen (abschaltbar), dann die Hinweise.

Kopfzeile ab Seite 2: Projekt und Abnahmefähigkeit. Fußzeile jeder Seite: bei Vorbehalten „ENTWURF“, Tags, Commit,
Dokument-ID und Seite – so geht keine einzelne Seite als abnahmefähig durch. Jedes Ergebnis steht als Wort und mit
einem Symbol, dessen Form es unterscheidet: lesbar auch schwarz-weiß gedruckt und ohne Farbsehen.
"""

from __future__ import annotations

import datetime as dt
import re
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import (
    CondPageBreak, Flowable, KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle,
)

from . import kuerzel, matrix
from .dokumente import optionale_text
from .gestaltung import Gestaltung
from .pruefzeugnis import TAG_NICHT_IM_BERICHT, ZUSAMMENFASSUNG
from .stand import KEINE_BASELINE

DATEI = "pruefzeugnis.pdf"
ENTWURF = "ENTWURF"
ENTWURF_KOPF = "ENTWURF – nicht abnahmefähig"
ABNAHMEFAEHIG_KOPF = "abnahmefähiger Stand"
SCHRIFT, FETT = "Vera", "VeraBd"
# Zeichen, die Vera nicht darstellt, ersetzt vor dem Satz (ADR 0003, Punkt 2). Ein Zeichen, das weder Vera kennt
# noch diese Tabelle ersetzt, erschiene als leeres Kästchen: Dann wächst die Tabelle.
ERSATZ = {"→": "->"}
# Kennungen in der Schreibweise von OpenFastTrace (req~SAF-0001~1) erscheinen als „SAF-0001 Rev. 1“.
KENNUNG_IM_TEXT = re.compile(r"\breq~([A-Za-z0-9](?:[A-Za-z0-9_-]|\.(?=[A-Za-z0-9]))*)(?:~(\d+))?(?![A-Za-z0-9_~-])")
HOECHSTENS_OFFEN = 8  # offene Punkte auf dem Deckblatt; alle stehen in der Übersicht
OHNE_BEREICH = "Ohne Bereich"

RAND = 18 * mm
BREITE = A4[0] - 2 * RAND
LOGO_BREITE, LOGO_HOEHE = 50 * mm, 16 * mm
SCHWARZ = colors.HexColor("#24292f")
GRAU = colors.HexColor("#57606a")
HELLGRAU = colors.HexColor("#8c959f")
LINIE = colors.HexColor("#d0d7de")
FLAECHE = colors.HexColor("#f6f8fa")
GRUPPE_FLAECHE = colors.HexColor("#e6eaef")
GRUEN = colors.HexColor("#1a7f37")
ROT = colors.HexColor("#cf222e")
OCKER = colors.HexColor("#9a6700")
BLAUGRAU = colors.HexColor("#54627a")
HINTERGRUND = {"haken": colors.HexColor("#eef8f0"), "kreuz": colors.HexColor("#fff1f0"), "ring": colors.HexColor("#fff8e5")}
RANDFARBE = {"haken": GRUEN, "kreuz": ROT, "ring": OCKER}

# Ergebnis → (Form, Farbe). Die Form allein unterscheidet schon: Haken, Kreuz, Ring, Strich, gestrichelter Ring.
SYMBOLE = {
    matrix.ERFUELLT: ("haken", GRUEN),
    matrix.NICHT_ERFUELLT: ("kreuz", ROT),
    matrix.NICHT_GEPRUEFT: ("ring", OCKER),
    matrix.BEGRUENDET: ("strich", BLAUGRAU),
    matrix.OPTIONAL: ("leer", HELLGRAU),
    matrix.B_BESTANDEN: ("haken", GRUEN),
    matrix.B_DURCHGEFALLEN: ("kreuz", ROT),
    matrix.B_KEIN_ERGEBNIS: ("ring", OCKER),
    matrix.B_UEBERSPRUNGEN: ("ring", OCKER),
    matrix.B_VERALTET: ("ring", OCKER),
    matrix.B_MEHRDEUTIG: ("ring", OCKER),
    matrix.B_UNUMSETZBAR: ("strich", BLAUGRAU),
}
UNBEKANNT = ("kreuz", ROT)  # Ein Ergebnis ohne Eintrag gilt nicht als gut.

ERKLAERUNG_BASELINE = "vom Auftraggeber freigegebener Stand der Anforderungen"
ERKLAERUNG_COMMIT = "geprüfter Stand von Software, Tests und Nachweisen"


def ersetze(text: str) -> str:
    for zeichen, ersatz in ERSATZ.items():
        text = text.replace(zeichen, ersatz)
    return text


def lesbar(text: str) -> str:
    """Text für die PDF: Kennungen in einer Schreibweise, Zeichen ohne Glyphe ersetzt."""
    return ersetze(KENNUNG_IM_TEXT.sub(lambda t: t.group(1) + (f" Rev. {t.group(2)}" if t.group(2) else ""), text))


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
    vorgabe = {"fontName": SCHRIFT, "fontSize": 9, "leading": 12}
    return ParagraphStyle(name, **{**vorgabe, **angaben})


ETIKETT = _stil("etikett", fontName=FETT, fontSize=8, leading=10, textColor=GRAU)
TITEL = _stil("titel", fontName=FETT, fontSize=24, leading=29)
UNTERTITEL = _stil("untertitel", fontSize=10, leading=13, textColor=GRAU)
H2 = _stil("h2", fontName=FETT, fontSize=12.5, leading=16, spaceBefore=12, spaceAfter=5)
H3 = _stil("h3", fontName=FETT, fontSize=10, leading=13)
TEXT = _stil("text")
KLEIN = _stil("klein", fontSize=7.5, leading=9.5, textColor=GRAU)
WERT = _stil("wert", fontName=FETT, fontSize=10.5, leading=13.5)
ZELLE = _stil("zelle", fontSize=8, leading=10)
ZELLE_FETT = _stil("zelle_fett", fontName=FETT, fontSize=8, leading=10)
KOPF = _stil("kopf", fontName=FETT, fontSize=7.5, leading=9.5, textColor=GRAU)
URTEIL = _stil("urteil", fontName=FETT, fontSize=15, leading=19)
URTEIL_TEXT = _stil("urteil_text", fontSize=8.5, leading=11)
ZAHL = _stil("zahl", fontName=FETT, fontSize=20, leading=24)
ZAHL_NULL = _stil("zahl_null", fontName=FETT, fontSize=20, leading=24, textColor=LINIE)
GRUPPE = _stil("gruppe", fontName=FETT, fontSize=10.5, leading=13)
GRUPPE_ZAHL = _stil("gruppe_zahl", fontSize=8, leading=13, textColor=GRAU, alignment=2)
PRUEFSUMME = _stil("pruefsumme", fontSize=7, leading=9.5, textColor=GRAU)
PUNKT = _stil("punkt", leftIndent=10, bulletIndent=0, spaceAfter=2)


def _p(text: object, stil: ParagraphStyle = TEXT) -> Paragraph:
    return Paragraph(escape(lesbar(str(text))), stil)


def _ohne_rand(*weitere: tuple) -> TableStyle:
    return TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        *((k, (0, 0), (-1, -1), 0) for k in ("LEFTPADDING", "RIGHTPADDING", "TOPPADDING", "BOTTOMPADDING")),
        *weitere,
    ])


# ------------------------------------------------------------------------------------------------ Symbole


class Symbol(Flowable):
    """Ergebnis als Form: voller Kreis mit Haken, Kreuz oder Strich, Ring, gestrichelter Ring."""

    def __init__(self, form: str, farbe: colors.Color, groesse: float = 3.4 * mm):
        super().__init__()
        self.form, self.farbe, self.groesse = form, farbe, groesse

    def wrap(self, *_):
        return self.groesse, self.groesse

    def draw(self):
        c, r = self.canv, self.groesse / 2
        c.saveState()
        c.setLineCap(1)
        c.setLineJoin(1)
        if self.form in ("haken", "kreuz", "strich"):
            c.setFillColor(self.farbe)
            c.circle(r, r, r, stroke=0, fill=1)
            c.setStrokeColor(colors.white)
            c.setLineWidth(r * 0.3)
            if self.form == "haken":
                pfad = c.beginPath()
                pfad.moveTo(r * 0.52, r * 1.0)
                pfad.lineTo(r * 0.88, r * 0.62)
                pfad.lineTo(r * 1.5, r * 1.36)
                c.drawPath(pfad, stroke=1, fill=0)
            elif self.form == "kreuz":
                c.line(r * 0.6, r * 0.6, r * 1.4, r * 1.4)
                c.line(r * 0.6, r * 1.4, r * 1.4, r * 0.6)
            else:
                c.line(r * 0.55, r, r * 1.45, r)
        else:
            c.setStrokeColor(self.farbe)
            c.setLineWidth(r * 0.28)
            if self.form == "leer":
                c.setDash(r * 0.35, r * 0.3)
            c.circle(r, r, r * 0.84, stroke=1, fill=0)
        c.restoreState()


# [impl->req~PRZ-0007~1]
def form(ergebnis: str) -> str:
    """Die Form des Symbols zu einem Ergebnis; ein unbekanntes bekommt das Kreuz."""
    return SYMBOLE.get(ergebnis, UNBEKANNT)[0]


# [impl->req~PRZ-0007~1]
def _symbol(ergebnis: str, groesse: float = 3.4 * mm) -> Symbol:
    gestalt, farbe = SYMBOLE.get(ergebnis, UNBEKANNT)
    return Symbol(gestalt, farbe, groesse)


def _mit_symbol(ergebnis: str, stil: ParagraphStyle = ZELLE) -> Table:
    """Symbol und Wort nebeneinander – das Wort steht immer dabei."""
    t = Table([[_symbol(ergebnis, 3 * mm), _p(ergebnis, stil)]], colWidths=[4.6 * mm, None], hAlign="LEFT")
    t.setStyle(_ohne_rand())
    return t


def _tabelle(daten: list[list], breiten_mm: list[float | None], extra: list | None = None,
             hoehen: list | None = None) -> Table:
    """Tabelle mit Kopfzeile, die auf jeder Seite wiederkehrt. Eine Breite ``None`` nimmt den Rest der Zeile."""
    fest = sum(b for b in breiten_mm if b is not None) * mm
    breiten = [b * mm if b is not None else BREITE - fest for b in breiten_mm]
    t = Table(daten, colWidths=breiten, rowHeights=hoehen, repeatRows=1, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, LINIE),
        ("LINEBELOW", (0, 0), (-1, 0), 0.9, GRAU),
        ("TOPPADDING", (0, 0), (-1, -1), 2.6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.6),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        *(extra or []),
    ]))
    return t


def _spalten(*namen: str) -> list[Paragraph]:
    return [_p(n, KOPF) for n in namen]


# ------------------------------------------------------------------------------------------------ Angaben


# [impl->req~PRZ-0005~3]
def kennung(a: dict) -> str:
    """Eine Schreibweise im ganzen Dokument: Kurzname und Revision, ohne das ``req~`` von OpenFastTrace."""
    return f"{a['kennung'].removeprefix('req~')} Rev. {a['revision']}"


# [impl->req~PRZ-0005~3]
def zeitpunkt(text: str) -> tuple[str, str]:
    """(„15.12.2026, 14:43 Uhr“, „UTC+1“) aus dem ISO-Wert; ein unlesbarer Wert bleibt, wie er ist."""
    try:
        t = dt.datetime.fromisoformat(text)
    except ValueError:
        return text, ""
    versatz = t.utcoffset()
    if versatz is None:
        return f"{t:%d.%m.%Y, %H:%M} Uhr", ""
    minuten = int(versatz.total_seconds() // 60)
    zone = "UTC"
    if minuten:
        zone += f"{'+' if minuten > 0 else '-'}{abs(minuten) // 60}" + (f":{abs(minuten) % 60:02d}" if minuten % 60 else "")
    return f"{t:%d.%m.%Y, %H:%M} Uhr", zone


def _datum(text: str) -> str:
    try:
        return f"{dt.date.fromisoformat(text):%d.%m.%Y}"
    except ValueError:
        return text


# [impl->req~PRZ-0005~3]
def dokument_id(daten: dict) -> str:
    """Die ersten zwölf Hexadezimalzeichen der Prüfsumme – in der vollen Prüfsumme wiederzufinden."""
    return str(daten["pruefsumme"]).removeprefix("sha256:")[:12]


def _tags(daten: dict) -> list[str] | None:
    """Tags des geprüften Commits; ``None`` bei Formatversion 1, die keine kennt."""
    tags = daten["stand"].get("tags")
    return None if tags is None else list(tags)


def _ist(daten: dict) -> str:
    """„v1.0.0 · Commit 4c1da1885630“ – ohne Tag nur der Commit."""
    return " · ".join([*(_tags(daten) or []), f"Commit {daten['stand']['commit']}"])


def _offen(daten: dict) -> list[dict]:
    return [a for a in daten["anforderungen"] if a["ergebnis"] not in matrix.ABGESCHLOSSEN]


def _titel(a: dict) -> str:
    return a["titel"] + (" (intern)" if a["intern"] else "")


# ------------------------------------------------------------------------------------------------ Deckblatt


# [impl->req~PRZ-0005~3]
def _urteil(daten: dict) -> Table:
    """Zwei Aussagen, getrennt: Wie steht es um die Anforderungen? Taugt der Stand zur Abnahme? Das Werkzeug
    entscheidet nicht über die Abnahme – ein abnahmefähiger Stand mit offenen Anforderungen ist möglich."""
    summe, s = daten["zusammenfassung"], daten["stand"]
    anzahl, offene = summe["anzahl"], summe["nicht_erfuellt"] + summe["nicht_geprueft"]
    zaehlung = " · ".join(f"{summe[k]} {e}" for k, e in ZUSAMMENFASSUNG.items() if summe[k])
    if offene == 0:
        anforderungen = (matrix.ERFUELLT, f"Alle {anzahl} Anforderungen abgeschlossen", zaehlung)
    else:
        schlimmstes = matrix.NICHT_ERFUELLT if summe["nicht_erfuellt"] else matrix.NICHT_GEPRUEFT
        anforderungen = (schlimmstes, f"{offene} von {anzahl} Anforderungen offen", zaehlung)
    if s["vorbehalte"]:
        stand = (matrix.NICHT_ERFUELLT, "Entwurf – nicht abnahmefähig", " ".join(s["vorbehalte"]))
    else:
        stand = (
            matrix.ERFUELLT,
            "Abnahmefähiger Stand",
            f"Die Baseline {s['baseline']} ist vom Auftraggeber freigegeben, und der geprüfte Stand ist vollständig "
            "committet.",
        )
    zeilen = [[_symbol(e, 9 * mm), [_p(kopf, URTEIL), Spacer(1, 1.5), _p(text, URTEIL_TEXT)]]
              for e, kopf, text in (anforderungen, stand)]
    stil = [
        ("LINEBELOW", (0, 0), (-1, 0), 1.5, colors.white),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
    ]
    for zeile, (ergebnis, _, _) in enumerate((anforderungen, stand)):
        gestalt = form(ergebnis)
        stil += [("BACKGROUND", (0, zeile), (-1, zeile), HINTERGRUND[gestalt]),
                 ("LINEBEFORE", (0, zeile), (0, zeile), 4, RANDFARBE[gestalt])]
    t = Table(zeilen, colWidths=[15 * mm, BREITE - 15 * mm])
    t.setStyle(TableStyle(stil))
    return t


# [impl->req~PRZ-0005~3]
def _soll_ist(daten: dict) -> Table:
    s = daten["stand"]
    soll = "keine Baseline" if s["baseline"] == KEINE_BASELINE else f"Baseline {s['baseline']}"
    tags = _tags(daten)
    if tags is None:
        zusatz = f"; {TAG_NICHT_IM_BERICHT}"
    else:
        zusatz = "" if tags else "; ohne Tag"
    datum, zone = zeitpunkt(s["zeitpunkt"])
    am = " · ".join(x for x in (f"Zeitzone {zone}" if zone else "", f"erzeugt mit {daten['erzeugt_mit']}") if x)
    spalten = [
        ("SOLL", [soll], ERKLAERUNG_BASELINE),
        ("IST", [*(tags or []), f"Commit {s['commit']}"], ERKLAERUNG_COMMIT + zusatz),
        ("GEPRÜFT AM", [datum], am),
    ]
    zellen = [[_p(e, ETIKETT), Spacer(1, 2), *[_p(w, WERT) for w in werte], Spacer(1, 1.5), _p(k, KLEIN)]
              for e, werte, k in spalten]
    t = Table([zellen], colWidths=[BREITE * 0.3, BREITE * 0.4, BREITE * 0.3])
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LINEBEFORE", (1, 0), (-1, 0), 0.5, LINIE),
        ("LEFTPADDING", (0, 0), (0, 0), 0),
        ("LEFTPADDING", (1, 0), (-1, 0), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
    ]))
    return t


def _kacheln(daten: dict) -> Table:
    summe = daten["zusammenfassung"]
    zellen = [[_p(summe[k], ZAHL if summe[k] else ZAHL_NULL), Spacer(1, 2), _mit_symbol(e)]
              for k, e in ZUSAMMENFASSUNG.items()]
    t = Table([zellen], colWidths=[BREITE / len(zellen)] * len(zellen))
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BACKGROUND", (0, 0), (-1, -1), FLAECHE),
        ("LINEBEFORE", (1, 0), (-1, 0), 2, colors.white),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    return t


# [impl->req~PRZ-0008~1]
def logos(gestaltung: Gestaltung) -> list[tuple[str, Path]]:
    """Logos für das Deckblatt mit ihrer Rolle. Zeigen beide Angaben auf Bilder mit gleichem Inhalt – ein internes
    Projekt –, erscheint es einmal und ohne Rolle."""
    bilder = [
        (rolle, datei)
        for rolle, datei in (("Auftraggeber", gestaltung.logo_auftraggeber), ("Auftragnehmer", gestaltung.logo_auftragnehmer))
        if datei is not None
    ]
    if len(bilder) == 2 and bilder[0][1].read_bytes() == bilder[1][1].read_bytes():
        return [("", bilder[1][1])]
    return bilder


# [impl->req~PRZ-0008~1]
def _parteien(projekt: dict) -> str:
    if projekt["auftraggeber"] and projekt["auftraggeber"] == projekt["auftragnehmer"]:
        return f"Auftraggeber und Auftragnehmer: {projekt['auftraggeber']}"
    angaben = [f"{k} {v}" for k, v in (("Auftraggeber", projekt["auftraggeber"]), ("Auftragnehmer", projekt["auftragnehmer"])) if v]
    return " · ".join(angaben) or "Auftraggeber und Auftragnehmer nicht angegeben"


# [impl->req~PRZ-0005~3]
def _deckblatt(daten: dict, mit_logo: bool) -> list:
    projekt = daten["projekt"]
    teile: list = [
        Spacer(1, 22 * mm if mit_logo else 4 * mm),
        _p("PRÜFZEUGNIS", ETIKETT), Spacer(1, 3),
        _p(projekt["name"] or "Projekt ohne Namen", TITEL), Spacer(1, 3),
        _p(_parteien(projekt), UNTERTITEL),
        Spacer(1, 9 * mm),
        _urteil(daten),
        Spacer(1, 7 * mm),
        _soll_ist(daten),
        Spacer(1, 6 * mm),
        _p("Ergebnis je Anforderung", H2),
        _kacheln(daten),
        _p("Offene Punkte", H2),
    ]
    offen = _offen(daten)
    if not offen:
        teile.append(_p("Keine – jede Anforderung ist erfüllt, begründet nicht umgesetzt oder optional."))
    else:
        gezeigt = offen[:HOECHSTENS_OFFEN]
        zeilen = [_spalten("Kennung", "Anforderung", "Ergebnis")] + [
            [_p(kennung(a), ZELLE_FETT), _p(_titel(a), ZELLE), _mit_symbol(a["ergebnis"])] for a in gezeigt
        ]
        teile.append(_tabelle(zeilen, [31, None, 41]))
        if len(offen) > len(gezeigt):
            teile.append(_p(f"… und {len(offen) - len(gezeigt)} weitere, alle in der Übersicht.", KLEIN))
    teile += [
        Spacer(1, 8 * mm),
        _p("ÜBER DIESES DOKUMENT", ETIKETT), Spacer(1, 2),
        _p(
            "Das Prüfzeugnis zeigt, was der genannte Stand belegt hat: das Ergebnis jeder Anforderung und die Belege "
            "dazu – automatische Tests sowie Inspektionen, Messungen, Demonstrationen und Analysen eines Prüfers. Der "
            f"Bericht pruefzeugnis.json enthält dieselben Angaben für Werkzeuge. Die Dokument-ID {dokument_id(daten)} "
            "auf jeder Seite sind die ersten zwölf Zeichen seiner Prüfsumme; „python -m nachweis sichte "
            "pruefzeugnis.json“ prüft sie.",
            KLEIN,
        ),
        Spacer(1, 2),
        _p("Prüfsumme des Berichts:", KLEIN),
        _p(daten["pruefsumme"], PRUEFSUMME),
    ]
    return teile


# ------------------------------------------------------------------------------------------------ Folgeseiten


def _gruppen(daten: dict, nach_bereich: bool) -> list[tuple[str, list[dict]]]:
    """Anforderungen je Bereich in der Reihenfolge des Berichts; ohne Bereiche oder abgeschaltet eine Gruppe."""
    anforderungen = daten["anforderungen"]
    if not nach_bereich or not any(a.get("bereich") for a in anforderungen):
        return [("", anforderungen)]
    gruppen: dict[str, list[dict]] = {}
    for a in anforderungen:
        gruppen.setdefault(a.get("bereich") or OHNE_BEREICH, []).append(a)
    return list(gruppen.items())


def _kuerzel(a: dict) -> str:
    treffer = kuerzel.KURZNAME.fullmatch(a["kennung"].removeprefix("req~"))
    return treffer.group(1) if treffer and a.get("bereich") else ""


def _testlauf(daten: dict) -> str:
    """Ein Satz zum Testlauf; Commit und Datum stehen so nicht in jeder Zeile."""
    tests = [b for a in daten["anforderungen"] for b in a["belege"] if b["art"] in matrix.AUTOMATISCH and b["version"]]
    if not tests:
        return ""
    tage = sorted({b["datum"] for b in tests if b["datum"]})
    am = f" am {', '.join(_datum(t) for t in tage)}" if tage else ""
    return f"Die automatischen Tests stammen aus dem Lauf auf {_ist(daten)}{am}."


# [impl->req~PRZ-0005~3]
# [impl->req~PRZ-0008~1]
def _uebersicht(daten: dict, nach_bereich: bool) -> list:
    gruppen = _gruppen(daten, nach_bereich)
    gruppiert = len(gruppen) > 1 or bool(gruppen[0][0])
    zeilen: list[list] = [_spalten("Kennung", "Anforderung", "Stufe", "Belege", "Ergebnis")]
    hoehen: list = [None]
    extra: list = []
    for bereich, liste in gruppen:
        if gruppiert:
            if len(zeilen) > 1:  # Luft vor jeder Gruppe außer der ersten
                extra.append(("LINEBELOW", (0, len(zeilen)), (-1, len(zeilen)), 0, colors.white))
                zeilen.append(["", "", "", "", ""])
                hoehen.append(3.5 * mm)
            i = len(zeilen)
            abgeschlossen = sum(a["ergebnis"] in matrix.ABGESCHLOSSEN for a in liste)
            kurz = _kuerzel(liste[0])
            titel = (f"<font color='#57606a'>{escape(kurz)}</font>&nbsp;&nbsp;" if kurz else "") + escape(lesbar(bereich))
            extra += [
                ("SPAN", (0, i), (2, i)), ("SPAN", (3, i), (4, i)),
                ("BACKGROUND", (0, i), (-1, i), GRUPPE_FLAECHE),
                ("LINEABOVE", (0, i), (-1, i), 1.6, SCHWARZ),
                ("TOPPADDING", (0, i), (-1, i), 5), ("BOTTOMPADDING", (0, i), (-1, i), 5),
                ("NOSPLIT", (0, i), (-1, i + 1)),  # keine Überschrift allein am Seitenende
            ]
            zaehlung = _p(f"{abgeschlossen} von {len(liste)} abgeschlossen", GRUPPE_ZAHL)
            zeilen.append([Paragraph(titel, GRUPPE), "", "", zaehlung, ""])
            hoehen.append(None)
        for a in liste:
            zeilen.append([
                _p(kennung(a), ZELLE_FETT), _p(_titel(a), ZELLE), _p(a["stufe"], ZELLE), _p(len(a["belege"]), ZELLE),
                _mit_symbol(a["ergebnis"]),
            ])
            hoehen.append(None)
    anzahl = len(daten["anforderungen"])
    satz = f"{anzahl} Anforderung{'' if anzahl == 1 else 'en'}" + (", geordnet nach Bereich." if gruppiert else ".")
    return [
        _p("Übersicht", H2),
        _p(" ".join(x for x in (satz, _testlauf(daten)) if x), KLEIN),
        Spacer(1, 3),
        _tabelle(zeilen, [31, None, 19, 13, 41], extra, hoehen),
    ]


# [impl->req~PRZ-0005~3]
def _abweichungen(daten: dict) -> list:
    eintraege = [
        (a, b) for a in daten["anforderungen"] if a["ergebnis"] == matrix.BEGRUENDET
        for b in a["belege"] if b["ergebnis"] == matrix.B_UNUMSETZBAR
    ]
    teile: list = [CondPageBreak(40 * mm), _p("Begründete Abweichungen", H2)]
    if not eintraege:
        teile.append(_p("Keine."))
    for a, b in eintraege:
        methode = matrix.METHODEN.get(b["art"], b["art"])
        teile.append(KeepTogether([
            _p(f"{kennung(a)} – {a['titel']}", H3), Spacer(1, 2),
            _p(b["begruendung"]),
            _p(f"{methode} {b['name']} · {b['pruefer']} · {b['datum']} · geprüft an {b['version']}", KLEIN),
            Spacer(1, 4),
        ]))
    optional = daten["zusammenfassung"]["optional"]
    if optional:
        teile += [Spacer(1, 2), _p(optionale_text(optional) + " – das ist kein offener Punkt.", KLEIN)]
    return teile


# [impl->req~PRZ-0005~3]
# [impl->req~PRZ-0007~1]
def _einzelheiten(daten: dict) -> list:
    teile: list = [PageBreak(), _p("Anforderungen im Einzelnen", H2)]
    for a in daten["anforderungen"]:
        # Bereich nur mit Legende; ein Bericht der Formatversion 1 hat das Feld nicht.
        merkmale = [f"Bereich {a['bereich']}"] if a.get("bereich") else []
        merkmale += [f"Stufe {a['stufe']}"] + (["intern"] if a["intern"] else [])
        kopf = Table([[_p(f"{kennung(a)}  {a['titel']}", H3), _mit_symbol(a["ergebnis"], ZELLE_FETT)]],
                     colWidths=[BREITE - 44 * mm, 44 * mm])
        kopf.setStyle(_ohne_rand(("BOTTOMPADDING", (0, 0), (-1, -1), 1)))
        block: list = [kopf, _p(" · ".join(merkmale), KLEIN), Spacer(1, 3)]
        tests = [b for b in a["belege"] if b["art"] in matrix.AUTOMATISCH]
        andere = [b for b in a["belege"] if b["art"] not in matrix.AUTOMATISCH]
        if tests:
            zeilen = [_spalten("Automatischer Test", "Ergebnis")] + [
                [_p(f"{matrix.METHODEN.get(b['art'], b['art'])}: {b['name']}", ZELLE), _mit_symbol(b["ergebnis"])]
                for b in tests
            ]
            block.append(_tabelle(zeilen, [None, 40]))
        if andere:
            if tests:
                block.append(Spacer(1, 3))
            zeilen = [_spalten("Nachweis", "Ergebnis", "Geprüft an", "Datum", "Prüfer")] + [
                [_p(f"{matrix.METHODEN.get(b['art'], b['art'])}: {b['name']}", ZELLE), _mit_symbol(b["ergebnis"]),
                 _p(b["version"], ZELLE), _p(b["datum"], ZELLE), _p(b["pruefer"], ZELLE)]
                for b in andere
            ]
            block.append(_tabelle(zeilen, [None, 33, 30, 19, 22]))
        if not a["belege"]:
            satz = " Als optionale Anforderung ohne Umsetzung ist das kein offener Punkt." if a["ergebnis"] == matrix.OPTIONAL else ""
            block.append(_p("Keine Belege." + satz, KLEIN))
        block.append(Spacer(1, 7))
        teile.append(KeepTogether(block))
    return teile


def _hinweise(daten: dict) -> list:
    if not daten["hinweise"]:
        return []
    return [_p("Hinweise", H2)] + [Paragraph(escape(lesbar(h)), PUNKT, bulletText="•") for h in daten["hinweise"]]


# ------------------------------------------------------------------------------------------------ Seiten


# [impl->req~PRZ-0005~3]
# [impl->req~PRZ-0008~1]
def _leinwand(daten: dict, gestaltung: Gestaltung, bilder: list[tuple[str, Path]]) -> type[Canvas]:
    """Leinwand, die erst am Ende Kopf- und Fußzeile mit „Seite n von m“ auf jede Seite schreibt."""
    projekt, s = daten["projekt"], daten["stand"]
    entwurf = bool(s["vorbehalte"])
    links_unten = lesbar(f"{_ist(daten)} · Dokument-ID {dokument_id(daten)}")
    kopf_links = lesbar(f"Prüfzeugnis {projekt['name']}".strip())

    class Leinwand(Canvas):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            self._seiten: list[dict] = []

        def showPage(self):
            self._seiten.append(dict(self.__dict__))
            self._startPage()

        def save(self):
            anzahl = len(self._seiten)
            breite, hoehe = A4
            for zustand in self._seiten:
                self.__dict__.update(zustand)
                seite = self._pageNumber
                # Eigene Zeilen: Klartext, eine Zeile, auf jeder Seite am Rand. Die festen Angaben bleiben.
                self.setFont(SCHRIFT, 7)
                self.setFillColor(GRAU)
                if gestaltung.kopfzeile:
                    self.drawCentredString(breite / 2, hoehe - 6.5 * mm, lesbar(gestaltung.kopfzeile))
                if gestaltung.fusszeile:
                    self.drawCentredString(breite / 2, 6.5 * mm, lesbar(gestaltung.fusszeile))
                if seite == 1:
                    self._logos(breite, hoehe)
                else:
                    self.setFont(FETT, 7.5)
                    self.setFillColor(GRAU)
                    self.drawString(RAND, hoehe - 11 * mm, kopf_links)
                    self.setFillColor(ROT if entwurf else GRAU)
                    self.drawRightString(breite - RAND, hoehe - 11 * mm, ENTWURF_KOPF if entwurf else ABNAHMEFAEHIG_KOPF)
                    self.setStrokeColor(LINIE)
                    self.setLineWidth(0.5)
                    self.line(RAND, hoehe - 12.5 * mm, breite - RAND, hoehe - 12.5 * mm)
                self.setStrokeColor(LINIE)
                self.setLineWidth(0.5)
                self.line(RAND, 14.5 * mm, breite - RAND, 14.5 * mm)
                x = RAND
                if entwurf:
                    self.setFont(FETT, 7.5)
                    self.setFillColor(ROT)
                    self.drawString(x, 10.5 * mm, ENTWURF)
                    x += pdfmetrics.stringWidth(ENTWURF + "  ", FETT, 7.5)
                self.setFont(SCHRIFT, 7.5)
                self.setFillColor(GRAU)
                self.drawString(x, 10.5 * mm, links_unten)
                self.drawRightString(breite - RAND, 10.5 * mm, f"Seite {seite} von {anzahl}")
                super().showPage()
            super().save()

        def _logos(self, breite: float, hoehe: float) -> None:
            """Jedes Logo in einem Feld von 50 × 16 mm, ohne Verzerrung: Auftraggeber links, Auftragnehmer rechts;
            ein einzelnes Logo rechts."""
            for i, (rolle, bild) in enumerate(bilder):
                rechts = i == 1 or len(bilder) == 1
                x = breite - RAND - LOGO_BREITE if rechts else RAND
                y = hoehe - RAND - LOGO_HOEHE
                self.drawImage(str(bild), x, y, LOGO_BREITE, LOGO_HOEHE, preserveAspectRatio=True,
                               anchor="e" if rechts else "w", mask="auto")
                if rolle:
                    self.setFont(SCHRIFT, 6.5)
                    self.setFillColor(HELLGRAU)
                    if rechts:
                        self.drawRightString(breite - RAND, y - 3.2 * mm, rolle.upper())
                    else:
                        self.drawString(RAND, y - 3.2 * mm, rolle.upper())

    return Leinwand


# [impl->req~PRZ-0005~3]
# [impl->req~PRZ-0008~1]
def schreibe(daten: dict, datei: Path, gestaltung: Gestaltung = Gestaltung()) -> Path:
    """Schreibt die PDF aus einem Bericht (``pruefzeugnis.bericht``) in der Gestaltung aus ``nachweis.toml``."""
    _schriften()
    datei.parent.mkdir(parents=True, exist_ok=True)
    bilder = logos(gestaltung)
    dokument = SimpleDocTemplate(
        str(datei),
        pagesize=A4,
        leftMargin=RAND,
        rightMargin=RAND,
        topMargin=RAND,
        bottomMargin=RAND + 2 * mm,
        title=lesbar(f"Prüfzeugnis {daten['projekt']['name']}".strip()),
        author="nachweis",
        creator=daten["erzeugt_mit"],
        subject=f"Commit {daten['stand']['commit']}",
        invariant=1,
    )
    inhalt = [
        *_deckblatt(daten, bool(bilder)),
        PageBreak(),
        *_uebersicht(daten, gestaltung.nach_bereich),
        *_abweichungen(daten),
        *(_einzelheiten(daten) if gestaltung.einzelheiten else []),
        *_hinweise(daten),
    ]
    dokument.build(inhalt, canvasmaker=_leinwand(daten, gestaltung, bilder))
    return datei
