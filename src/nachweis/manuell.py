"""Liest manuelle Nachweise (Inspektion, Messung, Demonstration, Analyse) aus TOML-Dateien.

Beispiel ``nachweise/mp-01-messgenauigkeit.toml``::

    kennung = "req~messgenauigkeit~1"
    methode = "messung"
    version = "v1.1 (a3f9c2e)"
    datum   = 2026-12-03
    pruefer = "M. Muster"
    urteil  = "bestanden"
    beschreibung = "Referenzthermometer, 3 Messpunkte"

    [messwert]
    wert = 0.3
    einheit = "K"
    min = -0.5
    max = 0.5

Das Urteil „nicht umsetzbar“ belegt, dass eine Anforderung technisch nicht umsetzbar ist; dann ist
``begruendung`` Pflicht. Je Anforderung und Methode zählt nur der jüngste Datensatz (``juengste``).
"""

from __future__ import annotations

import datetime as dt
import re
import tomllib
from dataclasses import dataclass
from pathlib import Path

METHODEN = {"inspektion": "insp", "messung": "meas", "demonstration": "demo", "analyse": "anal"}
BESTANDEN = "bestanden"
NICHT_BESTANDEN = "nicht bestanden"
NICHT_UMSETZBAR = "nicht umsetzbar"
URTEILE = (BESTANDEN, NICHT_BESTANDEN, NICHT_UMSETZBAR)
# Bei mehreren Datensätzen am selben Tag zählt das schlechteste Urteil (Index klein = schlecht).
URTEIL_RANG = (NICHT_BESTANDEN, NICHT_UMSETZBAR, BESTANDEN)
PFLICHT = ("kennung", "methode", "version", "datum", "pruefer", "urteil")
KENNUNG = re.compile(r"^[a-z][a-z0-9]*~[A-Za-z0-9][A-Za-z0-9_.-]*~\d+$")


class ManuellFehler(ValueError):
    """Ein Nachweisdatensatz ist unvollständig oder ungültig."""


@dataclass(frozen=True)
class ManuellerNachweis:
    datei: Path
    kennung: str
    art: str  # insp, meas, demo, anal
    methode: str
    version: str
    datum: str
    pruefer: str
    urteil: str
    beschreibung: str = ""
    begruendung: str = ""


def _datum(wert: object, datei: Path) -> str:
    if isinstance(wert, dt.date):
        return wert.isoformat()[:10]
    if isinstance(wert, str):
        try:
            return dt.date.fromisoformat(wert.strip()).isoformat()
        except ValueError:
            pass
    raise ManuellFehler(f"{datei}: Angabe „datum“ ist kein Datum (JJJJ-MM-TT): {wert!r}")


# [impl->req~manueller-nachweis~1]
# [impl->req~begruendung-datensatz~1]
def lies_datei(datei: Path) -> ManuellerNachweis:
    try:
        with datei.open("rb") as f:
            werte = tomllib.load(f)
    except tomllib.TOMLDecodeError as fehler:
        raise ManuellFehler(f"{datei}: kein gültiges TOML: {fehler}") from None
    for angabe in PFLICHT:
        wert = werte.get(angabe)
        if wert is None or (isinstance(wert, str) and not wert.strip()):
            raise ManuellFehler(f"{datei}: Pflichtangabe „{angabe}“ fehlt")
    if not KENNUNG.match(str(werte["kennung"])):
        raise ManuellFehler(f"{datei}: „kennung“ muss die Form typ~name~revision haben: {werte['kennung']!r}")
    methode = str(werte["methode"]).strip().lower()
    if methode not in METHODEN:
        raise ManuellFehler(f"{datei}: „methode“ muss eine von {', '.join(METHODEN)} sein: {werte['methode']!r}")
    urteil = str(werte["urteil"]).strip().lower()
    if urteil not in URTEILE:
        erlaubt = ", ".join(f"„{u}“" for u in URTEILE)
        raise ManuellFehler(f"{datei}: „urteil“ muss eines von {erlaubt} sein: {werte['urteil']!r}")
    begruendung = str(werte.get("begruendung", "")).strip()
    if urteil == NICHT_UMSETZBAR and not begruendung:
        raise ManuellFehler(f"{datei}: Pflichtangabe „begruendung“ fehlt (Urteil „{NICHT_UMSETZBAR}“)")
    return ManuellerNachweis(
        datei=datei,
        kennung=str(werte["kennung"]),
        art=METHODEN[methode],
        methode=methode,
        version=str(werte["version"]).strip(),
        datum=_datum(werte["datum"], datei),
        pruefer=str(werte["pruefer"]).strip(),
        urteil=urteil,
        beschreibung=str(werte.get("beschreibung", "")).strip(),
        begruendung=begruendung,
    )


