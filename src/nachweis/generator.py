"""Erzeugt Nachweismatrix, Freigabedokument, Änderungsprotokoll und Abnahmeprotokoll eines Projekts."""

from __future__ import annotations

from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Callable

from . import (
    __version__, aenderungen, ausgabe, dokumente, freigaben, gestaltung, junit, kennungen, kuerzel, manuell, matrix,
    mutation, oft, pdf, pruefung, pruefzeugnis, staende, stand,
)


def erzeuge(
    wurzel: Path,
    oft_lauf: pruefung.OftLauf,
    git: stand.GitLauf,
    junit_dateien: list[Path] | None = None,
    baseline: str | None = None,
) -> matrix.Matrix:
    konfig = pruefung.lies_konfiguration(wurzel)
    anforderungen = kennungen.sammle(wurzel / konfig.spezifikationen)
    nachweise = manuell.lies(wurzel / konfig.nachweise)
    # Dieselben Quellen wie die Prüfung, damit Umsetzungsverweise aus weiteren Dateitypen zählen.
    with pruefung.trace_quellen(wurzel, konfig, anforderungen, nachweise) as quellen:
        elemente = oft.lies_aspec(oft_lauf(["trace", "-o", "aspec", *quellen]).stdout)

    dateien = junit_dateien if junit_dateien is not None else [wurzel / j for j in konfig.junit]
    fehlend = [d for d in dateien if not d.is_file()]
    if fehlend:
        raise junit.JunitFehler(f"Testergebnis nicht gefunden: {', '.join(str(d) for d in fehlend)}")
    ergebnisse = junit.lies(dateien)

    m = matrix.erzeuge(anforderungen, elemente, ergebnisse, nachweise, stand.ermittle(git, baseline))
    if ergebnisse.uebergangen:
        m.hinweise.append(
            f"{ergebnisse.uebergangen} Testergebnis(se) aus Arbeitskopien von Mutationswerkzeugen "
            f"({', '.join(junit.ARBEITSKOPIEN)}) übergangen"
        )
    return _mit_mutation(_mit_bereich(m, konfig), wurzel, konfig, elemente)


# [impl->req~MAT-0006~4]
# [impl->req~PRZ-0001~3]
def _mit_bereich(m: matrix.Matrix, konfig: pruefung.Konfiguration) -> matrix.Matrix:
    """Bereich je Anforderung aus der Legende der Bereichskürzel; ohne Legende bleibt er leer."""
    if konfig.legende is None:
        return m
    bereiche = konfig.legende.bereiche
    m.mit_bereich = True
    m.zeilen = [replace(z, bereich=kuerzel.bereich(z.kennung, bereiche)) for z in m.zeilen]
    return m


# [impl->req~MUT-0012~2]
# [impl->req~MUT-0013~1]
def _mit_mutation(m: matrix.Matrix, wurzel: Path, konfig: pruefung.Konfiguration, elemente: list[oft.Element]) -> matrix.Matrix:
    """Spalte Mutation aus dem Vermerk; ohne Vermerkdatei bleibt sie leer. Das Ergebnis bleibt unberührt."""
    daten = mutation.lies_vermerk(wurzel / konfig.mutation_vermerk)
    if daten is None:
        return m
    je_anforderung = mutation.stellen(elemente, wurzel)
    quellen = mutation.Quelltexte(wurzel)
    m.zeilen = [
        replace(z, mutation=mutation.matrixtext(daten, k, je_anforderung.get(k, []), quellen, konfig.mutation_vermerk))
        for z in m.zeilen
        for k in [f"{z.kennung}~{z.revision}"]
    ]
    return m


@dataclass
class Mutationslauf:
    vermerk: dict
    datei: Path
    auswertungen: list[mutation.Auswertung]
    berichte: list[mutation.Bericht] = field(default_factory=list)


