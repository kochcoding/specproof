"""Gestaltung der PDF in ``nachweis.toml``: lesen, prüfen und bei der Abnahme anwenden."""

import re
import tomllib
from pathlib import Path

from PIL import Image
from pypdf import PdfReader

from nachweis import ablauf, gestaltung
from nachweis.__main__ import main
from test_ablauf import CACHE, projekt_ohne_software


def png(datei: Path, farbe: str = "navy", groesse: tuple[int, int] = (120, 40)) -> Path:
    datei.parent.mkdir(parents=True, exist_ok=True)
    Image.new("RGB", groesse, farbe).save(datei, "PNG")
    return datei


def jpg(datei: Path) -> Path:
    datei.parent.mkdir(parents=True, exist_ok=True)
    Image.new("RGB", (80, 30), "darkred").save(datei, "JPEG")
    return datei


def befunde(tmp_path: Path, toml: str) -> list[str]:
    datei = tmp_path / "nachweis.toml"
    datei.write_text(toml, encoding="utf-8")
    e = gestaltung.aus_toml(tomllib.loads(toml))
    return [str(b) for b in gestaltung.pruefe(e, tmp_path, datei)]


def test_vorgaben_ohne_einstellungen(tmp_path):
    e = gestaltung.aus_toml({})
    assert gestaltung.anwenden(e, tmp_path) == (gestaltung.Gestaltung(), [])
    assert gestaltung.pruefe(e, tmp_path, tmp_path / "nachweis.toml") == []


def test_gueltige_einstellungen_ohne_befund(tmp_path):
    png(tmp_path / "logos/ag.png")
    jpg(tmp_path / "logos/an.jpg")
    toml = (
        '[projekt]\nname = "X"\nlogo_auftraggeber = "logos/ag.png"\nlogo_auftragnehmer = "logos/an.jpg"\n'
        'kopfzeile = "Vertraulich"\nfusszeile = "Bestellung 4711"\n\n'
        "[pruefzeugnis]\nnach_bereich = false\neinzelheiten = false\ninterne = false\n"
    )
    assert befunde(tmp_path, toml) == []
    form, gruende = gestaltung.anwenden(gestaltung.aus_toml(tomllib.loads(toml)), tmp_path)
    assert gruende == []
    assert form == gestaltung.Gestaltung(
        tmp_path / "logos/ag.png", tmp_path / "logos/an.jpg", "Vertraulich", "Bestellung 4711", False, False, False
    )


# [utest~test_logo_fehlt~1->req~PRZ-0009~2]
def test_logo_fehlt(tmp_path):
    (befund,) = befunde(tmp_path, '[projekt]\nname = "X"\nlogo_auftraggeber = "logos/fehlt.png"\n')
    assert befund == f"{(tmp_path / 'nachweis.toml').as_posix()}:3: „logo_auftraggeber“: Logo „logos/fehlt.png“ nicht gefunden"


# [utest~test_logo_ist_kein_bild~1->req~PRZ-0009~2]
def test_logo_ist_kein_bild(tmp_path):
    (tmp_path / "logo.png").write_text("kein Bild", encoding="utf-8")
    jpg(tmp_path / "echt.png")  # Gegenprobe: Es zählt der Inhalt, nicht die Endung.
    (befund,) = befunde(tmp_path, '[projekt]\nlogo_auftragnehmer = "logo.png"\nlogo_auftraggeber = "echt.png"\n')
    assert befund.endswith(":2: „logo_auftragnehmer“: Logo „logo.png“ ist kein PNG oder JPG")


# [utest~test_eigene_zeile_hoechstens_100_zeichen_ohne_umbruch~1->req~PRZ-0009~2]
def test_eigene_zeile_hoechstens_100_zeichen_ohne_umbruch(tmp_path):
    (befund,) = befunde(tmp_path, f'[projekt]\nfusszeile = "{"x" * 101}"\n')
    assert befund.endswith(":2: „fusszeile“ hat 101 Zeichen, höchstens 100")
    (befund,) = befunde(tmp_path, '[projekt]\n\nkopfzeile = "Zeile 1\\nZeile 2"\n')
    assert befund.endswith(":3: „kopfzeile“ enthält einen Zeilenumbruch; erlaubt ist eine Zeile")
    (befund,) = befunde(tmp_path, "[projekt]\nkopfzeile = 7\n")
    assert befund.endswith(":2: „kopfzeile“ muss Text sein")
    # Gegenprobe: genau 100 Zeichen ohne Umbruch sind in Ordnung.
    assert befunde(tmp_path, f'[projekt]\nfusszeile = "{"x" * 100}"\n') == []


# [utest~test_schalter_muss_wahrheitswert_sein~1->req~PRZ-0009~2]
def test_schalter_muss_wahrheitswert_sein(tmp_path):
    (befund,) = befunde(tmp_path, '[pruefzeugnis]\neinzelheiten = "nein"\nnach_bereich = true\n')
    assert befund.endswith(":2: „einzelheiten“ muss true oder false sein, ist 'nein'")
    (befund,) = befunde(tmp_path, '[pruefzeugnis]\ninterne = "nein"\n')
    assert befund.endswith(":2: „interne“ muss true oder false sein, ist 'nein'")


