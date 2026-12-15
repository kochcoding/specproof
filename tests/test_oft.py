import hashlib
import io
import zipfile

import pytest

from nachweis import oft


def zip_mit_programm(inhalt: bytes) -> bytes:
    puffer = io.BytesIO()
    with zipfile.ZipFile(puffer, "w") as archiv:
        archiv.writestr("oft", inhalt)
    return puffer.getvalue()


@pytest.fixture
def ohne_vorgabe(monkeypatch):
    monkeypatch.delenv("NACHWEIS_OFT", raising=False)


# [utest~test_falsche_pruefsumme_verwirft_archiv~1->req~KET-0004~1]
def test_falsche_pruefsumme_verwirft_archiv(tmp_path, ohne_vorgabe):
    geladen = []

    def lade(url):
        geladen.append(url)
        return zip_mit_programm(b"manipuliert")

    with pytest.raises(oft.PruefsummenFehler):
        oft.hole(tmp_path, lade=lade, system="Windows", maschine="AMD64")
    assert geladen == [oft.BASIS_URL + "openfasttrace-windows-x64.zip"]
    assert not any(tmp_path.rglob("oft*")), "bei falscher Prüfsumme darf nichts entpackt werden"


# [utest~test_richtige_pruefsumme_legt_programm_ab~1->req~KET-0004~1]
def test_richtige_pruefsumme_legt_programm_ab(tmp_path, monkeypatch, ohne_vorgabe):
    archiv = zip_mit_programm(b"echtes programm")
    monkeypatch.setitem(
        oft.PAKETE, ("windows", "x64"), oft.Paket("openfasttrace-windows-x64.zip", hashlib.sha256(archiv).hexdigest())
    )
    programm = oft.hole(tmp_path, lade=lambda url: archiv, system="Windows", maschine="AMD64")
    assert programm.name == "oft.exe"
    assert programm.read_bytes() == b"echtes programm"
    assert oft.VERSION in programm.parent.name


# [utest~test_version_und_pruefsummen_sind_festgelegt~1->req~KET-0004~1]
def test_version_und_pruefsummen_sind_festgelegt():
    assert oft.VERSION == "4.12.1"
    for paket in oft.PAKETE.values():
        assert len(paket.sha256) == 64 and int(paket.sha256, 16) >= 0


def test_vorhandenes_programm_wird_nicht_neu_geladen(tmp_path, monkeypatch, ohne_vorgabe):
    archiv = zip_mit_programm(b"x")
    monkeypatch.setitem(oft.PAKETE, ("windows", "x64"), oft.Paket("a.zip", hashlib.sha256(archiv).hexdigest()))
    oft.hole(tmp_path, lade=lambda url: archiv, system="Windows", maschine="AMD64")

    def darf_nicht_laden(url):
        raise AssertionError("zweiter Download")

    oft.hole(tmp_path, lade=darf_nicht_laden, system="Windows", maschine="AMD64")


def test_vorgabe_ueber_umgebungsvariable(tmp_path, monkeypatch):
    programm = tmp_path / "mein-oft"
    programm.write_bytes(b"")
    monkeypatch.setenv("NACHWEIS_OFT", str(programm))
    assert oft.hole(tmp_path / "cache") == programm


@pytest.mark.parametrize(
    "system, maschine, erwartet",
    [("Windows", "AMD64", ("windows", "x64")), ("Linux", "x86_64", ("linux", "x64")), ("Darwin", "arm64", ("macos", "arm64"))],
)
def test_plattform(system, maschine, erwartet):
    assert oft.plattform(system, maschine) == erwartet


def test_unbekannte_plattform_nennt_ausweg():
    with pytest.raises(oft.OftFehler, match="NACHWEIS_OFT"):
        oft.paket_fuer("linux", "riscv64")


ASPEC = """<?xml version="1.0" encoding="UTF-8"?>
<specdocument>
  <specobjects doctype="req">
    <specobject>
      <id>a</id><version>1</version>
      <sourcefile>openspec\\specs\\x\\spec.md</sourcefile>
      <coverage><deepCoverageStatus>COVERED</deepCoverageStatus></coverage>
    </specobject>
    <specobject>
      <id>b</id><version>2</version>
      <sourcefile>openspec/specs/x/spec.md</sourcefile>
      <coverage>
        <deepCoverageStatus>UNCOVERED</deepCoverageStatus>
        <uncoveredTypes><uncoveredType>utest</uncoveredType></uncoveredTypes>
      </coverage>
    </specobject>
  </specobjects>
  <specobjects doctype="impl">
    <specobject><id>a-123</id><version>0</version><sourcefile>src\\a.py</sourcefile><coverage/></specobject>
  </specobjects>
</specdocument>"""


def test_lies_aspec():
    elemente = {e.kennung: e for e in oft.lies_aspec(ASPEC)}
    assert set(elemente) == {"req~a~1", "req~b~2", "impl~a-123~0"}
    assert elemente["req~a~1"].abgedeckt and elemente["req~a~1"].quelldatei == "openspec/specs/x/spec.md"
    assert not elemente["req~b~2"].abgedeckt and elemente["req~b~2"].fehlende_arten == ("utest",)


def test_unlesbarer_aspec_ist_werkzeugfehler():
    with pytest.raises(oft.OftFehler):
        oft.lies_aspec("kein xml")