# [impl->req~MUT-0001~1]
# [impl->req~MUT-0010~1]
# [impl->req~MUT-0014~1]
def mutationsvermerk(
    wurzel: Path,
    oft_lauf: pruefung.OftLauf,
    git: stand.GitLauf,
    berichte: list[Path] | None = None,
    mutmut: list[Path] | None = None,
    vermerk_datei: Path | None = None,
) -> Mutationslauf:
    """Liest alle Mutationsergebnisse, wertet sie je Anforderung aus und schreibt den Vermerk. Ein unbrauchbarer
    Bericht bricht ab, bevor etwas geschrieben ist."""
    konfig = pruefung.lies_konfiguration(wurzel)
    berichte = berichte if berichte is not None else [wurzel / b for b in konfig.mutation_berichte]
    mutmut = mutmut if mutmut is not None else [wurzel / o for o in konfig.mutation_mutmut]
    if not berichte and not mutmut:
        raise mutation.MutationFehler(
            "Keine Mutationsergebnisse angegeben: --bericht oder --mutmut, oder [mutation] in nachweis.toml"
        )
    dateien = mutation.Dateien(wurzel)
    gelesen = [mutation.lies_bericht(b, dateien) for b in berichte]
    gelesen += [mutation.lies_mutmut(o, wurzel) for o in mutmut]

    anforderungen = kennungen.sammle(wurzel / konfig.spezifikationen)
    nachweise = manuell.lies(wurzel / konfig.nachweise)
    with pruefung.trace_quellen(wurzel, konfig, anforderungen, nachweise) as quellen:
        elemente = oft.lies_aspec(oft_lauf(["trace", "-o", "aspec", *quellen]).stdout)
    auswertungen = mutation.werte_aus(gelesen, mutation.stellen(elemente, wurzel), mutation.Quelltexte(wurzel))
    s = stand.ermittle(git, None)
    daten = mutation.vermerk(auswertungen, [b.werkzeug for b in gelesen], s.commit, s.zeitpunkt, __version__)
    datei = vermerk_datei or wurzel / konfig.mutation_vermerk
    mutation.schreibe_vermerk(daten, datei)
    return Mutationslauf(daten, datei, auswertungen, gelesen)


def schreibe(m: matrix.Matrix, ordner: Path, titel: str) -> tuple[Path, Path]:
    html_datei, csv_datei = ordner / "nachweismatrix.html", ordner / "nachweismatrix.csv"
    ausgabe.schreibe_html(m, html_datei, titel)
    ausgabe.schreibe_csv(m, csv_datei)
    return html_datei, csv_datei


def gueltige_baselines(wurzel: Path, git: stand.GitLauf) -> list[freigaben.Baseline]:
    konfig = pruefung.lies_konfiguration(wurzel)
    return freigaben.gueltige(freigaben.baselines(git), freigaben.lies(wurzel / konfig.freigaben))


# [impl->req~ABN-0006~1]
# [impl->req~ABN-0007~1]
def vorbehalte(s: stand.Stand, gueltig: list[freigaben.Baseline]) -> list[str]:
    """Gründe, warum ein Abnahmeprotokoll nur Entwurf ist. Leer heißt: abnahmefähig."""
    gruende = []
    if s.entwurf:
        gruende.append(stand.entwurfsgrund(s))
    if s.baseline == stand.KEINE_BASELINE:
        gruende.append("Es gibt keine Baseline: Der Anforderungsstand ist nicht vom Auftraggeber freigegeben.")
    elif s.baseline not in {b.name for b in gueltig}:
        gruende.append(f"Die Baseline {s.baseline} hat keinen gültigen Freigabedatensatz.")
    return gruende


