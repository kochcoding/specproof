"""Das Prüfzeugnis als PDF: Aufbau, Entwurfsvermerk, Prüfsumme und deutsche Zeichen, gelesen mit pypdf."""

import json
from pathlib import Path

from pypdf import PdfReader

from nachweis import __version__, freigaben, generator, matrix, pdf, pruefzeugnis
from nachweis.stand import Stand
from test_pruefzeugnis import PROJEKT, SAUBER, abnahme_im_projekt, beispiel_matrix

WURZEL = Path(__file__).resolve().parents[1]


def seiten(datei: Path) -> list[str]:
    return [seite.extract_text() for seite in PdfReader(str(datei)).pages]


def viele_anforderungen(s: Stand, anzahl: int = 40) -> matrix.Matrix:
    """Genug Anforderungen für mehrere Seiten; keine trägt das Wort „Entwurf“."""
    test = matrix.Beleg("utest", "test_x", matrix.B_BESTANDEN, s.commit, "2026-12-14")
    zeilen = [
        matrix.Zeile(f"req~a{i:02}", "1", f"Anforderung Nummer {i}", ("Test",), (test,), matrix.ERFUELLT)
        for i in range(anzahl)
    ]
    return matrix.Matrix(s, zeilen)


def pdf_aus(m: matrix.Matrix, vorbehalte: list[str], datei: Path) -> tuple[dict, list[str]]:
    daten = pruefzeugnis.bericht(m, PROJEKT, vorbehalte, __version__)
    return daten, seiten(pdf.schreibe(daten, datei))


# [utest~test_pdf_im_selben_lauf_mit_deckblatt~1->req~pruefzeugnis-pdf~2]
def test_pdf_im_selben_lauf_mit_deckblatt(tmp_path):
    m, _, dateien = abnahme_im_projekt(tmp_path, {"describe": "baseline/1.0\n"})
    namen = [d.name for d in dateien]
    assert namen[-2:] == ["pruefzeugnis.pdf", "pruefzeugnis.json"] and all(d.is_file() for d in dateien)
    deckblatt = seiten(dateien[-2])[0]
    for angabe in ("Prüfzeugnis", "Baseline", "baseline/1.0", "Commit", m.stand.commit, m.stand.zeitpunkt,
                   f"nachweis {__version__}", "Auftraggeber", "Auftragnehmer"):
        assert angabe in deckblatt, angabe
    # Baseline und Commit erklären sich selbst: Soll und Ist.
    for erklaerung in (pdf.ERKLAERUNG_BASELINE, pdf.ERKLAERUNG_COMMIT):
        assert erklaerung in " ".join(deckblatt.split()), erklaerung


# [utest~test_pruefsumme_des_berichts_auf_dem_deckblatt~1->req~pruefzeugnis-pdf~2]
def test_pruefsumme_des_berichts_auf_dem_deckblatt(tmp_path):
    abnahme_im_projekt(tmp_path, {})
    daten = json.loads((tmp_path / "aus" / "pruefzeugnis.json").read_text(encoding="utf-8"))
    deckblatt = seiten(tmp_path / "aus" / "pruefzeugnis.pdf")[0]
    assert daten["pruefsumme"] in deckblatt.replace("\n", "")
    assert daten["pruefsumme"] in deckblatt  # in einer Zeile, nicht umbrochen


# [utest~test_entwurfsvermerk_auf_jeder_seite_mit_gegenprobe~1->req~pruefzeugnis-pdf~2]
def test_entwurfsvermerk_auf_jeder_seite_mit_gegenprobe(tmp_path):
    gueltig = [freigaben.Baseline("baseline/1.0", "abc123def456")]
    entwurf = Stand("baseline/1.0", "abc123def456", "2026-12-14T10:00:00+01:00", True, ("nachweise/neu.toml",))
    gruende = generator.vorbehalte(entwurf, gueltig)
    assert len(gruende) == 1 and "nachweise/neu.toml" in gruende[0]

    _, mit = pdf_aus(viele_anforderungen(entwurf), gruende, tmp_path / "entwurf.pdf")
    assert len(mit) >= 3
    assert "Entwurf – nicht abnahmefähig" in mit[0] and "nachweise/neu.toml" in mit[0]
    for nummer, text in enumerate(mit, 1):
        assert "Entwurf" in text.splitlines()[-1], f"Seite {nummer} ohne Vermerk in der Fußzeile"

    # Gegenprobe: sauberer, freigegebener Stand – kein Vermerk, auf keiner Seite.
    assert generator.vorbehalte(SAUBER, gueltig) == []
    _, ohne = pdf_aus(viele_anforderungen(SAUBER), [], tmp_path / "sauber.pdf")
    assert len(ohne) == len(mit)
    assert not any("Entwurf" in text for text in ohne)
    assert "Abnahmefähig ja" in ohne[0]


