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
"""

from __future__ import annotations

from dataclasses import dataclass, field

from . import junit, kennungen, manuell, oft
from .stand import Stand

ERFUELLT = "erfüllt"
NICHT_ERFUELLT = "nicht erfüllt"
NICHT_GEPRUEFT = "nicht geprüft"
ERGEBNISSE = (ERFUELLT, NICHT_ERFUELLT, NICHT_GEPRUEFT)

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


@dataclass(frozen=True)
class Beleg:
    art: str
    bezeichnung: str  # Testname oder Datei des Nachweisdatensatzes
    ergebnis: str
    version: str = ""
    datum: str = ""
    pruefer: str = ""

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


@dataclass
class Matrix:
    stand: Stand
    zeilen: list[Zeile] = field(default_factory=list)
    hinweise: list[str] = field(default_factory=list)

    def anzahl(self) -> dict[str, int]:
        return {e: sum(1 for z in self.zeilen if z.ergebnis == e) for e in ERGEBNISSE}


_JUNIT_ZU_BELEG = {
    junit.BESTANDEN: B_BESTANDEN,
    junit.FEHLGESCHLAGEN: B_DURCHGEFALLEN,
    junit.FEHLER: B_DURCHGEFALLEN,
    junit.UEBERSPRUNGEN: B_UEBERSPRUNGEN,
}


# [impl->req~ergebnis-durchgefallen~1]
# [impl->req~ergebnis-fehlt~1]
# [impl->req~test-zuordnung~1]
def _automatischer_beleg(abdeckung: oft.Abdeckung, ergebnisse: junit.Testergebnisse, stand: Stand) -> Beleg:
    if not abdeckung.passende_revision:
        return Beleg(abdeckung.art, abdeckung.name, B_VERALTET)
    test = ergebnisse.finde(abdeckung.name)
    if test is None:
        return Beleg(abdeckung.art, abdeckung.name, B_KEIN_ERGEBNIS)
    if isinstance(test, junit.Mehrdeutig):
        return Beleg(abdeckung.art, f"{abdeckung.name} (Gruppen: {', '.join(test.gruppen)})", B_MEHRDEUTIG)
    return Beleg(abdeckung.art, abdeckung.name, _JUNIT_ZU_BELEG[test.status], version=stand.commit, datum=test.datum)


# [impl->req~veraltete-revision~1]
def _manueller_beleg(nachweis: manuell.ManuellerNachweis, kennung: str) -> Beleg:
    if nachweis.kennung != kennung:
        return Beleg(nachweis.art, nachweis.datei.name, B_VERALTET, nachweis.version, nachweis.datum, nachweis.pruefer)
    ergebnis = B_BESTANDEN if nachweis.urteil == "bestanden" else B_DURCHGEFALLEN
    return Beleg(nachweis.art, nachweis.datei.name, ergebnis, nachweis.version, nachweis.datum, nachweis.pruefer)


# [impl->req~ergebnis-durchgefallen~1]
# [impl->req~ergebnis-fehlt~1]
# [impl->req~test-zuordnung~1]
def bewerte(verlangt: tuple[str, ...], belege: tuple[Beleg, ...]) -> str:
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
        belege += [
            _manueller_beleg(n, kennung) for n in nachweise if kennungen.ohne_revision(n.kennung) == ohne_rev
        ]
        if element and not verlangt:
            hinweis = "keine Nachweisart verlangt"

        matrix.zeilen.append(
            Zeile(
                kennung=ohne_rev,
                revision=kennung.rsplit("~", 1)[1],
                titel=a.titel,
                methoden=tuple(METHODEN.get(n, n) for n in verlangt),
                belege=tuple(belege),
                ergebnis=bewerte(verlangt, tuple(belege)),
                hinweis=hinweis,
            )
        )

    for n in nachweise:
        if kennungen.ohne_revision(n.kennung) not in bekannte:
            matrix.hinweise.append(f"{n.datei.name}: Nachweis zu unbekannter Anforderung {n.kennung}")
    return matrix