# [impl->req~ABN-0005~2]
# [impl->req~PRZ-0001~3]
# [impl->req~PRZ-0005~3]
# [impl->req~PRZ-0008~1]
def abnahme(
    wurzel: Path,
    oft_lauf: pruefung.OftLauf,
    git: stand.GitLauf,
    ordner: Path,
    junit_dateien: list[Path] | None = None,
    baseline: str | None = None,
    melde: Callable[[str], None] = lambda _: None,
) -> tuple[matrix.Matrix, list[str], list[Path]]:
    """Schreibt Nachweismatrix, Abnahmeprotokoll und Prüfzeugnis aus EINEM Lauf, also mit demselben Stand.

    Die Gestaltung der PDF aus ``nachweis.toml`` ändert den Bericht nicht; eine fehlerhafte Angabe fällt weg, und
    ``melde`` bekommt den Grund."""
    konfig = pruefung.lies_konfiguration(wurzel)
    m = erzeuge(wurzel, oft_lauf, git, junit_dateien, baseline)
    gruende = vorbehalte(m.stand, gueltige_baselines(wurzel, git))
    html_datei, csv_datei = schreibe(m, ordner, konfig.titel)
    protokoll = dokumente.schreibe_abnahme(m, konfig.projekt, gruende, ordner / "abnahmeprotokoll.html", html_datei.name)
    daten = pruefzeugnis.bericht(m, konfig.projekt, gruende, __version__)
    bericht_datei = pruefzeugnis.schreibe(daten, ordner / pruefzeugnis.DATEI)
    form, fehler = gestaltung.anwenden(konfig.gestaltung, wurzel)
    for grund in fehler:
        melde(grund)
    pdf_datei = pdf.schreibe(daten, ordner / pdf.DATEI, form)
    return m, gruende, [protokoll, html_datei, csv_datei, pdf_datei, bericht_datei]


# [impl->req~ABN-0010~1]
# [impl->req~ABN-0011~1]
def export(
    wurzel: Path,
    oft_lauf: pruefung.OftLauf,
    git: stand.GitLauf,
    ordner: Path,
    junit_dateien: list[Path] | None = None,
    baseline: str | None = None,
    ohne_intern: bool = False,
) -> tuple[matrix.Matrix, list[str], list[Path]]:
    """Schreibt Nachweismatrix (immer vollständig) und Export aus EINEM Lauf, also mit demselben Stand."""
    konfig = pruefung.lies_konfiguration(wurzel)
    m = erzeuge(wurzel, oft_lauf, git, junit_dateien, baseline)
    gruende = vorbehalte(m.stand, gueltige_baselines(wurzel, git))
    html_datei, csv_datei = schreibe(m, ordner, konfig.titel)
    anforderungen = kennungen.sammle(wurzel / konfig.spezifikationen)
    name = "export-ohne-intern.html" if ohne_intern else "export.html"
    dokument = dokumente.schreibe_export(
        m, anforderungen, konfig.projekt, gruende, ordner / name, ohne_intern=ohne_intern, matrix_datei=html_datei.name
    )
    return m, gruende, [dokument, html_datei, csv_datei]


# [impl->req~ABN-0001~1]
def freigabe(
    wurzel: Path, git: stand.GitLauf, baseline: str, ordner: Path
) -> tuple[Path, stand.Stand, aenderungen.Aenderungen | None]:
    """Freigabedokument für den aktuellen Stand; mit Änderungen gegenüber der jüngsten freigegebenen Baseline."""
    konfig = pruefung.lies_konfiguration(wurzel)
    anforderungen = kennungen.sammle(wurzel / konfig.spezifikationen)
    s = stand.ermittle(git, baseline)
    vorige = next((b for b in gueltige_baselines(wurzel, git) if b.name != baseline), None)
    aend = None
    if vorige is not None:
        aend = aenderungen.vergleiche(staende.lies_stand(git, vorige.name), anforderungen, vorige.name, s.commit)
    name = "freigabe-" + baseline.replace("/", "-") + ".html"
    datei = dokumente.schreibe_freigabe(anforderungen, s, baseline, konfig.projekt, ordner / name, aend)
    return datei, s, aend


def aenderungsprotokoll(
    wurzel: Path, git: stand.GitLauf, von: str, bis: str, ordner: Path
) -> tuple[aenderungen.Aenderungen, tuple[Path, Path]]:
    konfig = pruefung.lies_konfiguration(wurzel)
    a = aenderungen.vergleiche(staende.lies_stand(git, von), staende.lies_stand(git, bis), von, bis)
    return a, dokumente.schreibe_aenderungen(a, ordner, konfig.projekt)