def lies(ordner: Path) -> list[ManuellerNachweis]:
    if not ordner.is_dir():
        return []
    return [lies_datei(d) for d in sorted(ordner.rglob("*.toml"))]


NAME_UNGUELTIG = re.compile(r"[^A-Za-z0-9_.-]+")


def gueltiger_name(pfad: str) -> str:
    """Aus einem Pfad ein Namensteil, den OpenFastTrace als Kennung annimmt."""
    name = NAME_UNGUELTIG.sub("-", pfad).strip("-._")
    return name if name[:1].isalpha() else f"n-{name}"


def element_name(nachweis: ManuellerNachweis, ordner: Path) -> str:
    """Name des OpenFastTrace-Elements: Pfad unter ``nachweise/`` ohne Endung, z. B. ``mp-01-messung``."""
    try:
        pfad = nachweis.datei.relative_to(ordner).with_suffix("").as_posix()
    except ValueError:
        pfad = nachweis.datei.stem
    return gueltiger_name(pfad)


# [impl->req~protokoll-verlauf~1]
def juengste(nachweise: list[ManuellerNachweis]) -> tuple[list[ManuellerNachweis], list[ManuellerNachweis]]:
    """Teilt Datensätze in (zählende, Verlauf): je Kennung und Methode der jüngste, bei Gleichstand das schlechteste
    Urteil. Sortiert wird nach Datum, nicht nach ``version`` – das ist freier Text."""
    gruppen: dict[tuple[str, str], list[ManuellerNachweis]] = {}
    for n in nachweise:
        gruppen.setdefault((n.kennung, n.art), []).append(n)
    zaehlend: list[ManuellerNachweis] = []
    verlauf: list[ManuellerNachweis] = []
    for liste in gruppen.values():
        geordnet = sorted(liste, key=lambda n: (n.datum, -URTEIL_RANG.index(n.urteil), n.datei.as_posix()), reverse=True)
        zaehlend.append(geordnet[0])
        verlauf += geordnet[1:]
    reihenfolge = {id(n): i for i, n in enumerate(nachweise)}
    return sorted(zaehlend, key=lambda n: reihenfolge[id(n)]), sorted(verlauf, key=lambda n: (n.datum, n.datei.as_posix()))


# [impl->req~manuell-im-trace~2]
def verweise(nachweise: list[ManuellerNachweis], aktuelle_kennungen: set[str], ordner: Path) -> list[str]:
    """Je Datensatz zur AKTUELLEN Revision mit Urteil „bestanden“ oder „nicht bestanden“ eine Verweiszeile.

    Datensätze zu älteren Revisionen bleiben außen vor: Alte Protokolle dürfen liegen bleiben, ohne dass
    OpenFastTrace sie als Verweis auf eine falsche Version meldet. Begründungen („nicht umsetzbar“) belegen keine
    Nachweisart; sie wertet ``nachweis`` selbst.
    """
    return [
        f"# [{n.art}~{element_name(n, ordner)}~1->{n.kennung}]"
        for n in nachweise
        if n.kennung in aktuelle_kennungen and n.urteil != NICHT_UMSETZBAR
    ]
