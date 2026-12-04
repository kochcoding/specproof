import pytest

from nachweis import junit


def schreibe(tmp_path, inhalt, name="junit.xml"):
    datei = tmp_path / name
    datei.write_text(inhalt, encoding="utf-8")
    return datei


PYTEST_XML = """<?xml version="1.0" encoding="utf-8"?>
<testsuites><testsuite name="pytest" timestamp="2026-12-04T17:31:00.123456+01:00">
  <testcase classname="tests.test_a" name="test_gut" time="0.01"/>
  <testcase classname="tests.test_a" name="test_rot" time="0.01"><failure message="assert"/></testcase>
  <testcase classname="tests.test_a" name="test_kaputt" time="0.01"><error message="boom"/></testcase>
  <testcase classname="tests.test_a" name="test_aus" time="0.01"><skipped message="später"/></testcase>
  <testcase classname="tests.test_a" name="test_param[a]" time="0.01"/>
  <testcase classname="tests.test_a" name="test_param[b]" time="0.01"><failure/></testcase>
</testsuite></testsuites>"""


def test_status_je_test(tmp_path):
    ergebnisse = junit.lies([schreibe(tmp_path, PYTEST_XML)])
    assert {n: e.status for n, e in ergebnisse.items()} == {
        "test_gut": junit.BESTANDEN,
        "test_rot": junit.FEHLGESCHLAGEN,
        "test_kaputt": junit.FEHLER,
        "test_aus": junit.UEBERSPRUNGEN,
        "test_param": junit.FEHLGESCHLAGEN,
    }
    assert ergebnisse["test_gut"].datum == "2026-12-04"


def test_varianten_das_schlechteste_zaehlt(tmp_path):
    assert junit.lies([schreibe(tmp_path, PYTEST_XML)])["test_param"].status == junit.FEHLGESCHLAGEN


def test_einzelne_testsuite_ohne_huelle(tmp_path):
    xml = '<testsuite name="unity"><testcase classname="test_temp" name="test_alarm"/></testsuite>'
    assert junit.lies([schreibe(tmp_path, xml)])["test_alarm"].status == junit.BESTANDEN


def test_gleicher_name_in_zwei_gruppen_ist_mehrdeutig(tmp_path):
    xml = (
        "<testsuites><testsuite>"
        '<testcase classname="tests.test_a" name="test_x"/><testcase classname="tests.test_b" name="test_x"/>'
        "</testsuite></testsuites>"
    )
    with pytest.raises(junit.JunitFehler, match="nicht eindeutig"):
        junit.lies([schreibe(tmp_path, xml)])


def test_mehrere_dateien(tmp_path):
    a = schreibe(tmp_path, '<testsuite><testcase classname="a" name="test_eins"/></testsuite>', "a.xml")
    b = schreibe(tmp_path, '<testsuite><testcase classname="b" name="test_zwei"><failure/></testcase></testsuite>', "b.xml")
    ergebnisse = junit.lies([a, b])
    assert ergebnisse["test_eins"].status == junit.BESTANDEN and ergebnisse["test_zwei"].status == junit.FEHLGESCHLAGEN


def test_unlesbare_datei(tmp_path):
    with pytest.raises(junit.JunitFehler, match="nicht lesbar"):
        junit.lies([schreibe(tmp_path, "kein xml")])
