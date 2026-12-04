"""Erzeugt die Nachweismatrix eines Projekts aus Spezifikationen, OpenFastTrace, JUnit und Nachweisdatensätzen."""

from __future__ import annotations

from pathlib import Path

from . import ausgabe, junit, kennungen, manuell, matrix, oft, pruefung, stand


def erzeuge(
    wurzel: Path,
    oft_lauf: pruefung.OftLauf,
    git: stand.GitLauf,
    junit_dateien: list[Path] | None = None,
    baseline: str | None = None,
) -> matrix.Matrix:
    konfig = pruefung.lies_konfiguration(wurzel)
    anforderungen = kennungen.sammle(wurzel / konfig.spezifikationen)
    elemente = oft.lies_aspec(oft_lauf(["trace", "-o", "aspec", *pruefung.vorhandene_quellen(wurzel, konfig)]).stdout)

    dateien = junit_dateien if junit_dateien is not None else [wurzel / j for j in konfig.junit]
    fehlend = [d for d in dateien if not d.is_file()]
    if fehlend:
        raise junit.JunitFehler(f"Testergebnis nicht gefunden: {', '.join(str(d) for d in fehlend)}")
    ergebnisse = junit.lies(dateien)
    nachweise = manuell.lies(wurzel / konfig.nachweise)

    return matrix.erzeuge(anforderungen, elemente, ergebnisse, nachweise, stand.ermittle(git, baseline))


def schreibe(m: matrix.Matrix, ordner: Path, titel: str) -> tuple[Path, Path]:
    html_datei, csv_datei = ordner / "nachweismatrix.html", ordner / "nachweismatrix.csv"
    ausgabe.schreibe_html(m, html_datei, titel)
    ausgabe.schreibe_csv(m, csv_datei)
    return html_datei, csv_datei
