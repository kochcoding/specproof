import subprocess
from pathlib import Path

import pytest

from hilfen import anforderung_md, spec_md
from nachweis import freigaben, pruefung, stand

BEISPIEL = Path(__file__).parent / "daten" / "freigaben" / "baseline-1.0.toml"
COMMIT = "a3f9c2e81b07d4e5f60718293a4b5c6d7e8f9012"


def datensatz(ordner: Path, baseline="baseline/1.0", commit=COMMIT[:12], dokument="freigabe.pdf", mit_dokument=True):
    ordner.mkdir(parents=True, exist_ok=True)
    datei = ordner / (baseline.replace("/", "-") + ".toml")
    datei.write_text(
        f'baseline = "{baseline}"\ncommit = "{commit}"\ndatum = 2026-12-10\n'
        f'freigegeben_von = "M. Muster"\ndokument = "{dokument}"\n',
        encoding="utf-8",
    )
    if mit_dokument:
        (ordner / dokument).write_bytes(b"%PDF-1.4 Platzhalter")
    return freigaben.lies_datei(datei)


def test_beispieldatensatz_ist_gueltig():
    f = freigaben.lies_datei(BEISPIEL)
    assert (f.baseline, f.commit, f.datum, f.dokument) == (
        "baseline/1.0",
        "a3f9c2e81b07",
        "2026-12-10",
        "baseline-1.0-unterschrieben.pdf",
    )


@pytest.mark.parametrize("angabe", freigaben.PFLICHT)
def test_fehlende_freigabeangabe_nennt_datei_und_angabe(tmp_path, angabe):
    text = BEISPIEL.read_text(encoding="utf-8")
    datei = tmp_path / "unvollstaendig.toml"
    datei.write_text("\n".join(z for z in text.splitlines() if not z.startswith(angabe)), encoding="utf-8")
    with pytest.raises(freigaben.FreigabeFehler) as fehler:
        freigaben.lies_datei(datei)
    assert "unvollstaendig.toml" in str(fehler.value) and f"„{angabe}“" in str(fehler.value)


def test_ungueltiger_commit_wird_abgelehnt(tmp_path):
    with pytest.raises(freigaben.FreigabeFehler, match="commit"):
        datensatz(tmp_path / "freigaben", commit="abc")


# [utest~test_tag_ohne_freigabedatensatz~1->req~baseline-belegt~1]
def test_tag_ohne_freigabedatensatz():
    befunde = freigaben.pruefe([freigaben.Baseline("baseline/1.0", COMMIT)], [])
    assert len(befunde) == 1 and "baseline/1.0" in befunde[0] and "keinen Freigabedatensatz" in befunde[0]


# [utest~test_verschobener_tag_nennt_beide_commits~1->req~baseline-belegt~1]
def test_verschobener_tag_nennt_beide_commits(tmp_path):
    f = datensatz(tmp_path / "freigaben")
    befunde = freigaben.pruefe([freigaben.Baseline("baseline/1.0", "0" * 40)], [f])
    assert len(befunde) == 1 and "000000000000" in befunde[0] and COMMIT[:12] in befunde[0]


# [utest~test_fehlendes_freigabedokument~1->req~baseline-belegt~1]
def test_fehlendes_freigabedokument(tmp_path):
    f = datensatz(tmp_path / "freigaben", mit_dokument=False)
    befunde = freigaben.pruefe([freigaben.Baseline("baseline/1.0", COMMIT)], [f])
    assert befunde == ["freigaben/baseline-1.0.toml: Freigabedokument freigabe.pdf fehlt neben dem Datensatz"]


# [utest~test_belegte_baseline_ohne_befund~1->req~baseline-belegt~1]
def test_belegte_baseline_ohne_befund(tmp_path):
    f = datensatz(tmp_path / "freigaben")
    baseline = freigaben.Baseline("baseline/1.0", COMMIT)
    assert freigaben.pruefe([baseline], [f]) == []
    assert freigaben.gueltige([baseline], [f]) == [baseline]


def test_datensatz_ohne_tag_ist_kein_befund(tmp_path):
    # Zwischen Ablage der Unterschrift und dem Setzen des Tags ist das der normale Zustand.
    assert freigaben.pruefe([], [datensatz(tmp_path / "freigaben")]) == []


def test_ohne_git_keine_baselines():
    def kein_git(args):
        return subprocess.CompletedProcess(args, 128, "", "not a git repository")

    assert freigaben.baselines(kein_git) == []


# [itest~test_baseline_pruefung_mit_echtem_git~1->req~baseline-belegt~1]
def test_baseline_pruefung_mit_echtem_git(git_repo):
    git_repo.schreibe("openspec/specs/x/spec.md", spec_md(anforderung_md("req~a~1", "A")))
    commit = git_repo.commit()
    git_repo.tag("baseline/1.0")  # annotiert: Tag-Objekt ≠ Commit
    git_repo.tag("baseline/0.9", annotiert=False)
    git = stand.git_lauf(git_repo.wurzel)

    gefunden = {b.name: b.commit for b in freigaben.baselines(git)}
    assert gefunden == {"baseline/1.0": commit, "baseline/0.9": commit}

    datensatz(git_repo.wurzel / "freigaben", "baseline/1.0", commit[:10])
    befunde = freigaben.pruefe(freigaben.baselines(git), freigaben.lies(git_repo.wurzel / "freigaben"))
    assert befunde == ["Baseline-Tag baseline/0.9 hat keinen Freigabedatensatz – ein Tag ohne Freigabe ist keine Baseline"]


# [itest~test_pruefung_meldet_unbelegte_baseline~1->req~baseline-belegt~1]
def test_pruefung_meldet_unbelegte_baseline(git_repo):
    git_repo.schreibe("openspec/specs/x/spec.md", spec_md(anforderung_md("req~a~1", "A", needs="impl")))
    git_repo.commit()
    git_repo.tag("baseline/1.0")
    aspec = (
        '<specdocument><specobjects doctype="req"><specobject><id>a</id><version>1</version>'
        "<sourcefile>openspec/specs/x/spec.md</sourcefile><coverage/></specobject></specobjects></specdocument>"
    )

    def oft_lauf(args):
        return subprocess.CompletedProcess(args, 0, aspec if "aspec" in args else "ok - 2 total", "")

    ergebnis = pruefung.pruefe_projekt(git_repo.wurzel, oft_lauf)
    assert not ergebnis.ok
    assert any("baseline/1.0" in b and "keinen Freigabedatensatz" in b for b in ergebnis.befunde)
