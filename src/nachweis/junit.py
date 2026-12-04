"""Liest Testergebnisse aus JUnit-XML (pytest, Unity/Ceedling, GoogleTest, Vitest, …).

Zugeordnet wird über den Testnamen (``testcase/@name``) ohne Parameterteil: ``test_x[a-b]`` → ``test_x``.
Varianten eines Tests werden zusammengefasst; das schlechteste Ergebnis zählt.
"""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from pathlib import Path

BESTANDEN = "bestanden"
FEHLGESCHLAGEN = "fehlgeschlagen"
FEHLER = "fehler"
UEBERSPRUNGEN = "übersprungen"

# Rangfolge: Je weiter hinten, desto schlechter. Das schlechteste Ergebnis einer Variante zählt.
RANG = [BESTANDEN, UEBERSPRUNGEN, FEHLGESCHLAGEN, FEHLER]
PARAMETER = re.compile(r"\[.*\]$")


class JunitFehler(ValueError):
    """Testergebnisse sind nicht lesbar oder nicht eindeutig zuzuordnen."""


@dataclass(frozen=True)
class TestErgebnis:
    name: str
    status: str
    datum: str  # JJJJ-MM-TT, leer wenn unbekannt
    gruppe: str  # classname, zur Eindeutigkeit


def basisname(name: str) -> str:
    return PARAMETER.sub("", name.strip())


def _status(testfall: ET.Element) -> str:
    if testfall.find("error") is not None:
        return FEHLER
    if testfall.find("failure") is not None:
        return FEHLGESCHLAGEN
    if testfall.find("skipped") is not None:
        return UEBERSPRUNGEN
    return BESTANDEN


def lies(dateien: list[Path]) -> dict[str, TestErgebnis]:
    ergebnisse: dict[str, TestErgebnis] = {}
    for datei in dateien:
        try:
            wurzel = ET.parse(datei).getroot()
        except (ET.ParseError, OSError) as fehler:
            raise JunitFehler(f"{datei}: Testergebnis nicht lesbar: {fehler}") from None
        suiten = [wurzel] if wurzel.tag == "testsuite" else list(wurzel.iter("testsuite"))
        for suite in suiten:
            datum = (suite.get("timestamp") or "")[:10]
            for testfall in suite.findall("testcase"):
                name = basisname(testfall.get("name", ""))
                gruppe = testfall.get("classname", "")
                neu = TestErgebnis(name=name, status=_status(testfall), datum=datum, gruppe=gruppe)
                alt = ergebnisse.get(name)
                if alt is None:
                    ergebnisse[name] = neu
                    continue
                if alt.gruppe != gruppe:
                    raise JunitFehler(
                        f"Testname {name} kommt in {alt.gruppe} und {gruppe} vor – Zuordnung zur Anforderung nicht eindeutig"
                    )
                if RANG.index(neu.status) > RANG.index(alt.status):
                    ergebnisse[name] = neu
    return ergebnisse
