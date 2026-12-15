"""Kommandozeile.

    python -m nachweis pruefen [--wurzel PFAD] [--html DATEI]
    python -m nachweis matrix  [--wurzel PFAD] [--junit DATEI ...] [--baseline NAME] [--ausgabe ORDNER] [--streng]
    python -m nachweis abnahme [--wurzel PFAD] [--junit DATEI ...] [--baseline NAME] [--ausgabe ORDNER] [--streng]
    python -m nachweis export  [--wurzel PFAD] [--junit DATEI ...] [--baseline NAME] [--ausgabe ORDNER] [--ohne-intern]
    python -m nachweis freigabe --baseline NAME [--wurzel PFAD] [--ausgabe ORDNER]
    python -m nachweis aenderungen --von STAND [--bis STAND] [--wurzel PFAD] [--ausgabe ORDNER]
    python -m nachweis ci      [--wurzel PFAD] [--junit DATEI ...] [--baseline NAME] [--ausgabe ORDNER] [--release-anhang DATEI]
    python -m nachweis sichte DATEI            # Prüfzeugnis pruefzeugnis.json prüfen und ausgeben
    python -m nachweis kennung KÜRZEL [--wurzel PFAD]   # nächste freie Kennung, etwa req~SEC-0004~1
    python -m nachweis validiere [--wurzel PFAD]   # OpenSpec in fester Version, streng, Stufen-Warnung übergangen
    python -m nachweis mutation [--wurzel PFAD] [--bericht DATEI ...] [--mutmut ORDNER ...] [--vermerk DATEI]
    python -m nachweis init    [--wurzel PFAD] [--ohne-code]
    python -m nachweis oft [ARGUMENTE ...]     # OpenFastTrace in der festgelegten Version

Rückgabewerte: 0 = in Ordnung, 1 = Befunde (bei matrix und abnahme nur mit --streng; bei sichte: Prüfsumme passt
nicht), 2 = Werkzeug- oder Eingabefehler.
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

from . import (
    __version__,
    ablauf,
    anhang,
    freigaben,
    generator,
    grundausstattung,
    junit,
    kennungen,
    kuerzel,
    manuell,
    matrix,
    mutation,
    oft,
    pruefung,
    pruefzeugnis,
    staende,
    stand,
)

FEHLER = (
    oft.OftFehler, junit.JunitFehler, manuell.ManuellFehler, freigaben.FreigabeFehler, staende.StandFehler,
    mutation.MutationFehler, pruefzeugnis.PruefzeugnisFehler, kuerzel.KuerzelFehler,
)


def _zwischenspeicher(wurzel: Path) -> Path:
    return Path(os.environ.get("NACHWEIS_CACHE", wurzel / ".cache"))


def _pruefen(argumente: argparse.Namespace) -> int:
    wurzel = Path(argumente.wurzel).resolve()
    programm = oft.hole(_zwischenspeicher(wurzel))

    def lauf(args: list[str]):
        return oft.fuehre_aus(programm, args, wurzel)

    ergebnis = pruefung.pruefe_projekt(wurzel, lauf, Path(argumente.html) if argumente.html else None)

    print(f"OpenFastTrace {oft.VERSION} · {kennungen.anzahl_text(ergebnis.anforderungen)}\n")
    if ergebnis.oft_bericht:
        print(ergebnis.oft_bericht + "\n")
    for hinweis in ergebnis.hinweise:
        print(f"Hinweis: {hinweis}\n")
    if ergebnis.ok:
        print("Nachweiskette in Ordnung.")
        return 0
    print(f"{len(ergebnis.befunde)} Befund(e):")
    for befund in ergebnis.befunde:
        print(f"  - {befund}")
    return 1


# [impl->req~ABN-0007~1]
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
    if m.stand.entwurf:
        print(f"  {stand.entwurfsgrund(m.stand)}")
    print(", ".join(f"{anzahl[e]} {e}" for e in matrix.ERGEBNISSE) + f" (von {len(m.zeilen)})")
    for z in m.zeilen:
        if z.ergebnis != matrix.ERFUELLT:
            print(f"  - {z.kennung}~{z.revision}: {z.ergebnis}" + (f" ({z.hinweis})" if z.hinweis else ""))
    for h in m.hinweise:
        print(f"  Hinweis: {h}")
    print(f"\n{html_datei}\n{csv_datei}")
    if argumente.streng and m.offene():
        return 1
    return 0


def _ordner(argumente: argparse.Namespace, wurzel: Path) -> Path:
    if argumente.ausgabe:
        return Path(argumente.ausgabe).resolve()
    return wurzel / pruefung.lies_konfiguration(wurzel).ausgabe


def _oft_lauf(wurzel: Path):
    """OpenFastTrace erst beim ersten Aufruf holen: Ein Eingabefehler bricht so vor dem Herunterladen ab."""
    programm: Path | None = None

    def lauf(args: list[str]):
        nonlocal programm
        if programm is None:
            programm = oft.hole(_zwischenspeicher(wurzel))
        return oft.fuehre_aus(programm, args, wurzel)

    return lauf


def _abnahme(argumente: argparse.Namespace) -> int:
    return _abnahme_lauf(argumente)[0]


def _abnahme_lauf(argumente: argparse.Namespace) -> tuple[int, matrix.Matrix, list[str]]:
    """Rückgabewert, Matrix und Vorbehalte; ``ci`` braucht die beiden letzten für den Release-Anhang."""
    wurzel = Path(argumente.wurzel).resolve()
    junit_dateien = [Path(j).resolve() for j in argumente.junit] if argumente.junit else None
    gestaltung: list[str] = []
    m, gruende, dateien = generator.abnahme(
        wurzel, _oft_lauf(wurzel), stand.git_lauf(wurzel), _ordner(argumente, wurzel), junit_dateien, argumente.baseline,
        gestaltung.append,
    )
    anzahl = m.anzahl()
    print(f"Abnahmeprotokoll · Baseline {m.stand.baseline} · Commit {m.stand.commit}")
    print(", ".join(f"{anzahl[x]} {x}" for x in matrix.ERGEBNISSE) + f" (von {len(m.zeilen)})")
    if gruende:
        print("ENTWURF – nicht abnahmefähig:")
        for g in gruende:
            print(f"  - {g}")
    for h in m.hinweise:
        print(f"  Hinweis: {h}")
    # [impl->req~PRZ-0009~1]
    for g in gestaltung:
        print(f"  Gestaltung der PDF: {g}")
    print()
    for d in dateien:
        print(d)
    return (1 if argumente.streng and m.offene() else 0), m, gruende


def _export(argumente: argparse.Namespace) -> int:
    wurzel = Path(argumente.wurzel).resolve()
    junit_dateien = [Path(j).resolve() for j in argumente.junit] if argumente.junit else None
    m, gruende, dateien = generator.export(
        wurzel, _oft_lauf(wurzel), stand.git_lauf(wurzel), _ordner(argumente, wurzel), junit_dateien, argumente.baseline,
        argumente.ohne_intern,
    )
    anzahl = m.anzahl()
    print(f"Export · Baseline {m.stand.baseline} · Commit {m.stand.commit}" + (" · ohne interne" if argumente.ohne_intern else ""))
    print(", ".join(f"{anzahl[x]} {x}" for x in matrix.ERGEBNISSE) + f" (von {len(m.zeilen)})")
    if gruende:
        print("ENTWURF – nicht abnahmefähig:")
        for g in gruende:
            print(f"  - {g}")
    for h in m.hinweise:
        print(f"  Hinweis: {h}")
    print()
    for d in dateien:
        print(d)
    return 0


# [impl->req~ABN-0007~1]
def _freigabe(argumente: argparse.Namespace) -> int:
    wurzel = Path(argumente.wurzel).resolve()
    datei, s, aend = generator.freigabe(wurzel, stand.git_lauf(wurzel), argumente.baseline, _ordner(argumente, wurzel))
    print(f"Freigabedokument · {argumente.baseline} · Commit {s.commit}" + (" · ENTWURF" if s.entwurf else ""))
    if s.entwurf:
        print(f"  {stand.entwurfsgrund(s)}")
    if aend is not None:
        print(
            f"Änderungen gegenüber {aend.von}: {len(aend.neu)} neu, {len(aend.geaendert)} geändert, "
            f"{len(aend.entfallen)} entfallen, {len(aend.text_geaendert)} Text geändert bei gleicher Revision"
        )
    print()
    print(datei)
    return 0


def _aenderungen(argumente: argparse.Namespace) -> int:
    wurzel = Path(argumente.wurzel).resolve()
    a, (html_datei, csv_datei) = generator.aenderungsprotokoll(
        wurzel, stand.git_lauf(wurzel), argumente.von, argumente.bis, _ordner(argumente, wurzel)
    )
    print(
        f"Änderungsprotokoll {a.von} → {a.bis}: {len(a.neu)} neu, {len(a.geaendert)} geändert, "
        f"{len(a.entfallen)} entfallen, {len(a.text_geaendert)} Text geändert bei gleicher Revision, "
        f"{a.unveraendert} unverändert"
    )
    for x in a.text_geaendert:
        print(f"  ! {x.kennung}~{x.revision_neu}: Text geändert bei gleicher Revision – Bedeutung prüfen")
    print()
    print(html_datei)
    print(csv_datei)
    return 0


def _oft(rest: list[str]) -> int:
    programm = oft.hole(_zwischenspeicher(Path.cwd()))
    return subprocess.run([str(programm), *rest]).returncode


ABNAHME_SCHRITT = "Abnahmeprotokoll, Nachweismatrix und Prüfzeugnis"


def _ci(argumente: argparse.Namespace) -> int:
    wurzel = Path(argumente.wurzel).resolve()
    meldung = ablauf.pruefe_klon(stand.git_lauf(wurzel))
    if meldung:
        print(f"Fehler: {meldung}", file=sys.stderr)
        return 2
    ordner = _ordner(argumente, wurzel)
    pruefen = argparse.Namespace(wurzel=str(wurzel), html=str(ordner / "trace.html"))
    abnahme = argparse.Namespace(
        wurzel=str(wurzel), junit=argumente.junit, baseline=argumente.baseline, ausgabe=str(ordner), streng=True
    )
    lauf: dict = {}

    def abnahme_schritt() -> int:
        code, lauf["matrix"], lauf["vorbehalte"] = _abnahme_lauf(abnahme)
        return code

    print(f"nachweis {__version__} · {wurzel}")
    ergebnisse: list[tuple[str, int]] = []
    code = ablauf.fuehre_aus(
        [
            ablauf.Schritt("OpenSpec validieren", lambda: ablauf.validiere_openspec(wurzel)),
            ablauf.Schritt("Nachweiskette prüfen", lambda: _pruefen(pruefen)),
            ablauf.Schritt(ABNAHME_SCHRITT, abnahme_schritt),
        ],
        FEHLER,
        ergebnisse,
    )
    if argumente.release_anhang:
        _release_anhang(Path(argumente.release_anhang).resolve(), ordner, ergebnisse, lauf)
    return code  # Ein Release ohne Anhang ist kein Fehler der CI.


# [impl->req~EIN-0014~2]
def _release_anhang(datei: Path, ordner: Path, ergebnisse: list[tuple[str, int]], lauf: dict) -> None:
    m: matrix.Matrix | None = lauf.get("matrix")
    # Mit Matrix scheitert der letzte Schritt nur an offenen Anforderungen (--streng); die nennt die Entscheidung
    # selbst, mit Kennung. Ohne Matrix ist er an einem Fehler gescheitert.
    fehlgeschlagen = [name for name, code in ergebnisse if code != 0 and not (name == ABNAHME_SCHRITT and m is not None)]
    entscheidung = anhang.entscheide(fehlgeschlagen, lauf.get("vorbehalte", []), m.offene() if m is not None else [])
    anhaenge = [ordner / name for name in anhang.DATEIEN]
    anhang.schreibe(entscheidung, datei, anhaenge)
    print("\n== Release-Anhang ==")
    if entscheidung.anhaengen:
        print("Release-Anhang: " + ", ".join(a.name for a in anhaenge))
        return
    print("Kein Release-Anhang:")
    for grund in entscheidung.gruende:
        print(f"  - {grund}")


# [impl->req~MUT-0010~1]
# [impl->req~MUT-0014~1]
# [impl->req~MUT-0005~1]
def _anzeige(pfad: Path, wurzel: Path) -> str:
    """Pfad relativ zum Projekt, wenn er darin liegt, mit Schrägstrichen wie in der Matrix."""
    try:
        return pfad.relative_to(wurzel).as_posix()
    except ValueError:
        return str(pfad)


def _mutation(argumente: argparse.Namespace) -> int:
    wurzel = Path(argumente.wurzel).resolve()
    lauf = generator.mutationsvermerk(
        wurzel,
        _oft_lauf(wurzel),
        stand.git_lauf(wurzel),
        [Path(b).resolve() for b in argumente.bericht] if argumente.bericht else None,
        [Path(o).resolve() for o in argumente.mutmut] if argumente.mutmut else None,
        Path(argumente.vermerk).resolve() if argumente.vermerk else None,
    )
    v = lauf.vermerk
    print(f"Mutationsvermerk · Commit {v['commit']} · {', '.join(v['werkzeuge'])}")
    for b in lauf.berichte:
        for datei in b.verworfen:
            print(f"  Verworfen: {datei} – Quelltext im Bericht passt nicht zum Stand ({b.quelle})")
    if not lauf.auswertungen:
        print("  Keine Anforderung hat Code in einer untersuchten Datei.")
    for a in lauf.auswertungen:
        kopf = f"{a.erkannt} von {a.gueltig} erkannt ({a.zuordnung})" if a.gueltig else "keine Mutanten"
        print(f"  {a.kennung}: {kopf}")
        erste, weitere = mutation.auszug(a.nicht_erkannt)
        for n in erste:
            print("    " + mutation.nicht_erkannt_text(n))
        if weitere:
            print("    " + mutation.weitere_text(weitere, _anzeige(lauf.datei, wurzel)))
    ohne = [(a.kennung, s) for a in lauf.auswertungen for s in a.ohne_mutanten]
    if ohne:
        print("Stellen ohne Mutanten:")
        for kennung, s in ohne:
            print(f"  {s.datei}:{s.zeile} ({kennung})")
    print()
    print(lauf.datei)
    return 0


# [impl->req~PRZ-0004~3]
# [impl->req~PRZ-0003~1]
def _sichte(argumente: argparse.Namespace) -> int:
    sichtung = pruefzeugnis.sichte(pruefzeugnis.lies(Path(argumente.datei)))
    for zeile in sichtung.zeilen:
        print(zeile)
    return 0 if sichtung.passt else 1


# [impl->req~KET-0012~1]
def _kennung(argumente: argparse.Namespace) -> int:
    wurzel = Path(argumente.wurzel).resolve()
    konfig = pruefung.lies_konfiguration(wurzel)
    print(kuerzel.naechste(argumente.kuerzel, konfig.legende, kuerzel.suchorte(wurzel / konfig.spezifikationen)))
    return 0


def _validiere(argumente: argparse.Namespace) -> int:
    return ablauf.validiere_openspec(Path(argumente.wurzel).resolve())


def _init(argumente: argparse.Namespace) -> int:
    wurzel = Path(argumente.wurzel).resolve()
    ergebnis = grundausstattung.lege_an(wurzel, argumente.ohne_code)
    print(f"Grundausstattung für nachweis {__version__} in {wurzel}")
    for pfad in ergebnis.angelegt:
        print(f"  angelegt:               {pfad}")
    for pfad in ergebnis.aktualisiert:
        print(f"  aktualisiert:           {pfad}")
    for pfad in ergebnis.vorhanden:
        print(f"  vorhanden, unverändert: {pfad}")
    for hinweis in ergebnis.hinweise:
        print(f"\n{hinweis}")
    return 0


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
    argumente = parser().parse_args(argv)

    befehle = {
        "pruefen": _pruefen,
        "matrix": _matrix,
        "abnahme": _abnahme,
        "export": _export,
        "freigabe": _freigabe,
        "aenderungen": _aenderungen,
        "ci": _ci,
        "validiere": _validiere,
        "sichte": _sichte,
        "kennung": _kennung,
        "mutation": _mutation,
        "init": _init,
    }
    try:
        return befehle[argumente.befehl](argumente)
    except FEHLER as fehler:
        print(f"Fehler: {fehler}", file=sys.stderr)
        return 2


def parser() -> argparse.ArgumentParser:
    """Die Befehle der Kommandozeile; der Skill nachweis nennt jeden (Test in test_grundausstattung.py)."""
    parser = argparse.ArgumentParser(prog="python -m nachweis", description="Prüft die Nachweiskette eines Projekts.")
    parser.add_argument("--version", action="version", version=f"nachweis {__version__}")
    unter = parser.add_subparsers(dest="befehl", required=True)
    c = unter.add_parser(
        "ci", help="fester Ablauf für jede CI: OpenSpec validieren, prüfen, Abnahmeprotokoll, Matrix und Prüfzeugnis"
    )
    c.add_argument("--wurzel", default=".", help="Projektordner (Vorgabe: aktueller Ordner)")
    c.add_argument("--junit", action="append", help="JUnit-XML-Datei (mehrfach möglich; Vorgabe aus nachweis.toml)")
    c.add_argument("--baseline", help="Name der Baseline (Vorgabe: jüngster vom aktuellen Commit aus erreichbarer Tag baseline/*)")
    c.add_argument("--ausgabe", help="Ausgabeordner (Vorgabe aus nachweis.toml)")
    c.add_argument(
        "--release-anhang",
        metavar="DATEI",
        help="schreibt die Pfade von Prüfzeugnis-PDF und Bericht in DATEI, wenn sie an ein Release gehören: jeder Schritt "
        "bestanden, kein Vorbehalt, nichts offen; sonst bleibt DATEI leer und die Ausgabe nennt die Gründe",
    )
    v = unter.add_parser("validiere", help="OpenSpec in fester Version streng validieren (Stufen SHOULD und MAY erlaubt)")
    v.add_argument("--wurzel", default=".", help="Projektordner (Vorgabe: aktueller Ordner)")
    s = unter.add_parser("sichte", help="Prüfzeugnis prüfen (Format, Prüfsumme) und seine Angaben ausgeben")
    s.add_argument("datei", help="Bericht pruefzeugnis.json, etwa ausgabe/pruefzeugnis.json")
    k = unter.add_parser(
        "kennung", help="nächste freie Kennung eines Bereichskürzels ausgeben, etwa req~SEC-0004~1 (Legende in nachweis.toml)"
    )
    k.add_argument("kuerzel", help="Kürzel aus dem Abschnitt [kuerzel] in nachweis.toml, etwa SEC")
    k.add_argument("--wurzel", default=".", help="Projektordner (Vorgabe: aktueller Ordner)")
    mu = unter.add_parser("mutation", help="Ergebnisse von Mutationswerkzeugen lesen und den Mutationsvermerk schreiben")
    mu.add_argument("--wurzel", default=".", help="Projektordner (Vorgabe: aktueller Ordner)")
    mu.add_argument("--bericht", action="append", help="Bericht im offenen Format, z. B. von StrykerJS oder Mull (mehrfach möglich)")
    mu.add_argument("--mutmut", action="append", help="Arbeitsordner von mutmut 3.10, z. B. mutants (mehrfach möglich)")
    mu.add_argument("--vermerk", help="Vermerkdatei (Vorgabe aus nachweis.toml: nachweise/mutation.json)")
    i = unter.add_parser(
        "init", help="Grundausstattung anlegen (überschreibt nichts außer veralteten Anweisungen für KI-Assistenten)"
    )
    i.add_argument("--wurzel", default=".", help="Projektordner (Vorgabe: aktueller Ordner)")
    i.add_argument("--ohne-code", action="store_true", help="für Projekte ohne Software (nur manuelle Nachweise)")
    p = unter.add_parser("pruefen", help="Kennungen prüfen und OpenFastTrace laufen lassen")
    p.add_argument("--wurzel", default=".", help="Projektordner (Vorgabe: aktueller Ordner)")
    p.add_argument("--html", help="zusätzlich den HTML-Bericht von OpenFastTrace schreiben")
    m = unter.add_parser("matrix", help="Nachweismatrix als HTML und CSV erzeugen")
    m.add_argument("--wurzel", default=".", help="Projektordner (Vorgabe: aktueller Ordner)")
    m.add_argument("--junit", action="append", help="JUnit-XML-Datei (mehrfach möglich; Vorgabe aus nachweis.toml)")
    m.add_argument("--baseline", help="Name der Baseline (Vorgabe: jüngster vom aktuellen Commit aus erreichbarer Tag baseline/*)")
    m.add_argument("--ausgabe", help="Ausgabeordner (Vorgabe aus nachweis.toml)")
    m.add_argument("--streng", action="store_true", help="mit 1 enden, wenn eine Anforderung offen ist")
    a = unter.add_parser("abnahme", help="Abnahmeprotokoll, Nachweismatrix und Prüfzeugnis (PDF und Bericht) aus einem Lauf")
    a.add_argument("--wurzel", default=".", help="Projektordner (Vorgabe: aktueller Ordner)")
    a.add_argument("--junit", action="append", help="JUnit-XML-Datei (mehrfach möglich; Vorgabe aus nachweis.toml)")
    a.add_argument("--baseline", help="Name der Baseline (Vorgabe: jüngster vom aktuellen Commit aus erreichbarer Tag baseline/*)")
    a.add_argument("--ausgabe", help="Ausgabeordner (Vorgabe aus nachweis.toml)")
    a.add_argument("--streng", action="store_true", help="mit 1 enden, wenn eine Anforderung offen ist")
    x = unter.add_parser("export", help="Anforderungen mit Nachweisen als ein Dokument; Matrix im selben Lauf")
    x.add_argument("--wurzel", default=".", help="Projektordner (Vorgabe: aktueller Ordner)")
    x.add_argument("--junit", action="append", help="JUnit-XML-Datei (mehrfach möglich; Vorgabe aus nachweis.toml)")
    x.add_argument("--baseline", help="Name der Baseline (Vorgabe: jüngster vom aktuellen Commit aus erreichbarer Tag baseline/*)")
    x.add_argument("--ausgabe", help="Ausgabeordner (Vorgabe aus nachweis.toml)")
    x.add_argument("--ohne-intern", action="store_true", help="Anforderungen mit „Sichtbarkeit: intern“ weglassen")
    f = unter.add_parser("freigabe", help="Freigabedokument des aktuellen Anforderungsstands erzeugen")
    f.add_argument("--baseline", required=True, help="Bezeichnung der neuen Baseline, z. B. baseline/1.0")
    f.add_argument("--wurzel", default=".", help="Projektordner (Vorgabe: aktueller Ordner)")
    f.add_argument("--ausgabe", help="Ausgabeordner (Vorgabe aus nachweis.toml)")
    d = unter.add_parser("aenderungen", help="Änderungsprotokoll zwischen zwei Git-Ständen erzeugen")
    d.add_argument("--von", required=True, help="älterer Stand, z. B. baseline/1.0")
    d.add_argument("--bis", default="HEAD", help="neuerer Stand (Vorgabe: HEAD)")
    d.add_argument("--wurzel", default=".", help="Projektordner (Vorgabe: aktueller Ordner)")
    d.add_argument("--ausgabe", help="Ausgabeordner (Vorgabe aus nachweis.toml)")
    unter.add_parser("oft", help="OpenFastTrace in der festgelegten Version direkt aufrufen")
    return parser


if __name__ == "__main__":
    sys.exit(main())
