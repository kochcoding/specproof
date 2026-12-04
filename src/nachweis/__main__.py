"""Kommandozeile.

    python -m nachweis pruefen [--wurzel PFAD] [--html DATEI]
    python -m nachweis oft [ARGUMENTE ...]     # OpenFastTrace in der festgelegten Version

Rückgabewerte: 0 = in Ordnung, 1 = Befunde, 2 = Werkzeugfehler.
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

from . import oft, pruefung


def _zwischenspeicher(wurzel: Path) -> Path:
    return Path(os.environ.get("NACHWEIS_CACHE", wurzel / ".cache"))


def _pruefen(argumente: argparse.Namespace) -> int:
    wurzel = Path(argumente.wurzel).resolve()
    programm = oft.hole(_zwischenspeicher(wurzel))

    def lauf(args: list[str]):
        return oft.fuehre_aus(programm, args, wurzel)

    ergebnis = pruefung.pruefe_projekt(wurzel, lauf, Path(argumente.html) if argumente.html else None)

    print(f"OpenFastTrace {oft.VERSION} · {ergebnis.anforderungen} Anforderungen\n")
    if ergebnis.oft_bericht:
        print(ergebnis.oft_bericht + "\n")
    if ergebnis.ok:
        print("Nachweiskette in Ordnung.")
        return 0
    print(f"{len(ergebnis.befunde)} Befund(e):")
    for befund in ergebnis.befunde:
        print(f"  - {befund}")
    return 1


def _oft(rest: list[str]) -> int:
    programm = oft.hole(_zwischenspeicher(Path.cwd()))
    return subprocess.run([str(programm), *rest]).returncode


def main(argv: list[str] | None = None) -> int:
    for strom in (sys.stdout, sys.stderr):
        if hasattr(strom, "reconfigure"):
            strom.reconfigure(encoding="utf-8")
    argv = sys.argv[1:] if argv is None else argv
    if argv[:1] == ["oft"]:
        try:
            return _oft(argv[1:])
        except oft.OftFehler as fehler:
            print(f"Fehler: {fehler}", file=sys.stderr)
            return 2

    parser = argparse.ArgumentParser(prog="python -m nachweis", description="Prüft die Nachweiskette eines Projekts.")
    unter = parser.add_subparsers(dest="befehl", required=True)
    p = unter.add_parser("pruefen", help="Kennungen prüfen und OpenFastTrace laufen lassen")
    p.add_argument("--wurzel", default=".", help="Projektordner (Vorgabe: aktueller Ordner)")
    p.add_argument("--html", help="zusätzlich den HTML-Bericht von OpenFastTrace schreiben")
    unter.add_parser("oft", help="OpenFastTrace in der festgelegten Version direkt aufrufen")
    argumente = parser.parse_args(argv)

    try:
        return _pruefen(argumente)
    except oft.OftFehler as fehler:
        print(f"Fehler: {fehler}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
