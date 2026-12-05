import csv

from nachweis import ausgabe, matrix
from nachweis.stand import Stand


def beispiel(entwurf: bool = False) -> matrix.Matrix:
    stand = Stand("baseline/1.0", "abc123def456", "2026-12-04T18:00:00+01:00", entwurf)
    return matrix.Matrix(
        stand,
        [
            matrix.Zeile(
                "req~alarm", "2", "Alarm über 28 °C", ("Test",),
                (matrix.Beleg("utest", "test_alarm", matrix.B_BESTANDEN, "abc123def456", "2026-12-04"),),
                matrix.ERFUELLT,
            ),
            matrix.Zeile(
                "req~messung", "1", "Genauigkeit <script>", ("Messung",),
                (matrix.Beleg("meas", "mp-01.toml", matrix.B_DURCHGEFALLEN, "v1.1", "2026-12-03", "M. Muster"),),
                matrix.NICHT_ERFUELLT,
            ),
            matrix.Zeile("req~export", "1", "CSV-Export", ("Test",), (), matrix.NICHT_GEPRUEFT),
        ],
    )


def lies_csv(datei):
    with datei.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.reader(f, delimiter=";"))


# [utest~test_html_und_csv_mit_denselben_zeilen~1->req~matrix-ausgabe~1]
def test_html_und_csv_mit_denselben_zeilen(tmp_path):
    m = beispiel()
    ausgabe.schreibe_html(m, tmp_path / "m.html")
    ausgabe.schreibe_csv(m, tmp_path / "m.csv")
    zeilen = lies_csv(tmp_path / "m.csv")
    assert zeilen[0] == ausgabe.SPALTEN
    assert [z[0] for z in zeilen[1:]] == ["req~alarm", "req~messung", "req~export"]
    assert zeilen[1] == [
        "req~alarm", "2", "Alarm über 28 °C", "Test", "Test: test_alarm – bestanden", "abc123def456", "2026-12-04", "erfüllt"
    ]
    text = (tmp_path / "m.html").read_text(encoding="utf-8")
    for kennung in ("req~alarm", "req~messung", "req~export"):
        assert kennung in text
    assert "Messung: mp-01.toml – nicht bestanden (M. Muster)" in text


# [utest~test_csv_oeffnet_in_excel~1->req~matrix-ausgabe~1]
def test_csv_oeffnet_in_excel(tmp_path):
    ausgabe.schreibe_csv(beispiel(), tmp_path / "m.csv")
    roh = (tmp_path / "m.csv").read_bytes()
    assert roh.startswith(b"\xef\xbb\xbf"), "BOM, damit Excel UTF-8 erkennt"
    assert b";" in roh.splitlines()[0]


# [utest~test_zusammenfassung_oben~1->req~matrix-ausgabe~1]
def test_zusammenfassung_oben(tmp_path):
    ausgabe.schreibe_html(beispiel(), tmp_path / "m.html")
    text = (tmp_path / "m.html").read_text(encoding="utf-8")
    summe = text.index("3 Anforderungen")
    assert summe < text.index("<table>")
    for teil in ("1 erfüllt", "1 nicht erfüllt", "1 nicht geprüft"):
        assert teil in text[summe:text.index("<table>")]


# [utest~test_kopf_nennt_stand_ohne_entwurf~1->req~versionsstempel~1]
def test_kopf_nennt_stand_ohne_entwurf(tmp_path):
    ausgabe.schreibe_html(beispiel(), tmp_path / "m.html")
    text = (tmp_path / "m.html").read_text(encoding="utf-8")
    assert "baseline/1.0" in text and "abc123def456" in text and "2026-12-04T18:00:00+01:00" in text
    assert ausgabe.ENTWURF not in text


# [utest~test_entwurf_ist_sichtbar_vermerkt~1->req~versionsstempel~1]
def test_entwurf_ist_sichtbar_vermerkt(tmp_path):
    ausgabe.schreibe_html(beispiel(entwurf=True), tmp_path / "m.html")
    text = (tmp_path / "m.html").read_text(encoding="utf-8")
    assert f'<div class="entwurf">{ausgabe.ENTWURF}' in text
    assert text.index(ausgabe.ENTWURF) < text.index("<table>")


def test_html_maskiert_eingaben(tmp_path):
    ausgabe.schreibe_html(beispiel(), tmp_path / "m.html")
    text = (tmp_path / "m.html").read_text(encoding="utf-8")
    assert "<script>" not in text and "&lt;script&gt;" in text


# [utest~test_matrix_nennt_ursache_des_entwurfs~1->req~entwurf-begruendet~1]
def test_matrix_nennt_ursache_des_entwurfs(tmp_path):
    m = beispiel()
    m.stand = Stand("baseline/1.0", "abc123def456", "2026-12-04T18:00:00+01:00", True, ("__pycache__/",))
    ausgabe.schreibe_html(m, tmp_path / "m.html")
    t = (tmp_path / "m.html").read_text(encoding="utf-8")
    assert ausgabe.ENTWURF in t and "__pycache__/" in t
