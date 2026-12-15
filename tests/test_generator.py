"""Zusammenspiel: Spezifikation, OpenFastTrace-Bericht (vorgetäuscht), JUnit, Nachweisdatensatz, Git (vorgetäuscht)."""

import subprocess
from pathlib import Path

import pytest

from hilfen import pdf_text
from nachweis import generator, junit, matrix, pruefung

SPEC = """# t Specification

## Purpose
Zweck der Fähigkeit.

## Requirements

### Requirement: Alarm
Das Gerät SHALL alarmieren.

`req~alarm~1`

Needs: impl, utest

#### Scenario: S
- **WHEN** a
- **THEN** b

### Requirement: Genauigkeit
Das Gerät SHALL genau messen.

`req~genau~1`

Needs: meas

#### Scenario: S
- **WHEN** a
- **THEN** b
"""

ASPEC = """<specdocument><specobjects doctype="req">
<specobject><id>alarm</id><version>1</version><sourcefile>openspec/specs/t/spec.md</sourcefile><coverage>
  <needscoverage><needsobj>impl</needsobj><needsobj>utest</needsobj></needscoverage>
  <coveringSpecObjects><coveringSpecObject><id>test_alarm</id><version>1</version><doctype>utest</doctype>
  <coveringStatus>COVERING</coveringStatus></coveringSpecObject></coveringSpecObjects>
</coverage></specobject>
<specobject><id>genau</id><version>1</version><sourcefile>openspec/specs/t/spec.md</sourcefile><coverage>
  <needscoverage><needsobj>meas</needsobj></needscoverage><coveringSpecObjects/></coverage></specobject>
</specobjects></specdocument>"""


def test_matrix_aus_projekt(tmp_path):
    (tmp_path / "openspec/specs/t").mkdir(parents=True)
    (tmp_path / "openspec/specs/t/spec.md").write_text(SPEC, encoding="utf-8")
    (tmp_path / "nachweise").mkdir()
    beispiel = Path(__file__).parent / "daten" / "mp-01-messgenauigkeit.toml"
    text = beispiel.read_text(encoding="utf-8").replace("req~messgenauigkeit~1", "req~genau~1")
    (tmp_path / "nachweise/mp-01.toml").write_text(text, encoding="utf-8")
    (tmp_path / "junit.xml").write_text(
        '<testsuite timestamp="2026-12-04T10:00:00"><testcase classname="t" name="test_alarm"/></testsuite>',
        encoding="utf-8",
    )

    def oft_lauf(args):
        return subprocess.CompletedProcess(args, 0, ASPEC, "")

    def git(args):
        return subprocess.CompletedProcess(args, 0, {"rev-parse": "abc\n", "status": "", "describe": "baseline/1.0\n", "tag": ""}[args[0]], "")

    m = generator.erzeuge(tmp_path, oft_lauf, git, [tmp_path / "junit.xml"])
    assert [(z.kennung, z.ergebnis) for z in m.zeilen] == [("req~alarm", matrix.ERFUELLT), ("req~genau", matrix.ERFUELLT)]
    assert m.stand.baseline == "baseline/1.0" and not m.stand.entwurf

    konfig = pruefung.Konfiguration("openspec/specs", ("src",), titel="Nachweismatrix Testprojekt")
    pdf_datei, csv = generator.schreibe(m, tmp_path / "ausgabe", konfig, [])
    assert pdf_datei.name == "nachweismatrix.pdf" and csv.is_file()
    assert "NACHWEISMATRIX TESTPROJEKT" in pdf_text(pdf_datei)


def test_fehlende_junit_datei_ist_fehler(tmp_path):
    (tmp_path / "openspec/specs").mkdir(parents=True)

    def oft_lauf(args):
        return subprocess.CompletedProcess(args, 0, "<specdocument/>", "")

    with pytest.raises(junit.JunitFehler, match="nicht gefunden"):
        generator.erzeuge(tmp_path, oft_lauf, lambda args: None, [tmp_path / "fehlt.xml"])
