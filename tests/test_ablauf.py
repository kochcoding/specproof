import os
import subprocess
import sys
from pathlib import Path

from hilfen import GitRepo
from nachweis import ablauf, oft
from nachweis.__main__ import main


def schritt(name: str, code: int, protokoll: list[str]) -> ablauf.Schritt:
    def ausfuehren() -> int:
        protokoll.append(name)
        return code

    return ablauf.Schritt(name, ausfuehren)


# [utest~test_alles_gruen_ergibt_0~1->req~ci-ablauf~1]
def test_alles_gruen_ergibt_0():
    gelaufen: list[str] = []
    assert ablauf.fuehre_aus([schritt("a", 0, gelaufen), schritt("b", 0, gelaufen)]) == 0
    assert gelaufen == ["a", "b"]


# [utest~test_alle_schritte_laufen_auch_nach_fehlschlag~1->req~ci-ablauf~1]
def test_alle_schritte_laufen_auch_nach_fehlschlag(capsys):
    gelaufen: list[str] = []
    code = ablauf.fuehre_aus(
        [schritt("OpenSpec", 0, gelaufen), schritt("Prüfung", 1, gelaufen), schritt("Abnahme", 0, gelaufen)]
    )
    assert code == 1 and gelaufen == ["OpenSpec", "Prüfung", "Abnahme"]
    assert "Prüfung: fehlgeschlagen (Rückgabewert 1)" in capsys.readouterr().out


# [utest~test_ausnahme_wird_rueckgabewert_2~1->req~ci-ablauf~1]
def test_ausnahme_wird_rueckgabewert_2():
    gelaufen: list[str] = []

    def kaputt() -> int:
        raise oft.OftFehler("kein Ergebnis")

    code = ablauf.fuehre_aus([ablauf.Schritt("Prüfung", kaputt), schritt("Abnahme", 0, gelaufen)], (oft.OftFehler,))
    assert code == 2 and gelaufen == ["Abnahme"]


# [utest~test_openspec_mit_fester_version_ohne_nutzungsdaten~1->req~ci-ablauf~1]
def test_openspec_mit_fester_version_ohne_nutzungsdaten(tmp_path):
    aufrufe = []

    def lauf(befehl, cwd, env):
        aufrufe.append((befehl, cwd, env))
        return subprocess.CompletedProcess(befehl, 0, "", "")

    assert ablauf.validiere_openspec(tmp_path, lauf, lambda name: "/usr/bin/npx") == 0
    ((befehl, cwd, env),) = aufrufe
    assert befehl[:3] == ["/usr/bin/npx", "--yes", f"@fission-ai/openspec@{ablauf.OPENSPEC_VERSION}"]
    assert "--strict" in befehl and cwd == tmp_path
    assert env["DO_NOT_TRACK"] == "1" and env["OPENSPEC_TELEMETRY"] == "0"


def test_ohne_npx_meldung_mit_abhilfe(tmp_path, capsys):
    assert ablauf.validiere_openspec(tmp_path, finde=lambda name: None) == 2
    assert "setup-node" in capsys.readouterr().out


def git_mit(ausgabe: str, code: int = 0):
    return lambda args: subprocess.CompletedProcess(["git", *args], code, ausgabe, "")


# [utest~test_flacher_klon_wird_erkannt~1->req~flacher-checkout~1]
def test_flacher_klon_wird_erkannt():
    meldung = ablauf.pruefe_klon(git_mit("true\n"))
    assert meldung is not None and "fetch-depth: 0" in meldung


# [utest~test_voller_klon_und_ordner_ohne_git~1->req~flacher-checkout~1]
def test_voller_klon_und_ordner_ohne_git():
    assert ablauf.pruefe_klon(git_mit("false\n")) is None
    assert ablauf.pruefe_klon(git_mit("", 128)) is None


