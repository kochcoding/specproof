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
"""

from __future__ import annotations

import datetime as dt
import re
import tomllib
from dataclasses import dataclass
from pathlib import Path

METHODEN = {"inspektion": "insp", "messung": "meas", "demonstration": "demo", "analyse": "anal"}
URTEILE = {"bestanden", "nicht bestanden"}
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
        raise ManuellFehler(f"{datei}: „urteil“ muss „bestanden“ oder „nicht bestanden“ sein: {werte['urteil']!r}")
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
    )


def lies(ordner: Path) -> list[ManuellerNachweis]:
    if not ordner.is_dir():
        return []
    return [lies_datei(d) for d in sorted(ordner.rglob("*.toml"))]


NAME_UNGUELTIG = re.compile(r"[^A-Za-z0-9_.-]+")


def element_name(nachweis: ManuellerNachweis, ordner: Path) -> str:
    """Name des OpenFastTrace-Elements: Pfad unter ``nachweise/`` ohne Endung, z. B. ``mp-01-messung``."""
    try:
        pfad = nachweis.datei.relative_to(ordner).with_suffix("").as_posix()
    except ValueError:
        pfad = nachweis.datei.stem
    name = NAME_UNGUELTIG.sub("-", pfad).strip("-._")
    return name if name[:1].isalpha() else f"n-{name}"


# [impl->req~manuell-im-trace~1]
def verweise(nachweise: list[ManuellerNachweis], aktuelle_kennungen: set[str], ordner: Path) -> list[str]:
    """Je Datensatz zur AKTUELLEN Revision eine Verweiszeile für OpenFastTrace.

    Datensätze zu älteren Revisionen bleiben außen vor: Alte Protokolle dürfen liegen bleiben, ohne dass
    OpenFastTrace sie als Verweis auf eine falsche Version meldet.
    """
    return [
        f"# [{n.art}~{element_name(n, ordner)}~1->{n.kennung}]" for n in nachweise if n.kennung in aktuelle_kennungen
    ]
