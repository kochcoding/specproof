import csv
from dataclasses import replace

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


# [utest~test_html_und_csv_mit_denselben_zeilen~1->req~MAT-0006~4]
def test_html_und_csv_mit_denselben_zeilen(tmp_path):
    m = beispiel()
    ausgabe.schreibe_html(m, tmp_path / "m.html")
    ausgabe.schreibe_csv(m, tmp_path / "m.csv")
    zeilen = lies_csv(tmp_path / "m.csv")
    assert zeilen[0] == ausgabe.SPALTEN
    assert [z[0] for z in zeilen[1:]] == ["req~alarm", "req~messung", "req~export"]
    assert zeilen[1] == [
        "req~alarm", "2", "Alarm über 28 °C", "Test", "Test: test_alarm – bestanden", "abc123def456", "2026-12-04", "erfüllt",
        "MUST", "", "", "",
    ]
    text = (tmp_path / "m.html").read_text(encoding="utf-8")
    for kennung in ("req~alarm", "req~messung", "req~export"):
        assert kennung in text
    assert "Messung: mp-01.toml – nicht bestanden (M. Muster)" in text


# [utest~test_csv_oeffnet_in_excel~1->req~MAT-0006~4]
def test_csv_oeffnet_in_excel(tmp_path):
    ausgabe.schreibe_csv(beispiel(), tmp_path / "m.csv")
    roh = (tmp_path / "m.csv").read_bytes()
    assert roh.startswith(b"\xef\xbb\xbf"), "BOM, damit Excel UTF-8 erkennt"
    assert b";" in roh.splitlines()[0]


# [utest~test_zusammenfassung_oben~1->req~MAT-0006~4]
def test_zusammenfassung_oben(tmp_path):
    ausgabe.schreibe_html(beispiel(), tmp_path / "m.html")
    text = (tmp_path / "m.html").read_text(encoding="utf-8")
    summe = text.index("3 Anforderungen")
    assert summe < text.index("<table>")
    for teil in ("1 erfüllt", "1 nicht erfüllt", "1 nicht geprüft"):
        assert teil in text[summe:text.index("<table>")]


# [utest~test_kopf_nennt_stand_ohne_entwurf~1->req~MAT-0005~2]
def test_kopf_nennt_stand_ohne_entwurf(tmp_path):
    ausgabe.schreibe_html(beispiel(), tmp_path / "m.html")
    text = (tmp_path / "m.html").read_text(encoding="utf-8")
    assert "baseline/1.0" in text and "abc123def456" in text and "2026-12-04T18:00:00+01:00" in text
    assert ausgabe.ENTWURF not in text


# [utest~test_kopf_nennt_den_tag_neben_dem_commit~1->req~MAT-0005~2]
def test_kopf_nennt_den_tag_neben_dem_commit(tmp_path):
    m = beispiel()
    ausgabe.schreibe_html(replace(m, stand=replace(m.stand, tags=("v1.0.0",))), tmp_path / "m.html")
    assert "<dd>abc123def456 (v1.0.0)</dd>" in (tmp_path / "m.html").read_text(encoding="utf-8")
    # Gegenprobe: ohne Tag nur der Commit.
    ausgabe.schreibe_html(m, tmp_path / "ohne.html")
    assert "<dd>abc123def456</dd>" in (tmp_path / "ohne.html").read_text(encoding="utf-8")


# [utest~test_entwurf_ist_sichtbar_vermerkt~1->req~MAT-0005~2]
def test_entwurf_ist_sichtbar_vermerkt(tmp_path):
    ausgabe.schreibe_html(beispiel(entwurf=True), tmp_path / "m.html")
    text = (tmp_path / "m.html").read_text(encoding="utf-8")
    assert f'<div class="entwurf">{ausgabe.ENTWURF}' in text
    assert text.index(ausgabe.ENTWURF) < text.index("<table>")


def test_html_maskiert_eingaben(tmp_path):
    ausgabe.schreibe_html(beispiel(), tmp_path / "m.html")
    text = (tmp_path / "m.html").read_text(encoding="utf-8")
    assert "<script>" not in text and "&lt;script&gt;" in text


# [utest~test_matrix_nennt_ursache_des_entwurfs~1->req~ABN-0007~1]
def test_matrix_nennt_ursache_des_entwurfs(tmp_path):
    m = beispiel()
    m.stand = Stand("baseline/1.0", "abc123def456", "2026-12-04T18:00:00+01:00", True, ("__pycache__/",))
    ausgabe.schreibe_html(m, tmp_path / "m.html")
    t = (tmp_path / "m.html").read_text(encoding="utf-8")
    assert ausgabe.ENTWURF in t and "__pycache__/" in t


# ---------------------------------------------------------------- Stufen und Verlauf (1.1.0)

SPALTEN_1_0 = ["Kennung", "Revision", "Titel", "Methode", "Beleg", "Geprüfte Version", "Datum", "Ergebnis"]