def test_ci_bricht_bei_flachem_klon_vor_der_pruefung_ab(git_repo, tmp_path, capsys):
    git_repo.schreibe("a.txt", "1")
    git_repo.commit()
    git_repo.schreibe("a.txt", "2")
    git_repo.commit()
    flach = GitRepo.__new__(GitRepo)  # ohne git init: der Klon legt das Repository an
    flach.wurzel = tmp_path / "flach"
    subprocess.run(
        ["git", "clone", "-q", "--depth", "1", git_repo.wurzel.as_uri(), str(flach.wurzel)], check=True, capture_output=True
    )

    assert main(["ci", "--wurzel", str(flach.wurzel)]) == 2
    assert "fetch-depth: 0" in capsys.readouterr().err
    assert not (flach.wurzel / "ausgabe").exists()


def test_version_auf_der_kommandozeile(capsys):
    from nachweis import __version__

    try:
        main(["--version"])
    except SystemExit as ende:
        assert ende.code == 0
    assert capsys.readouterr().out.strip() == f"nachweis {__version__}"


def test_kommandozeile_kennt_ci_und_init():
    hilfe = subprocess.run(
        [sys.executable, "-m", "nachweis", "--help"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        cwd=Path(__file__).resolve().parents[1],
        env={**os.environ, "PYTHONPATH": str(Path(__file__).resolve().parents[1] / "src")},
    )
    assert "ci" in hilfe.stdout and "init" in hilfe.stdout


CACHE = Path(__file__).resolve().parents[1] / ".cache"


def projekt_ohne_software(git_repo, urteil: str | None = "bestanden"):
    from hilfen import messprotokoll
    from nachweis import grundausstattung

    grundausstattung.lege_an(git_repo.wurzel, ohne_code=True)
    if urteil is not None:
        git_repo.schreibe("nachweise/mp-01.toml", messprotokoll("req~beispiel-messgenauigkeit~1", urteil))
    git_repo.commit("Projekt ohne Software")
    return git_repo.wurzel


# [utest~test_ci_alles_in_ordnung_schreibt_die_dokumente~1->req~ci-ablauf~1]
def test_ci_alles_in_ordnung_schreibt_die_dokumente(git_repo, monkeypatch):
    monkeypatch.setenv("NACHWEIS_CACHE", str(CACHE))
    monkeypatch.setattr(ablauf, "validiere_openspec", lambda wurzel: 0)
    wurzel = projekt_ohne_software(git_repo)

    assert main(["ci", "--wurzel", str(wurzel)]) == 0
    for name in ("abnahmeprotokoll.html", "nachweismatrix.html", "nachweismatrix.csv", "trace.html"):
        assert (wurzel / "ausgabe" / name).is_file(), name


# [utest~test_ci_schreibt_die_dokumente_auch_bei_luecke~1->req~ci-ablauf~1]
def test_ci_schreibt_die_dokumente_auch_bei_luecke(git_repo, monkeypatch, capsys):
    monkeypatch.setenv("NACHWEIS_CACHE", str(CACHE))
    monkeypatch.setattr(ablauf, "validiere_openspec", lambda wurzel: 0)
    wurzel = projekt_ohne_software(git_repo, urteil=None)  # kein Messprotokoll: Lücke

    assert main(["ci", "--wurzel", str(wurzel)]) == 1
    assert (wurzel / "ausgabe" / "abnahmeprotokoll.html").is_file()
    ausgabe = capsys.readouterr().out
    assert "Nachweiskette prüfen: fehlgeschlagen" in ausgabe
    assert "Abnahmeprotokoll und Nachweismatrix: fehlgeschlagen" in ausgabe


# [utest~test_init_nennt_angelegt_und_vorhanden~1->req~init-grundausstattung~1]
def test_init_nennt_angelegt_und_vorhanden(tmp_path, capsys):
    assert main(["init", "--wurzel", str(tmp_path)]) == 0
    erste = capsys.readouterr().out
    assert "angelegt:               nachweis.toml" in erste and "vorhanden" not in erste
    assert main(["init", "--wurzel", str(tmp_path)]) == 0
    zweite = capsys.readouterr().out
    assert "vorhanden, unverändert: nachweis.toml" in zweite and "angelegt:" not in zweite
    assert "rules:" in zweite  # openspec/config.yaml war schon da: Regeln zum Übernehmen
