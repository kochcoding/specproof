import subprocess

import pytest

from nachweis import oft, pruefung

SPEC = """# x Specification

## Purpose
Zweck.

## Requirements

### Requirement: A
Das System SHALL a tun.

`req~a~1`

Needs: impl

#### Scenario: S
- **WHEN** a
- **THEN** b
"""


def aspec(*kennungen: tuple[str, str]) -> str:
    objekte = "".join(
        f"<specobject><id>{name}</id><version>{rev}</version>"
        f"<sourcefile>openspec/specs/x/spec.md</sourcefile><coverage/></specobject>"
        for name, rev in kennungen
    )
    return f'<specdocument><specobjects doctype="req">{objekte}</specobjects></specdocument>'


def lauf(stdout: str, rueckgabe: int = 0) -> subprocess.CompletedProcess:
    return subprocess.CompletedProcess(args=[], returncode=rueckgabe, stdout=stdout, stderr="")


@pytest.fixture
def projekt(tmp_path):
    ordner = tmp_path / "openspec" / "specs" / "x"
    ordner.mkdir(parents=True)
    (ordner / "spec.md").write_text(SPEC, encoding="utf-8")
    return tmp_path


def falsches_oft(aspec_text: str, klartext: str, rueckgabe: int):
    def oft_lauf(args):
        return lauf(aspec_text) if "aspec" in args else lauf(klartext, rueckgabe)

    return oft_lauf


def test_vollstaendige_kette_ist_ok(projekt):
    ergebnis = pruefung.pruefe_projekt(projekt, falsches_oft(aspec(("a", "1")), "ok - 2 total", 0))
    assert ergebnis.ok and ergebnis.anforderungen == 1


# [utest~test_nicht_eingelesene_anforderung_wird_gemeldet~1->req~vollstaendig-gelesen~1]
def test_nicht_eingelesene_anforderung_wird_gemeldet(projekt):
    ergebnis = pruefung.pruefe_projekt(projekt, falsches_oft(aspec(), "ok - 0 total", 0))
    assert ergebnis.befunde == [
        "OpenFastTrace hat die Anforderung req~a~1 nicht eingelesen (Format in der Spezifikation prüfen)"
    ]


# [utest~test_kennung_ausserhalb_eines_blocks_wird_gemeldet~1->req~vollstaendig-gelesen~1]
def test_kennung_ausserhalb_eines_blocks_wird_gemeldet(projekt):
    ergebnis = pruefung.pruefe_projekt(projekt, falsches_oft(aspec(("a", "1"), ("fremd", "1")), "ok - 3 total", 0))
    assert ergebnis.befunde == ["OpenFastTrace hat die Kennung req~fremd~1 eingelesen, die in keinem Requirement-Block steht"]


# [utest~test_luecke_laesst_pruefung_scheitern~1->req~luecke-bricht-ab~1]
def test_luecke_laesst_pruefung_scheitern(projekt):
    klartext = "not ok [ in: 0 / 0 | out: 0 / 0 ] req~a~1 (-impl)\n\nnot ok - 1 total, 1 direct, 0 transitive defects"
    ergebnis = pruefung.pruefe_projekt(projekt, falsches_oft(aspec(("a", "1")), klartext, 2))
    assert not ergebnis.ok
    assert "req~a~1 (-impl)" in ergebnis.oft_bericht


# [utest~test_ohne_ergebnis_von_oft_bricht_ab~1->req~luecke-bricht-ab~1]
def test_ohne_ergebnis_von_oft_bricht_ab(projekt):
    with pytest.raises(oft.OftFehler, match="kein Ergebnis"):
        pruefung.pruefe_projekt(projekt, falsches_oft(aspec(("a", "1")), "", 1))


# [utest~test_ok_mit_fehlercode_gilt_nicht_als_ok~1->req~luecke-bricht-ab~1]
def test_ok_mit_fehlercode_gilt_nicht_als_ok():
    ok, _ = pruefung.bewerte_trace(lauf("ok - 2 total", 1))
    assert not ok


def test_konfiguration_aus_datei(tmp_path):
    (tmp_path / "nachweis.toml").write_text('[trace]\nquellen = ["anforderungen", "firmware"]\n', encoding="utf-8")
    konfig = pruefung.lies_konfiguration(tmp_path)
    assert konfig.quellen == ("anforderungen", "firmware")
    assert konfig.spezifikationen == "openspec/specs"


def test_projektangaben_aus_der_konfiguration(tmp_path):
    (tmp_path / "nachweis.toml").write_text(
        '[projekt]\nname = "Logger"\nauftraggeber = "Muster GmbH"\nfreigaben = "kunde/freigaben"\n', encoding="utf-8"
    )
    konfig = pruefung.lies_konfiguration(tmp_path)
    assert (konfig.projekt.name, konfig.projekt.auftraggeber, konfig.projekt.auftragnehmer) == ("Logger", "Muster GmbH", "")
    assert konfig.freigaben == "kunde/freigaben"
