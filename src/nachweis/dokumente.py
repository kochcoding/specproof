"""Druckfertige Dokumente als PDF: Freigabedokument und Abnahmeprotokoll (ADR 0004).

Beide teilen Satz und Gestaltung mit Prüfzeugnis und Nachweismatrix (``satz``): erste Seite mit Logos, Art,
Projekt, Parteien, Soll, Ist und Zeitpunkt; Fußzeile mit Stand und Seite, bei einem Entwurf „ENTWURF“.

- **Freigabedokument:** jede gültige Anforderung im Wortlaut, nach Bereich gruppiert, davor die Änderungen
  gegenüber der vorigen Baseline, am Ende die Freigabe mit Unterschriftsfeld des Auftraggebers.
- **Abnahmeprotokoll:** Urteil und Zählung aus der Matrix desselben Laufs, offene Punkte, begründete Abweichungen,
  Felder für weitere Mängel, die Abnahmeerklärung zum Ankreuzen und die Unterschriften beider Seiten.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib.units import mm
from reportlab.platypus import CondPageBreak, KeepTogether, PageBreak, Spacer, Table

from . import __version__, kennungen, kuerzel
from .aenderungen import Aenderungen
from .gestaltung import Gestaltung
from .matrix import BEGRUENDET, ERFUELLT, METHODEN, NICHT_ERFUELLT, OPTIONAL, Matrix
from .satz import (
    BREITE, H2, H3, KLEIN, OHNE_BEREICH, ZELLE, ZELLE_FETT, Kopf, abweichung, angekreuzt, aussagen, erste_seite,
    gruppenkopf, kacheln, kennung_text, lesbar, logos, mit_symbol, ohne_rand, p, setze, soll_ist, spalten, tabelle,
    unterschriften, urteil, wortlaut, zeitpunkt,
)
from .stand import Stand, entwurfsgrund

ENTWURF_FREIGABE = "Entwurf – nicht freigabefähig"
ENTWURF_ABNAHME = "Entwurf – nicht abnahmefähig"


@dataclass(frozen=True)
class Projekt:
    name: str = ""
    auftraggeber: str = ""
    auftragnehmer: str = ""


def ohne_markdown(text: str) -> str:
    text = re.sub(r"^#{1,6}\s+", "", text, flags=re.MULTILINE)
    return text.replace("**", "").replace("`", "")


def _kopf(art: str, projekt: Projekt, s: Stand, baseline: str, entwurf: bool, **weiteres) -> Kopf:
    return Kopf(
        art=art,
        projekt=projekt.name,
        auftraggeber=projekt.auftraggeber,
        auftragnehmer=projekt.auftragnehmer,
        baseline=baseline,
        commit=s.commit,
        tags=tuple(s.tags),
        zeitpunkt=s.zeitpunkt,
        erzeugt_mit=f"nachweis {__version__}",
        entwurf=entwurf,
        **weiteres,
    )


def _alle(anzahl: int) -> str:
    return "die eine Anforderung" if anzahl == 1 else f"alle {anzahl} Anforderungen"


# ---------------------------------------------------------------- Freigabedokument

ABSCHNITTE = (
    ("neu", "Neu"),
    ("geaendert", "Geändert"),
    ("entfallen", "Entfallen"),
    ("text_geaendert", "Text geändert, Revision gleich"),
)
_ZUSAMMENFASSUNG = {
    "neu": "neu",
    "geaendert": "geändert",
    "entfallen": "entfallen",
    "text_geaendert": "Text geändert bei gleicher Revision",
}


def aenderungen_text(a: Aenderungen) -> str:
    """„1 neu, 1 geändert, 0 entfallen, 0 Text geändert bei gleicher Revision, 3 unverändert“."""
    return ", ".join(f"{len(getattr(a, feld))} {_ZUSAMMENFASSUNG[feld]}" for feld, _ in ABSCHNITTE) + (
        f", {a.unveraendert} unverändert"
    )


def _revision(feld: str, alt: str, neu: str) -> str:
    if feld == "geaendert":
        return f"Rev. {alt} → Rev. {neu}"
    return f"Rev. {neu or alt}"


# [impl->req~ABN-0003~2]
# [impl->req~ABN-0004~2]
def _aenderungen(a: Aenderungen) -> list:
    """Neu, geändert (alte und neue Revision), entfallen und „Text geändert, Revision gleich“ je als Tabelle; die
    unveränderten nur als Zahl."""
    teile: list = [CondPageBreak(50 * mm), p(f"Änderungen gegenüber {a.von}", H2), p(aenderungen_text(a) + ".", KLEIN)]
    for feld, name in ABSCHNITTE:
        eintraege = getattr(a, feld)
        if not eintraege:
            continue
        teile += [Spacer(1, 4), p(name, H3), Spacer(1, 2)]
        if feld == "text_geaendert":
            teile.append(p(
                "Der Text hat sich geändert, die Revision nicht. Das ist bei einer reinen Umformulierung erlaubt – "
                "bitte prüfen, ob die Bedeutung gleich geblieben ist.",
                KLEIN,
            ))
        zeilen = [spalten("Kennung", "Revision", "Titel")] + [
            [p(x.kennung.removeprefix("req~"), ZELLE_FETT), p(_revision(feld, x.revision_alt, x.revision_neu), ZELLE),
             p(x.titel, ZELLE)]
            for x in eintraege
        ]
        teile.append(tabelle(zeilen, [30, 34, None]))
    return teile


def _gruppen(
    gueltig: list[kennungen.Anforderung], bereiche: dict[str, str] | None
) -> tuple[str, list[tuple[str, str, list[kennungen.Anforderung]]]]:
    """(Art der Gruppe, [(Name, Kürzel, Anforderungen)]): mit Legende nach Bereich, sonst nach Fähigkeit."""
    gruppen: dict[str, tuple[str, list[kennungen.Anforderung]]] = {}
    for a in gueltig:
        if bereiche is not None:
            kennung = kennungen.ohne_revision(a.kennungen[0])
            name = kuerzel.bereich(kennung, bereiche) or OHNE_BEREICH
            treffer = kuerzel.KURZNAME.fullmatch(kennung.removeprefix("req~"))
            kurz = treffer.group(1) if treffer and name != OHNE_BEREICH else ""
        else:
            name, kurz = a.faehigkeit, ""
        gruppen.setdefault(name, (kurz, []))[1].append(a)
    return ("Bereich" if bereiche is not None else "Fähigkeit"), [(n, k, liste) for n, (k, liste) in gruppen.items()]


def _anforderung(a: kennungen.Anforderung, bereich: str) -> list:
    t = a.teile
    kennung, revision = a.kennungen[0].rsplit("~", 1)
    merkmale = ([f"Bereich {bereich}"] if bereich else []) + [f"Stufe {a.stufe}"] + (["intern"] if a.intern else [])
    text = wortlaut(
        ohne_markdown(t.aussage),
        t.needs,
        [(ohne_markdown(s.titel), [(w, ohne_markdown(x)) for w, x in s.schritte]) for s in t.szenarien],
    )
    anfang = [p(f"{kennung_text(kennung, revision)}  {a.titel}", H3), p(" · ".join(merkmale), KLEIN), Spacer(1, 4)]
    return [CondPageBreak(35 * mm), KeepTogether(anfang + text[:1]), *text[1:], Spacer(1, 10)]


# [impl->req~ABN-0001~2]
# [impl->req~ABN-0007~1]
# [impl->req~ABN-0009~2]
# [impl->req~ABN-0012~1]
# [impl->req~EIN-0006~2]
# [impl->req~PRZ-0008~2]
def schreibe_freigabe(
    anforderungen: list[kennungen.Anforderung],
    stand: Stand,
    baseline: str,
    projekt: Projekt,
    datei: Path,
    aenderungen: Aenderungen | None = None,
    gestaltung: Gestaltung = Gestaltung(),
    bereiche: dict[str, str] | None = None,
) -> Path:
    """Das Freigabedokument als PDF. ``bereiche`` ist die Legende der Bereichskürzel; ohne sie gruppiert es nach
    Fähigkeit (Ordner der Spezifikation)."""
    gueltig = [a for a in anforderungen if len(a.kennungen) == 1]
    kopf = _kopf(
        "Freigabe des Anforderungsstands", projekt, stand, baseline, stand.entwurf,
        stand_fertig="Anforderungsstand zur Freigabe", stand_entwurf="ENTWURF – nicht freigabefähig",
    )
    art, gruppen = _gruppen(gueltig, bereiche)

    inhalt: list = [*erste_seite(kopf, bool(logos(gestaltung)))]
    if stand.entwurf:
        inhalt += [Spacer(1, 7 * mm), aussagen([(NICHT_ERFUELLT, ENTWURF_FREIGABE, entwurfsgrund(stand))])]
    inhalt += [
        Spacer(1, 7 * mm),
        soll_ist(
            kopf,
            etiketten=("ZUR FREIGABE", "STAND", "ERSTELLT AM"),
            erklaerungen=("Baseline, die der Auftraggeber freigeben soll", "Stand der Anforderungen im Repository"),
        ),
        Spacer(1, 6 * mm),
        p(
            f"Dieses Dokument führt {_alle(len(gueltig))} des Stands {stand.commit} im Wortlaut auf. Maßgeblich ist "
            "der Text im Repository zu diesem Commit."
        ),
        p(f"Anforderungen je {art}", H2),
        tabelle(
            [spalten(art, "Anforderungen")]
            + [[p(f"{k}  {n}" if k else n, ZELLE), p(len(liste), ZELLE)] for n, k, liste in gruppen]
            + [[p("Gesamt", ZELLE_FETT), p(len(gueltig), ZELLE_FETT)]],
            [None, 30],
        ),
    ]
    if aenderungen is not None:
        inhalt += [Spacer(1, 3), p(f"Gegenüber {aenderungen.von}: {aenderungen_text(aenderungen)}.", KLEIN)]
        inhalt += [PageBreak(), *_aenderungen(aenderungen)]

    inhalt.append(PageBreak())
    erste = True
    for name, kurz, liste in gruppen:
        titel = (f"<font color='#57606a'>{escape(kurz)}</font>&nbsp;&nbsp;" if kurz else "") + escape(lesbar(name))
        zellen, stil_ = gruppenkopf(titel, f"{len(liste)} Anforderung{'' if len(liste) == 1 else 'en'}", 2, 0, 0)
        balken = Table([zellen], colWidths=[BREITE - 45 * mm, 45 * mm])
        balken.setStyle(ohne_rand(*[s for s in stil_ if s[0] != "SPAN" and s[0] != "NOSPLIT"],
                                  ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                                  ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)))
        inhalt += [CondPageBreak(60 * mm), *([] if erste else [Spacer(1, 4 * mm)]), balken, Spacer(1, 4 * mm)]
        erste = False
        for a in liste:
            inhalt += _anforderung(a, name if bereiche is not None and name != OHNE_BEREICH else "")

    inhalt += [
        PageBreak(),
        p("Freigabe", H2),
        p(
            f"Der Auftraggeber gibt den oben aufgeführten Anforderungsstand ({kennungen.anzahl_text(len(gueltig))}, "
            f"Commit {stand.commit}) als Baseline {baseline} frei."
        ),
        Spacer(1, 10 * mm),
        unterschriften(["Auftraggeber"]),
    ]
    setze(datei, kopf, gestaltung, inhalt)
    return datei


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


def _alle_erfuellt(anzahl: int) -> str:
    if anzahl == 1:
        return "die Anforderung ist erfüllt"
    return f"alle {anzahl} Anforderungen sind erfüllt" if anzahl else "es gibt keine Anforderungen"


# [impl->req~ABN-0008~1]
def _abweichungen(m: Matrix) -> list:
    """Abschnitt „Begründete Abweichungen“; optionale Anforderungen nur als Anzahl."""
    teile: list = [CondPageBreak(40 * mm), p("Begründete Abweichungen", H2)]
    begruendet = [z for z in m.zeilen if z.ergebnis == BEGRUENDET]
    if not begruendet:
        teile.append(p("Keine."))
    for z in begruendet:
        for b in z.begruendungen:
            unter = f"{METHODEN.get(b.art, b.art)} {b.bezeichnung} · {b.pruefer} · {b.datum}"
            teile.append(abweichung(kennung_text(z.kennung, z.revision), z.titel, b.begruendung, unter))
    optional = m.anzahl()[OPTIONAL]
    if optional:
        teile.append(p(f"{optionale_text(optional)}.", KLEIN))
    return teile


def _maengel() -> list:
    """Tabelle für weitere Mängel: fünf leere Zeilen mit Einstufung zum Ankreuzen."""
    einstufung = Table([[angekreuzt("wesentlich", ZELLE)], [angekreuzt("unwesentlich", ZELLE)]])
    einstufung.setStyle(ohne_rand(("BOTTOMPADDING", (0, 0), (-1, -1), 2)))
    zeilen = [spalten("Nr.", "Beschreibung", "Einstufung", "Frist zur Nachbesserung")] + [
        [p(n, ZELLE), "", einstufung, ""] for n in range(1, 6)
    ]
    return [
        CondPageBreak(70 * mm),
        p("Weitere Mängel", H2),
        tabelle(zeilen, [12, None, 34, 40], [("VALIGN", (0, 1), (-1, -1), "TOP")], [None] + [16 * mm] * 5),
    ]


# [impl->req~ABN-0005~3]
# [impl->req~ABN-0006~1]
# [impl->req~ABN-0007~1]
# [impl->req~ABN-0012~1]
# [impl->req~EIN-0006~2]
# [impl->req~PRZ-0008~2]
def schreibe_abnahme(
    m: Matrix, projekt: Projekt, vorbehalte: list[str], datei: Path, gestaltung: Gestaltung = Gestaltung()
) -> Path:
    s = m.stand
    kopf = _kopf("Abnahmeprotokoll", projekt, s, s.baseline, bool(vorbehalte))
    anzahl = m.anzahl()
    am, _ = zeitpunkt(s.zeitpunkt)
    inhalt: list = [
        *erste_seite(kopf, bool(logos(gestaltung))),
        Spacer(1, 9 * mm),
        urteil(anzahl, vorbehalte, s.baseline),
        Spacer(1, 7 * mm),
        soll_ist(kopf),
        Spacer(1, 6 * mm),
        p(f"Ergebnis je Anforderung ({kennungen.anzahl_text(len(m.zeilen))})", H2),
        kacheln(anzahl),
        Spacer(1, 3),
        p(f"Grundlage ist die Nachweismatrix aus demselben Lauf ({kopf.ist}, {am}).", KLEIN),
        CondPageBreak(40 * mm),
        p("Offene Punkte aus der Nachweismatrix", H2),
    ]
    offen = m.offene()
    if offen:
        zeilen = [spalten("Kennung", "Anforderung", "Ergebnis")] + [
            [p(kennung_text(z.kennung, z.revision), ZELLE_FETT), p(z.titel, ZELLE), mit_symbol(z.ergebnis)] for z in offen
        ]
        inhalt.append(tabelle(zeilen, [31, None, 41]))
    elif anzahl[ERFUELLT] == len(m.zeilen):
        inhalt.append(p(f"Keine – {_alle_erfuellt(len(m.zeilen))}."))
    else:
        inhalt.append(p("Keine – jede Anforderung ist erfüllt, begründet nicht umgesetzt oder optional."))
    inhalt += _abweichungen(m)
    inhalt += _maengel()
    inhalt.append(KeepTogether([
        p("Abnahmeerklärung", H2),
        *[x for e in ERKLAERUNG for x in (angekreuzt(e), Spacer(1, 4))],
        Spacer(1, 8 * mm),
        unterschriften(["Auftraggeber", "Auftragnehmer"]),
    ]))
    setze(datei, kopf, gestaltung, inhalt)
    return datei