# [utest~test_offene_punkte_vor_den_einzelnen_anforderungen~1->req~pruefzeugnis-pdf~2]
def test_offene_punkte_vor_den_einzelnen_anforderungen(tmp_path):
    _, texte = pdf_aus(beispiel_matrix(), [], tmp_path / "p.pdf")
    text = "\n".join(texte)
    offen = text[text.index("Offene Punkte"):text.index("Begründete Abweichungen")]
    assert "req~messung 2 Messgenauigkeit nicht erfüllt" in offen
    assert "req~hilfe 1 Interne Prüfhilfe nicht geprüft" in offen and "req~alarm" not in offen
    assert text.index("Offene Punkte") < text.index("Anforderungen im Einzelnen")
    for teil in ("Zusammenfassung", "Begründete Abweichungen", "Hinweise"):
        assert teil in text, teil
    abweichung = text[text.index("Begründete Abweichungen"):text.index("Anforderungen im Einzelnen")]
    assert "req~knopfzelle~1 Reicht nur sieben Monate Analyse M. Muster 2026-12-04" in abweichung
    assert "1 optionale Anforderung nicht umgesetzt." in abweichung
    einzeln = text[text.index("Anforderungen im Einzelnen"):]
    assert "req~hilfe~1 – Interne Prüfhilfe" in einzeln and "intern" in einzeln
    assert "Test test_alarm bestanden abc123def456 2026-12-14" in einzeln


def test_ohne_offene_punkte_und_abweichungen_steht_keine(tmp_path):
    m = matrix.Matrix(SAUBER, [matrix.Zeile("req~a", "1", "A", ("Test",), (), matrix.ERFUELLT)])
    _, texte = pdf_aus(m, [], tmp_path / "p.pdf")
    text = "\n".join(texte)
    assert "Keine – jede Anforderung ist erfüllt" in text and "Keine." in text and "Keine Belege." in text
    assert "Hinweise" not in text and "optionale" not in text


# [utest~test_deutsche_zeichen_in_der_pdf~1->req~pruefzeugnis-pdf~2]
def test_deutsche_zeichen_in_der_pdf(tmp_path):
    titel = "Größe „Messwert“ – Übertemperatur ±0,5 K bei 28 °C → Alarm"
    m = matrix.Matrix(SAUBER, [matrix.Zeile("req~gross", "1", titel, ("Test",), (), matrix.NICHT_GEPRUEFT)])
    _, texte = pdf_aus(m, [], tmp_path / "p.pdf")
    text = "\n".join(texte)
    assert "Größe „Messwert“ – Übertemperatur ±0,5 K bei 28 °C -> Alarm" in text
    assert "→" not in text


# [utest~test_jedes_zeichen_der_spezifikationen_ist_darstellbar~1->req~pruefzeugnis-pdf~2]
def test_jedes_zeichen_der_spezifikationen_ist_darstellbar():
    dateien = [
        *WURZEL.glob("openspec/specs/*/spec.md"),
        *WURZEL.glob("beispiel/openspec/specs/*/spec.md"),
        *WURZEL.glob("nachweise/*.toml"),
        *WURZEL.glob("beispiel/nachweise/*.toml"),
    ]
    assert len(dateien) >= 8
    for datei in dateien:
        assert pdf.nicht_darstellbar(datei.read_text(encoding="utf-8")) == set(), datei
    # Gegenprobe: Ein Zeichen ohne Glyphe und ohne Ersatz fällt auf; → hat einen Ersatz.
    assert pdf.nicht_darstellbar("ok ✓ → ä") == {"✓"}


def test_fusszeile_nennt_projekt_commit_und_seite(tmp_path):
    _, texte = pdf_aus(viele_anforderungen(SAUBER), [], tmp_path / "p.pdf")
    for nummer, text in enumerate(texte, 1):
        assert f"Temperaturlogger · Commit abc123def456 Seite {nummer} von {len(texte)}" in text


# [utest~test_bereich_je_anforderung_in_der_pdf~1->req~pruefzeugnis-pdf~2]
def test_bereich_je_anforderung_in_der_pdf(tmp_path):
    m = matrix.Matrix(
        SAUBER,
        [
            matrix.Zeile("req~SEC-0001", "1", "Anmeldung", ("Test",), (), matrix.NICHT_GEPRUEFT, bereich="Security"),
            matrix.Zeile("req~alarm", "1", "Alarm", ("Test",), (), matrix.NICHT_GEPRUEFT),
        ],
    )
    _, text = pdf_aus(m, [], tmp_path / "p.pdf")
    einzeln = " ".join(text)
    einzeln = einzeln[einzeln.index("Anforderungen im Einzelnen"):]
    anmeldung = einzeln[einzeln.index("Anmeldung"):einzeln.index("Alarm")]
    alarm = einzeln[einzeln.index("Alarm"):]
    assert "Bereich: Security" in anmeldung
    assert "Bereich" not in alarm


def test_pdf_aus_bericht_der_formatversion_1(tmp_path):
    """Die Beispiel-PDF wird aus ihrem Bericht der Formatversion 1 neu gesetzt; ohne Feld kein Bereich."""
    daten = json.loads((WURZEL / "beispiel/nachweise/in-02-sensormodul-pruefzeugnis.json").read_text(encoding="utf-8"))
    text = " ".join(seiten(pdf.schreibe(daten, tmp_path / "alt.pdf")))
    assert daten["format"] == 1 and "Bereich:" not in text
