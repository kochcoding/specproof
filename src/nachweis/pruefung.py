"""Die Prüfung eines Projekts: Kennungen, Vollständigkeit des Einlesens, Lücken."""

from __future__ import annotations

import re
import subprocess
import tempfile
import tomllib
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable

from . import freigaben, kennungen, manuell, oft, stand
from .dokumente import Projekt

KONFIGDATEI = "nachweis.toml"
VORGABEN = {
    "spezifikationen": "openspec/specs",
    "quellen": ["openspec/specs", "src", "tests"],
}
MATRIX_VORGABEN = {
    "junit": ["ausgabe/junit.xml"],
    "nachweise": "nachweise",
    "ausgabe": "ausgabe",
    "titel": "Nachweismatrix",
}
PROJEKT_VORGABEN = {"name": "", "auftraggeber": "", "auftragnehmer": "", "freigaben": "freigaben"}
ZUSAMMENFASSUNG = re.compile(r"^(not ok|ok) - \d+ total")

OftLauf = Callable[[list[str]], subprocess.CompletedProcess[str]]


@dataclass(frozen=True)
class Konfiguration:
    spezifikationen: str
    quellen: tuple[str, ...]
    junit: tuple[str, ...] = tuple(MATRIX_VORGABEN["junit"])
    nachweise: str = MATRIX_VORGABEN["nachweise"]
    ausgabe: str = MATRIX_VORGABEN["ausgabe"]
    titel: str = MATRIX_VORGABEN["titel"]
    projekt: Projekt = Projekt()
    freigaben: str = PROJEKT_VORGABEN["freigaben"]


def lies_konfiguration(wurzel: Path) -> Konfiguration:
    werte = dict(VORGABEN)
    matrix = dict(MATRIX_VORGABEN)
    projekt = dict(PROJEKT_VORGABEN)
    datei = wurzel / KONFIGDATEI
    if datei.is_file():
        with datei.open("rb") as f:
            inhalt = tomllib.load(f)
        werte.update(inhalt.get("trace", {}))
        matrix.update(inhalt.get("matrix", {}))
        projekt.update(inhalt.get("projekt", {}))
    return Konfiguration(
        spezifikationen=werte["spezifikationen"],
        quellen=tuple(werte["quellen"]),
        junit=tuple(matrix["junit"]),
        nachweise=matrix["nachweise"],
        ausgabe=matrix["ausgabe"],
        titel=matrix["titel"],
        projekt=Projekt(
            name=str(projekt["name"]), auftraggeber=str(projekt["auftraggeber"]), auftragnehmer=str(projekt["auftragnehmer"])
        ),
        freigaben=str(projekt["freigaben"]),
    )


def vorhandene_quellen(wurzel: Path, konfig: Konfiguration) -> list[str]:
    return [q for q in konfig.quellen if (wurzel / q).exists()]


@dataclass
class Ergebnis:
    anforderungen: int = 0
    befunde: list[str] = field(default_factory=list)
    oft_bericht: str = ""

    @property
    def ok(self) -> bool:
        return not self.befunde


def _unter(pfad: str, ordner: str) -> bool:
    ordner = ordner.strip("/").replace("\\", "/")
    return pfad.replace("\\", "/").lstrip("./").startswith(ordner + "/")


# [impl->req~vollstaendig-gelesen~1]
def vergleiche_eingelesen(erwartet: set[str], elemente: list[oft.Element], spezifikationen: str) -> list[str]:
    gelesen = {e.kennung for e in elemente if _unter(e.quelldatei, spezifikationen)}
    befunde = [
        f"OpenFastTrace hat die Anforderung {k} nicht eingelesen (Format in der Spezifikation prüfen)"
        for k in sorted(erwartet - gelesen)
    ]
    befunde += [
        f"OpenFastTrace hat die Kennung {k} eingelesen, die in keinem Requirement-Block steht" for k in sorted(gelesen - erwartet)
    ]
    return befunde


# [impl->req~luecke-bricht-ab~1]
def bewerte_trace(lauf: subprocess.CompletedProcess[str]) -> tuple[bool, str]:
    """Liefert (ok, Bericht). Wirft OftFehler, wenn OpenFastTrace kein Urteil abgegeben hat."""
    zeilen = [z for z in lauf.stdout.splitlines() if z.strip()]
    urteil = next((ZUSAMMENFASSUNG.match(z) for z in reversed(zeilen) if ZUSAMMENFASSUNG.match(z)), None)
    if urteil is None:
        raise oft.OftFehler(f"OpenFastTrace hat kein Ergebnis gemeldet (Rückgabewert {lauf.returncode}): {lauf.stderr.strip()}")
    ok = urteil.group(1) == "ok" and lauf.returncode == 0
    return ok, "\n".join(zeilen)


def pruefe_projekt(
    wurzel: Path, oft_lauf: OftLauf, html: Path | None = None, git: stand.GitLauf | None = None
) -> Ergebnis:
    konfig = lies_konfiguration(wurzel)
    ergebnis = Ergebnis()
    git = git or stand.git_lauf(wurzel)
    # Keine Baseline ohne belegte Freigabe (docs/konventionen.md Abschnitt 7).
    ergebnis.befunde += freigaben.pruefe(freigaben.baselines(git), freigaben.lies(wurzel / konfig.freigaben))

    anforderungen = kennungen.sammle(wurzel / konfig.spezifikationen)
    ergebnis.anforderungen = len(anforderungen)
    ergebnis.befunde += [str(b) for b in kennungen.pruefe(anforderungen)]

    quellen = vorhandene_quellen(wurzel, konfig)
    nachweisordner = wurzel / konfig.nachweise
    zeilen = manuell.verweise(
        manuell.lies(nachweisordner), kennungen.erwartete_kennungen(anforderungen), nachweisordner
    )

    with tempfile.TemporaryDirectory(prefix="nachweis-trace-") as verweisordner:
        if zeilen:
            # OpenFastTrace sieht die Nachweisdatensätze nicht; die erzeugten Verweise machen sie zu Belegen.
            (Path(verweisordner) / "manuell.py").write_text(
                "# Von python -m nachweis erzeugt: Verweise aus den manuellen Nachweisen.\n" + "\n".join(zeilen) + "\n",
                encoding="utf-8",
            )
            quellen = [*quellen, verweisordner]

        aspec = oft_lauf(["trace", "-o", "aspec", *quellen])
        elemente = oft.lies_aspec(aspec.stdout)
        ergebnis.befunde += vergleiche_eingelesen(
            kennungen.erwartete_kennungen(anforderungen), elemente, konfig.spezifikationen
        )

        klartext = oft_lauf(["trace", "-c", "BLACK_AND_WHITE", "-v", "FAILURE_DETAILS", *quellen])
        ok, bericht = bewerte_trace(klartext)
        ergebnis.oft_bericht = bericht
        if not ok:
            ergebnis.befunde.append("OpenFastTrace meldet Lücken in der Nachweiskette (Bericht siehe oben)")

        if html is not None:
            html.parent.mkdir(parents=True, exist_ok=True)
            oft_lauf(["trace", "-o", "html", "-f", str(html.resolve()), *quellen])
            if not html.is_file():
                raise oft.OftFehler(f"HTML-Bericht wurde nicht erzeugt: {html}")
    return ergebnis
