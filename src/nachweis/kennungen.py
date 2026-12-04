"""Liest die Anforderungen aus OpenSpec-Spezifikationen und prüft ihre Kennungen.

Eine Anforderung ist ein Block, der mit ``### Requirement:`` beginnt und bis zur
nächsten Überschrift der Ebene 2 oder 3 reicht. Jede Anforderung trägt genau eine
OpenFastTrace-Kennung in Backticks (``req~kurzname~1``) und eine ``Needs:``-Zeile.
Inhalt in Codeblöcken zählt nicht.
"""

from __future__ import annotations

import re
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

KENNUNG = re.compile(r"`([a-z][a-z0-9]*)~([A-Za-z0-9][A-Za-z0-9_.-]*)~(\d+)`")
NEEDS = re.compile(r"^Needs:\s*\S")
ANFORDERUNG = re.compile(r"^### Requirement:\s*(.*\S)")
NAECHSTE_UEBERSCHRIFT = re.compile(r"^#{2,3} ")
ZAUN = re.compile(r"^\s*(```|~~~)")


@dataclass(frozen=True)
class Anforderung:
    datei: Path
    zeile: int
    titel: str
    kennungen: tuple[str, ...]
    hat_needs: bool
    text: str = ""  # Block ohne Überschrift und ohne Kennungszeile: Text, Needs, Szenarien

    @property
    def faehigkeit(self) -> str:
        """Name der Fähigkeit (Ordner der spec.md)."""
        return self.datei.parent.name


@dataclass(frozen=True)
class Befund:
    datei: Path
    zeile: int
    text: str

    def __str__(self) -> str:
        return f"{self.datei.as_posix()}:{self.zeile}: {self.text}"


def anzahl_text(anzahl: int) -> str:
    """„1 Anforderung“ bzw. „n Anforderungen“ für Dokumente und Ausgaben."""
    return f"{anzahl} Anforderung" if anzahl == 1 else f"{anzahl} Anforderungen"


def ohne_revision(kennung: str) -> str:
    """``req~name~3`` -> ``req~name``."""
    return kennung.rsplit("~", 1)[0]


def lies_anforderungen(text: str, datei: Path) -> list[Anforderung]:
    ergebnis: list[Anforderung] = []
    aktuell: dict | None = None
    im_codeblock = False

    def abschliessen() -> None:
        if aktuell is not None:
            ergebnis.append(
                Anforderung(
                    datei=datei,
                    zeile=aktuell["zeile"],
                    titel=aktuell["titel"],
                    kennungen=tuple(aktuell["kennungen"]),
                    hat_needs=aktuell["needs"],
                    text=re.sub(r"\n{3,}", "\n\n", "\n".join(aktuell["zeilen"]).strip("\n")),
                )
            )

    for nummer, zeile in enumerate(text.splitlines(), start=1):
        if ZAUN.match(zeile) or im_codeblock:
            if ZAUN.match(zeile):
                im_codeblock = not im_codeblock
            if aktuell is not None:
                aktuell["zeilen"].append(zeile)
            continue
        treffer = ANFORDERUNG.match(zeile)
        if treffer:
            abschliessen()
            aktuell = {"zeile": nummer, "titel": treffer.group(1), "kennungen": [], "needs": False, "zeilen": []}
            continue
        if NAECHSTE_UEBERSCHRIFT.match(zeile):
            abschliessen()
            aktuell = None
            continue
        if aktuell is None:
            continue
        gefunden = KENNUNG.findall(zeile)
        for typ, name, revision in gefunden:
            aktuell["kennungen"].append(f"{typ}~{name}~{revision}")
        if not gefunden:
            aktuell["zeilen"].append(zeile.rstrip())
        if NEEDS.match(zeile.strip()):
            aktuell["needs"] = True
    abschliessen()
    return ergebnis


def sammle(spezifikationen: Path) -> list[Anforderung]:
    """Alle Anforderungen aus ``<spezifikationen>/**/spec.md``, sortiert nach Datei."""
    anforderungen: list[Anforderung] = []
    for datei in sorted(spezifikationen.rglob("spec.md")):
        anforderungen += lies_anforderungen(datei.read_text(encoding="utf-8"), datei)
    return anforderungen


# [impl->req~kennung-pflicht~1]
# [impl->req~kennung-eindeutig~1]
# [impl->req~needs-pflicht~1]
def pruefe(anforderungen: list[Anforderung]) -> list[Befund]:
    befunde: list[Befund] = []
    fundorte: dict[str, list[Anforderung]] = defaultdict(list)

    for a in anforderungen:
        if not a.kennungen:
            befunde.append(Befund(a.datei, a.zeile, f"Anforderung „{a.titel}“ hat keine OpenFastTrace-Kennung"))
        elif len(a.kennungen) > 1:
            befunde.append(
                Befund(a.datei, a.zeile, f"Anforderung „{a.titel}“ hat mehrere Kennungen: {', '.join(a.kennungen)}")
            )
        if not a.hat_needs:
            befunde.append(Befund(a.datei, a.zeile, f"Anforderung „{a.titel}“ hat keine Needs-Zeile"))
        for kennung in set(ohne_revision(k) for k in a.kennungen):
            fundorte[kennung].append(a)

    for kennung, orte in sorted(fundorte.items()):
        if len(orte) > 1:
            liste = ", ".join(f"{o.datei.as_posix()}:{o.zeile}" for o in orte)
            befunde.append(Befund(orte[0].datei, orte[0].zeile, f"Kennung {kennung} ist mehrfach vergeben: {liste}"))
    return befunde


def erwartete_kennungen(anforderungen: list[Anforderung]) -> set[str]:
    return {k for a in anforderungen for k in a.kennungen}
