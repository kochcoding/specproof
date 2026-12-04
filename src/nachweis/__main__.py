"""Kommandozeile.

    python -m nachweis pruefen [--wurzel PFAD] [--html DATEI]
    python -m nachweis matrix  [--wurzel PFAD] [--junit DATEI ...] [--baseline NAME] [--ausgabe ORDNER] [--streng]
    python -m nachweis oft [ARGUMENTE ...]     # OpenFastTrace in der festgelegten Version

Rückgabewerte: 0 = in Ordnung, 1 = Befunde (bei matrix nur mit --streng), 2 = Werkzeug- oder Eingabefehler.
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

from . import generator, junit, manuell, matrix, oft, pruefung, stand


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


def _matrix(argumente: argparse.Namespace) -> int:
    wurzel = Path(argumente.wurzel).resolve()
    konfig = pruefung.lies_konfiguration(wurzel)
    programm = oft.hole(_zwischenspeicher(wurzel))

    def lauf(args: list[str]):
        return oft.fuehre_aus(programm, args, wurzel)

    junit_dateien = [Path(j).resolve() for j in argumente.junit] if argumente.junit else None
    m = generator.erzeuge(wurzel, lauf, stand.git_lauf(wurzel), junit_dateien, argumente.baseline)
    ordner = Path(argumente.ausgabe).resolve() if argumente.ausgabe else wurzel / konfig.ausgabe
    html_datei, csv_datei = generator.schreibe(m, ordner, konfig.titel)

    anzahl = m.anzahl()
    print(f"Nachweismatrix · Baseline {m.stand.baseline} · Commit {m.stand.commit}" + (" · ENTWURF" if m.stand.entwurf else ""))
    print(", ".join(f"{anzahl[e]} {e}" for e in matrix.ERGEBNISSE) + f" (von {len(m.zeilen)})")
    for z in m.zeilen:
        if z.ergebnis != matrix.ERFUELLT:
            print(f"  - {z.kennung}~{z.revision}: {z.ergebnis}" + (f" ({z.hinweis})" if z.hinweis else ""))
    for h in m.hinweise:
        print(f"  Hinweis: {h}")
    print(f"\n{html_datei}\n{csv_datei}")
    if argumente.streng and anzahl[matrix.ERFUELLT] != len(m.zeilen):
        return 1
    return 0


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
    m = unter.add_parser("matrix", help="Nachweismatrix als HTML und CSV erzeugen")
    m.add_argument("--wurzel", default=".", help="Projektordner (Vorgabe: aktueller Ordner)")
    m.add_argument("--junit", action="append", help="JUnit-XML-Datei (mehrfach möglich; Vorgabe aus nachweis.toml)")
    m.add_argument("--baseline", help="Baseline-Kennung (Vorgabe: letzter Tag baseline/*)")
    m.add_argument("--ausgabe", help="Ausgabeordner (Vorgabe aus nachweis.toml)")
    m.add_argument("--streng", action="store_true", help="mit 1 enden, wenn nicht jede Anforderung erfüllt ist")
    unter.add_parser("oft", help="OpenFastTrace in der festgelegten Version direkt aufrufen")
    argumente = parser.parse_args(argv)

    try:
        return _matrix(argumente) if argumente.befehl == "matrix" else _pruefen(argumente)
    except (oft.OftFehler, junit.JunitFehler, manuell.ManuellFehler) as fehler:
        print(f"Fehler: {fehler}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