def mit_stufen() -> matrix.Matrix:
    m = beispiel()
    m.zeilen += [
        matrix.Zeile(
            "req~iphone", "1", "Läuft auf dem iPhone 11", ("Test",),
            (matrix.Beleg("anal", "an-01.toml", matrix.B_UNUMSETZBAR, "v1", "2026-12-05", "M. Muster", "Funktion X fehlt"),),
            matrix.BEGRUENDET, stufe="SHOULD",
        ),
        matrix.Zeile("req~fahrenheit", "1", "Fahrenheit", ("Test",), (), matrix.OPTIONAL, stufe="MAY"),
        matrix.Zeile(
            "req~genau", "1", "Genauigkeit", ("Messung",),
            (matrix.Beleg("meas", "mp-02.toml", matrix.B_BESTANDEN, "v1.2", "2026-03-15", "M. Muster"),),
            matrix.ERFUELLT,
            verlauf=(matrix.Beleg("meas", "mp-01.toml", matrix.B_DURCHGEFALLEN, "v1.1", "2026-03-01", "M. Muster"),),
        ),
    ]
    return m


# [utest~test_bisherige_spalten_bleiben_vorn~1->req~MAT-0006~4]
def test_bisherige_spalten_bleiben_vorn(tmp_path):
    ausgabe.schreibe_csv(mit_stufen(), tmp_path / "m.csv")
    kopf, *zeilen = lies_csv(tmp_path / "m.csv")
    assert kopf[:8] == SPALTEN_1_0 and kopf[8:10] == ["Verbindlichkeit", "Verlauf"] and kopf[10:] == ["Mutation", "Bereich"]
    nach_kennung = {z[0]: z for z in zeilen}
    assert nach_kennung["req~iphone"][7:9] == ["begründet nicht umgesetzt", "SHOULD"]
    assert "Funktion X fehlt" in nach_kennung["req~iphone"][4]
    assert nach_kennung["req~genau"][9] == "Messung: mp-01.toml vom 2026-03-01 – nicht bestanden"


# [utest~test_zusammenfassung_mit_allen_fuenf_ergebnissen~1->req~MAT-0006~4]
def test_zusammenfassung_mit_allen_fuenf_ergebnissen(tmp_path):
    ausgabe.schreibe_html(mit_stufen(), tmp_path / "m.html")
    text = (tmp_path / "m.html").read_text(encoding="utf-8")
    summe = text[text.index("6 Anforderungen"):text.index("<table>")]
    for teil in ("2 erfüllt", "1 nicht erfüllt", "1 nicht geprüft", "1 begründet nicht umgesetzt", "1 optional"):
        assert teil in summe
    assert "Messung: mp-01.toml vom 2026-03-01 – nicht bestanden" in text


# ---------------------------------------------------------------- Bereich (1.5.0)


def mit_bereich() -> matrix.Matrix:
    m = beispiel()
    m.mit_bereich = True
    m.zeilen = [
        matrix.Zeile("req~SEC-0001", "1", "Anmeldung", ("Test",), (), matrix.NICHT_GEPRUEFT, bereich="Security"),
        matrix.Zeile("req~SAF-0001", "2", "Alarm", ("Test",), (), matrix.NICHT_GEPRUEFT, bereich="Safety"),
    ]
    return m


# [utest~test_bereich_aus_der_legende_in_html_und_csv~1->req~MAT-0006~4]
def test_bereich_aus_der_legende_in_html_und_csv(tmp_path):
    ausgabe.schreibe_html(mit_bereich(), tmp_path / "m.html")
    ausgabe.schreibe_csv(mit_bereich(), tmp_path / "m.csv")
    kopf, *zeilen = lies_csv(tmp_path / "m.csv")
    assert kopf[-1] == "Bereich" and [(z[0], z[-1]) for z in zeilen] == [("req~SEC-0001", "Security"), ("req~SAF-0001", "Safety")]
    text = (tmp_path / "m.html").read_text(encoding="utf-8")
    assert "<th>Bereich</th>" in text and "<td>Security</td>" in text and "<td>Safety</td>" in text


# [utest~test_ohne_legende_keine_spalte_bereich_im_html~1->req~MAT-0006~4]
def test_ohne_legende_keine_spalte_bereich_im_html(tmp_path):
    ausgabe.schreibe_html(beispiel(), tmp_path / "m.html")
    ausgabe.schreibe_csv(beispiel(), tmp_path / "m.csv")
    kopf, *zeilen = lies_csv(tmp_path / "m.csv")
    assert kopf[-1] == "Bereich" and all(z[-1] == "" for z in zeilen)
    text = (tmp_path / "m.html").read_text(encoding="utf-8")
    assert "Bereich" not in text
    zeile = text[text.index("<td class=\"k\">req~alarm"):]
    assert zeile[:zeile.index("</tr>")].count("<td") == len(ausgabe.SPALTEN) - 1