def test_abschnitt_keine_tabelle_und_unbekannter_schluessel(tmp_path):
    (befund,) = befunde(tmp_path, 'pruefzeugnis = "ja"\n')
    assert befund.endswith(":1: „pruefzeugnis“ muss ein Abschnitt [pruefzeugnis] sein")
    e = gestaltung.aus_toml(tomllib.loads('[pruefzeugnis]\nkopfzeille = "x"\n'))
    assert gestaltung.hinweise(e) == [
        "Unbekannte Einstellung „kopfzeille“ in [pruefzeugnis]; bekannt sind nach_bereich, einzelheiten, interne"
    ]


def test_anwenden_laesst_fehlerhafte_angaben_weg(tmp_path):
    png(tmp_path / "an.png")
    (tmp_path / "kaputt.png").write_bytes(gestaltung.PNG + b"abgeschnitten")
    toml = (
        '[projekt]\nlogo_auftraggeber = "kaputt.png"\nlogo_auftragnehmer = "an.png"\n'
        f'kopfzeile = "{"k" * 120}"\nfusszeile = "Fuß"\n[pruefzeugnis]\neinzelheiten = 1\n'
    )
    assert len(befunde(tmp_path, toml)) == 2  # kaputtes Bild mit richtiger Kennung erkennt erst ReportLab
    form, gruende = gestaltung.anwenden(gestaltung.aus_toml(tomllib.loads(toml)), tmp_path)
    assert form == gestaltung.Gestaltung(None, tmp_path / "an.png", "", "Fuß", True, True, True)
    assert gruende == [
        "„kopfzeile“ hat 120 Zeichen, höchstens 100 – die Dokumente entstehen ohne diese Angabe",
        "„einzelheiten“ muss true oder false sein, ist 1 – die Dokumente entstehen ohne diese Angabe",
        "„logo_auftraggeber“: Logo „kaputt.png“ lässt sich nicht lesen – die Dokumente entstehen ohne diese Angabe",
    ]


def mit_einstellungen(wurzel: Path, projekt: str = "", pruefzeugnis: str = "") -> None:
    """Setzt Zeilen ``schluessel = wert`` in der nachweis.toml der Grundausstattung, die sie schon nennt."""
    datei = wurzel / "nachweis.toml"
    text = datei.read_text(encoding="utf-8")
    for zeile in (projekt + pruefzeugnis).splitlines():
        schluessel = zeile.split("=")[0].strip()
        alt = re.compile(rf"^{schluessel} = .*$", re.MULTILINE)
        assert len(alt.findall(text)) == 1, schluessel
        text = alt.sub(lambda _: zeile, text)
    datei.write_text(text, encoding="utf-8")


# [utest~test_pruefen_meldet_fehlerhafte_einstellung~1->req~PRZ-0009~2]
def test_pruefen_meldet_fehlerhafte_einstellung(git_repo, monkeypatch, capsys):
    monkeypatch.setenv("NACHWEIS_CACHE", str(CACHE))
    wurzel = projekt_ohne_software(git_repo)
    assert main(["pruefen", "--wurzel", str(wurzel)]) == 0  # Gegenprobe ohne Einstellung
    mit_einstellungen(wurzel, 'logo_auftraggeber = "logos/fehlt.png"\n', 'nach_bereich = "ja"\n')
    capsys.readouterr()
    assert main(["pruefen", "--wurzel", str(wurzel)]) == 1
    ausgabe = capsys.readouterr()
    text = ausgabe.out + ausgabe.err
    assert "nachweis.toml:" in text and "Logo „logos/fehlt.png“ nicht gefunden" in text
    assert "„nach_bereich“ muss true oder false sein" in text


# [utest~test_abnahme_trotz_fehlerhafter_einstellung~1->req~PRZ-0009~2]
def test_abnahme_trotz_fehlerhafter_einstellung(git_repo, monkeypatch, capsys):
    monkeypatch.setenv("NACHWEIS_CACHE", str(CACHE))
    monkeypatch.setattr(ablauf, "validiere_openspec", lambda wurzel: 0)
    wurzel = projekt_ohne_software(git_repo)
    png(wurzel / "logos/an.png")
    mit_einstellungen(wurzel, 'logo_auftraggeber = "logos/fehlt.png"\nlogo_auftragnehmer = "logos/an.png"\n')

    assert main(["abnahme", "--wurzel", str(wurzel)]) == 0
    assert (
        "  Gestaltung der Dokumente: „logo_auftraggeber“: Logo „logos/fehlt.png“ nicht gefunden – die Dokumente entstehen ohne "
        "diese Angabe"
    ) in capsys.readouterr().out
    deckblatt = PdfReader(wurzel / "ausgabe" / "pruefzeugnis.pdf").pages[0]
    assert len(deckblatt.images) == 1  # nur das Logo, das es gibt
