"""Erzeugt Nachweismatrix, Freigabedokument, Änderungsprotokoll und Abnahmeprotokoll eines Projekts."""

from __future__ import annotations

from pathlib import Path

from . import aenderungen, ausgabe, dokumente, freigaben, junit, kennungen, manuell, matrix, oft, pruefung, staende, stand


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

    return matrix.erzeuge(anforderungen, elemente, ergebnisse, nachweise, stand.ermittle(git, baseline))


def schreibe(m: matrix.Matrix, ordner: Path, titel: str) -> tuple[Path, Path]:
    html_datei, csv_datei = ordner / "nachweismatrix.html", ordner / "nachweismatrix.csv"
    ausgabe.schreibe_html(m, html_datei, titel)
    ausgabe.schreibe_csv(m, csv_datei)
    return html_datei, csv_datei


def gueltige_baselines(wurzel: Path, git: stand.GitLauf) -> list[freigaben.Baseline]:
    konfig = pruefung.lies_konfiguration(wurzel)
    return freigaben.gueltige(freigaben.baselines(git), freigaben.lies(wurzel / konfig.freigaben))


# [impl->req~abnahme-vorbehalt~1]
# [impl->req~entwurf-begruendet~1]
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


# [impl->req~abnahmeprotokoll~1]
def abnahme(
    wurzel: Path,
    oft_lauf: pruefung.OftLauf,
    git: stand.GitLauf,
    ordner: Path,
    junit_dateien: list[Path] | None = None,
    baseline: str | None = None,
) -> tuple[matrix.Matrix, list[str], list[Path]]:
    """Schreibt Nachweismatrix und Abnahmeprotokoll aus EINEM Lauf, also mit demselben Stand."""
    konfig = pruefung.lies_konfiguration(wurzel)
    m = erzeuge(wurzel, oft_lauf, git, junit_dateien, baseline)
    gruende = vorbehalte(m.stand, gueltige_baselines(wurzel, git))
    html_datei, csv_datei = schreibe(m, ordner, konfig.titel)
    protokoll = dokumente.schreibe_abnahme(m, konfig.projekt, gruende, ordner / "abnahmeprotokoll.html", html_datei.name)
    return m, gruende, [protokoll, html_datei, csv_datei]


# [impl->req~export~1]
# [impl->req~export-filter~1]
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


# [impl->req~freigabe-dokument~1]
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
