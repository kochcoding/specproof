from pathlib import Path

import pytest

from nachweis import manuell

BEISPIEL = Path(__file__).parent / "daten" / "mp-01-messgenauigkeit.toml"

VOLLSTAENDIG = """kennung = "req~x~2"
methode = "inspektion"
version = "v2.0"
datum = 2026-12-01
pruefer = "M. Muster"
urteil = "nicht bestanden"
"""


# [utest~test_vollstaendiges_messprotokoll_wird_gelesen~1->req~manueller-nachweis~1]
def test_vollstaendiges_messprotokoll_wird_gelesen():
    n = manuell.lies_datei(BEISPIEL)
    assert (n.kennung, n.art, n.version, n.datum, n.pruefer, n.urteil) == (
        "req~messgenauigkeit~1",
        "meas",
        "v1.1 (a3f9c2e)",
        "2026-12-03",
        "M. Muster",
        "bestanden",
    )


@pytest.mark.parametrize("angabe", manuell.PFLICHT)
# [utest~test_fehlende_pflichtangabe_nennt_datei_und_angabe~1->req~manueller-nachweis~1]
def test_fehlende_pflichtangabe_nennt_datei_und_angabe(tmp_path, angabe):
    datei = tmp_path / "unvollstaendig.toml"
    datei.write_text("\n".join(z for z in VOLLSTAENDIG.splitlines() if not z.startswith(angabe)), encoding="utf-8")
    with pytest.raises(manuell.ManuellFehler) as fehler:
        manuell.lies_datei(datei)
    assert "unvollstaendig.toml" in str(fehler.value) and f"„{angabe}“" in str(fehler.value)


# [utest~test_ungueltige_methode_wird_abgelehnt~1->req~manueller-nachweis~1]
def test_ungueltige_methode_wird_abgelehnt(tmp_path):
    datei = tmp_path / "m.toml"
    datei.write_text(VOLLSTAENDIG.replace("inspektion", "bauchgefuehl"), encoding="utf-8")
    with pytest.raises(manuell.ManuellFehler, match="methode"):
        manuell.lies_datei(datei)


def test_datum_als_text_und_urteil_nicht_bestanden(tmp_path):
    datei = tmp_path / "m.toml"
    datei.write_text(VOLLSTAENDIG.replace("2026-12-01", '"2026-12-01"'), encoding="utf-8")
    n = manuell.lies_datei(datei)
    assert n.datum == "2026-12-01" and n.urteil == "nicht bestanden" and n.art == "insp"


def test_ordner_ohne_nachweise(tmp_path):
    assert manuell.lies(tmp_path / "gibt-es-nicht") == []
