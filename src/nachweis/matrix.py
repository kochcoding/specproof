"""Die Nachweismatrix: je Anforderung die Belege und das Ergebnis.

Ergebnisregel je Anforderung:
1. **nicht erfüllt**, wenn ein gültiger Beleg fehlgeschlagen ist;
2. sonst **nicht geprüft**, wenn
   - ein verknüpfter Test kein Ergebnis hat, übersprungen wurde oder sein Verweis mehrdeutig ist – auch wenn ein
     anderer bestanden hat,
   - für eine verlangte Nachweisart kein bestandener, gültiger Beleg vorliegt, oder
   - gar keine Nachweisart außer der Umsetzung verlangt ist;
3. sonst **erfüllt**.
Ein fehlendes Ergebnis kann so nie zu „erfüllt“ führen. Veraltete Belege zählen nicht, blockieren aber auch
nicht (alte Messprotokolle bleiben im Repository liegen; veraltete Test-Tags meldet die Prüfung).

Vorher gilt je Stufe (``Verbindlichkeit:``), wenn die Anforderung **nicht umgesetzt** ist – kein Umsetzungs- oder
Testverweis zeigt auf sie, und kein Nachweisdatensatz zur aktuellen Revision ist bestanden oder durchgefallen:
- ``SHOULD``/``SHOULD NOT`` mit Begründung („nicht umsetzbar“): **begründet nicht umgesetzt**;
- ``MAY``: **optional**.
Bei ``MUST``/``MUST NOT`` zählt eine Begründung wie ein durchgefallener Beleg. Ist eine ``SHOULD``- oder
``MAY``-Anforderung umgesetzt, gilt die Regel oben, und eine Begründung wird nur angezeigt.

Je Anforderung und Methode zählt nur der jüngste Nachweisdatensatz; ältere stehen im Verlauf.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import TYPE_CHECKING

from . import junit, kennungen, manuell, oft
from .stand import Stand

if TYPE_CHECKING:
    from .kundendokument import Abdeckung, Zuordnung

ERFUELLT = "erfüllt"
NICHT_ERFUELLT = "nicht erfüllt"
NICHT_GEPRUEFT = "nicht geprüft"
BEGRUENDET = "begründet nicht umgesetzt"
OPTIONAL = "optional"
ERGEBNISSE = (ERFUELLT, NICHT_ERFUELLT, NICHT_GEPRUEFT, BEGRUENDET, OPTIONAL)
ABGESCHLOSSEN = (ERFUELLT, BEGRUENDET, OPTIONAL)  # alles andere ist ein offener Punkt

AUTOMATISCH = {"utest", "itest", "negtest"}
OHNE_BELEG = {"impl"}  # wird von OpenFastTrace geprüft, nicht in der Matrix
METHODEN = {
    "utest": "Test",
    "itest": "Integrationstest",
    "negtest": "Negativtest",
    "insp": "Inspektion",
    "meas": "Messung",
    "demo": "Demonstration",
    "anal": "Analyse",
}

# Ergebnis eines einzelnen Belegs
B_BESTANDEN = "bestanden"
B_DURCHGEFALLEN = "nicht bestanden"
B_KEIN_ERGEBNIS = "kein Ergebnis"
B_UEBERSPRUNGEN = "übersprungen"
B_VERALTET = "veraltet"
B_MEHRDEUTIG = "mehrdeutig"
B_UNUMSETZBAR = "nicht umsetzbar"


@dataclass(frozen=True)
class Beleg:
    art: str
    bezeichnung: str  # Testname oder Datei des Nachweisdatensatzes
    ergebnis: str
    version: str = ""
    datum: str = ""
    pruefer: str = ""
    begruendung: str = ""

    @property
    def gueltig(self) -> bool:
        return self.ergebnis in (B_BESTANDEN, B_DURCHGEFALLEN)


@dataclass(frozen=True)
class Zeile:
    kennung: str
    revision: str
    titel: str
    methoden: tuple[str, ...]
    belege: tuple[Beleg, ...]
    ergebnis: str
    hinweis: str = ""
    stufe: str = kennungen.ALTE_STUFE
    verlauf: tuple[Beleg, ...] = ()  # ältere Datensätze derselben Methode; zählen nicht
    intern: bool = False
    mutation: str = ""  # Hinweis aus dem Mutationsvermerk; ändert das Ergebnis nicht
    bereich: str = ""  # aus der Legende der Bereichskürzel; leer ohne Legende
    kundenkennungen: tuple[str, ...] = ()  # aus den Zeilen ``Kundenkennung:``

    @property
    def offen(self) -> bool:
        return self.ergebnis not in ABGESCHLOSSEN

    @property
    def begruendungen(self) -> tuple[Beleg, ...]:
        return tuple(b for b in self.belege if b.ergebnis == B_UNUMSETZBAR)


@dataclass
class Matrix:
    stand: Stand
    zeilen: list[Zeile] = field(default_factory=list)
    hinweise: list[str] = field(default_factory=list)
    mit_bereich: bool = False  # das Projekt hat eine Legende der Bereichskürzel
    kundendokument: Abdeckung | None = None  # ohne Abschnitt [kundendokument] oder mit fehlerhafter Liste: None

    def anzahl(self) -> dict[str, int]:
        return {e: sum(1 for z in self.zeilen if z.ergebnis == e) for e in ERGEBNISSE}

    def offene(self) -> list[Zeile]:
        return [z for z in self.zeilen if z.offen]

    # [impl->req~KUN-0004~1]
    def nicht_aufgegriffen(self) -> list[Zuordnung]:
        """Kennungen des Kundendokuments, die keine Anforderung aufgreift: offen wie eine offene Anforderung."""
        return self.kundendokument.nicht_aufgegriffen() if self.kundendokument is not None else []

    def nicht_abgeschlossen(self) -> bool:
        """Offen ist eine Anforderung oder eine Kennung des Kundendokuments: ``--streng`` endet dann mit 1."""
        return bool(self.offene() or self.nicht_aufgegriffen())

    @property
    def mit_kundenkennung(self) -> bool:
        return any(z.kundenkennungen for z in self.zeilen)


_JUNIT_ZU_BELEG = {
    junit.BESTANDEN: B_BESTANDEN,
    junit.FEHLGESCHLAGEN: B_DURCHGEFALLEN,
    junit.FEHLER: B_DURCHGEFALLEN,
    junit.UEBERSPRUNGEN: B_UEBERSPRUNGEN,
}


# [impl->req~MAT-0001~1]
# [impl->req~MAT-0002~1]
# [impl->req~MAT-0007~1]
def _automatischer_beleg(abdeckung: oft.Abdeckung, ergebnisse: junit.Testergebnisse, stand: Stand) -> Beleg:
    if not abdeckung.passende_revision:
        return Beleg(abdeckung.art, abdeckung.name, B_VERALTET)
    test = ergebnisse.finde(abdeckung.name)
    if test is None:
        return Beleg(abdeckung.art, abdeckung.name, B_KEIN_ERGEBNIS)
    if isinstance(test, junit.Mehrdeutig):
        return Beleg(abdeckung.art, f"{abdeckung.name} (Gruppen: {', '.join(test.gruppen)})", B_MEHRDEUTIG)
    return Beleg(abdeckung.art, abdeckung.name, _JUNIT_ZU_BELEG[test.status], version=stand.commit, datum=test.datum)


_URTEIL_ZU_BELEG = {
    manuell.BESTANDEN: B_BESTANDEN,
    manuell.NICHT_BESTANDEN: B_DURCHGEFALLEN,
    manuell.NICHT_UMSETZBAR: B_UNUMSETZBAR,
}


# [impl->req~MAT-0004~1]
def _manueller_beleg(nachweis: manuell.ManuellerNachweis, kennung: str) -> Beleg:
    ergebnis = B_VERALTET if nachweis.kennung != kennung else _URTEIL_ZU_BELEG[nachweis.urteil]
    return Beleg(
        nachweis.art, nachweis.datei.name, ergebnis, nachweis.version, nachweis.datum, nachweis.pruefer, nachweis.begruendung
    )


def ist_umgesetzt(element: oft.Element | None, nachweise_aktuell: list[manuell.ManuellerNachweis]) -> bool:
    """Ein Umsetzungs- oder Testverweis zeigt auf die Anforderung (auch veraltet), oder ein zählender
    Nachweisdatensatz zur aktuellen Revision ist bestanden oder durchgefallen."""
    if element is not None and any(ab.art == "impl" or ab.art in AUTOMATISCH for ab in element.abdeckungen):
        return True
    return any(n.urteil != manuell.NICHT_UMSETZBAR for n in nachweise_aktuell)


# [impl->req~MAT-0010~1]
# [impl->req~MAT-0011~1]
def ausnahme(stufe: str, umgesetzt: bool, begruendet: bool) -> str | None:
    """BEGRUENDET oder OPTIONAL, wenn die Stufe die Anforderung ohne Umsetzung abschließt; sonst None."""
    if umgesetzt:
        return None
    if stufe in kennungen.SOLL_STUFEN and begruendet:
        return BEGRUENDET
    if stufe == kennungen.DARF_STUFE:
        return OPTIONAL
    return None


# [impl->req~MAT-0001~1]
# [impl->req~MAT-0002~1]
# [impl->req~MAT-0007~1]
# [impl->req~MAT-0012~1]
def bewerte(
    verlangt: tuple[str, ...], belege: tuple[Beleg, ...], stufe: str = kennungen.ALTE_STUFE, umgesetzt: bool = True
) -> str:
    begruendet = any(b.ergebnis == B_UNUMSETZBAR for b in belege)
    abschluss = ausnahme(stufe, umgesetzt, begruendet)
    if abschluss:
        return abschluss
    if begruendet and stufe not in kennungen.SOLL_STUFEN and stufe != kennungen.DARF_STUFE:
        return NICHT_ERFUELLT  # Eine Muss-Anforderung lässt sich nicht wegbegründen.
    if any(b.gueltig and b.ergebnis == B_DURCHGEFALLEN for b in belege):
        return NICHT_ERFUELLT
    if any(b.ergebnis in (B_KEIN_ERGEBNIS, B_UEBERSPRUNGEN, B_MEHRDEUTIG) for b in belege):
        return NICHT_GEPRUEFT
    if not verlangt:
        return NICHT_GEPRUEFT
    for art in verlangt:
        if not any(b.art == art and b.ergebnis == B_BESTANDEN for b in belege):
            return NICHT_GEPRUEFT
    return ERFUELLT


# [impl->req~MAT-0013~1]
# [impl->req~MAT-0010~1]
# [impl->req~MAT-0011~1]
def erzeuge(
    anforderungen: list[kennungen.Anforderung],
    elemente: list[oft.Element],
    ergebnisse: junit.Testergebnisse,
    nachweise: list[manuell.ManuellerNachweis],
    stand: Stand,
) -> Matrix:
    matrix = Matrix(stand=stand)
    nach_kennung = {e.kennung: e for e in elemente}
    bekannte = set()

    for a in anforderungen:
        if len(a.kennungen) != 1:
            continue  # meldet die Prüfung
        kennung = a.kennungen[0]
        ohne_rev = kennungen.ohne_revision(kennung)
        bekannte.add(ohne_rev)
        element = nach_kennung.get(kennung)
        hinweis = "" if element else "von OpenFastTrace nicht eingelesen"
        verlangt = tuple(n for n in (element.needs if element else ()) if n not in OHNE_BELEG)

        belege: list[Beleg] = []
        if element:
            belege += [
                _automatischer_beleg(ab, ergebnisse, stand) for ab in element.abdeckungen if ab.art in AUTOMATISCH
            ]
        eigene = [n for n in nachweise if kennungen.ohne_revision(n.kennung) == ohne_rev]
        aktuell, verlauf = manuell.juengste([n for n in eigene if n.kennung == kennung])
        belege += [_manueller_beleg(n, kennung) for n in eigene if n.kennung != kennung or n in aktuell]
        if element and not verlangt:
            hinweis = "keine Nachweisart verlangt"
        stufe = a.stufe

        matrix.zeilen.append(
            Zeile(
                kennung=ohne_rev,
                revision=kennung.rsplit("~", 1)[1],
                titel=a.titel,
                methoden=tuple(METHODEN.get(n, n) for n in verlangt),
                belege=tuple(belege),
                ergebnis=bewerte(verlangt, tuple(belege), stufe, ist_umgesetzt(element, aktuell)),
                hinweis=hinweis,
                stufe=stufe,
                verlauf=tuple(_manueller_beleg(n, kennung) for n in verlauf),
                intern=a.intern,
                kundenkennungen=a.kundenkennungen,
            )
        )

    for n in nachweise:
        if kennungen.ohne_revision(n.kennung) not in bekannte:
            matrix.hinweise.append(f"{n.datei.name}: Nachweis zu unbekannter Anforderung {n.kennung}")
    return matrix
