"""Klärungsliste (ab 1.8.0): Tabelle lesen, Einträge, Bezüge, Beteiligte und Fristen prüfen, Übersicht und PDF,
Teile in Freigabedokument und Abnahmeprotokoll."""

from __future__ import annotations

import datetime as dt
from pathlib import Path

import pytest

from hilfen import anforderung_neu, spec_md
from nachweis import klaerungen, pruefung
from test_pruefung import aspec, falsches_oft

KOPF = "| Nr | Art | Punkt | Bezug | Zuständig | Frist | Status | Antwort |\n|---|---|---|---|---|---|---|---|\n"
HEUTE = dt.date(2027, 1, 20)
LISTE = (
    "# Klärungen\n\nOffene Fragen an den Auftraggeber.\n\n" + KOPF
    + "| K-001 | Frage | Ab welcher Temperatur soll der Alarm auslösen? | SAF-0001 | Muster GmbH | baseline/1.0 | offen | |\n"
    + "| K-002 | Annahme | Eine Anzeige genügt. | | Muster GmbH | 2027-03-01 | geklärt | bestätigt per Mail vom 10.01.2027 |\n"
    + "\nText nach der Tabelle.\n"
)


def projekt(tmp_path: Path, liste: str | bytes | None = LISTE, abschnitt: str = 'datei = "docs/klaerungen.md"\n',
            kundendokument: bool = False) -> Path:
    """Projekt mit SAF-0001 und FNC-0001, Abschnitt [klaerungen] und – wenn ``liste`` – der Klärungsliste."""
    (tmp_path / "openspec/specs/logger").mkdir(parents=True, exist_ok=True)
    (tmp_path / "openspec/specs/logger/spec.md").write_text(spec_md(
        anforderung_neu("req~SAF-0001~1", "Alarm bei Übertemperatur", kundenkennung="LH-017" if kundendokument else ()),
        anforderung_neu("req~FNC-0001~1", "Messgenauigkeit"),
        name="logger",
    ), encoding="utf-8")
    toml = '[kuerzel]\nSAF = "Safety"\nFNC = "Funktion"\n'
    if kundendokument:
        toml += '\n[kundendokument]\nname = "Lastenheft"\nliste = "kunde/lastenheft.csv"\n'
        (tmp_path / "kunde").mkdir(exist_ok=True)
        (tmp_path / "kunde/lastenheft.csv").write_text("Kennung;Titel;Entfällt\nLH-017;Alarm;\n", encoding="utf-8")
    if abschnitt is not None:
        toml += "\n[klaerungen]\n" + abschnitt
    (tmp_path / "nachweis.toml").write_text(toml, encoding="utf-8")
    if liste is not None:
        (tmp_path / "docs").mkdir(exist_ok=True)
        roh = liste if isinstance(liste, bytes) else liste.encode("utf-8")
        (tmp_path / "docs/klaerungen.md").write_bytes(roh)
    return tmp_path


def pruefe(wurzel: Path, heute: dt.date = HEUTE) -> pruefung.Ergebnis:
    oft = falsches_oft(aspec(("SAF-0001", "1"), ("FNC-0001", "1")), "ok - 2 total", 0)
    return pruefung.pruefe_projekt(wurzel, oft, heute=heute)


def zur_liste(ergebnis: pruefung.Ergebnis) -> list[str]:
    return [b for b in ergebnis.befunde if "klaerungen" in b]


def mit_zeilen(*zeilen: str) -> str:
    return KOPF + "".join(z + "\n" for z in zeilen)


def lies(text: str) -> klaerungen.Liste:
    liste, befunde = klaerungen.lies_text(text, Path("docs/klaerungen.md"))
    assert befunde == []
    return liste


# ---------------------------------------------------------------- KLA-0001: Tabelle lesen


# [utest~test_klaerungsliste_lesen~1->req~KLA-0001~1]
def test_klaerungsliste_lesen(tmp_path):
    wurzel = projekt(tmp_path)
    konfig = pruefung.lies_konfiguration(wurzel)
    liste, befunde = klaerungen.lies(konfig.klaerungen, wurzel, wurzel / "nachweis.toml")
    assert befunde == []
    k1, k2 = liste.punkte
    assert (k1.nr, k1.art, k1.bezug, k1.zustaendig, k1.frist.baseline, k1.status, k1.zeile) == (
        "K-001", "Frage", ("SAF-0001",), "Muster GmbH", "baseline/1.0", "offen", 7,
    )
    assert k1.punkt == "Ab welcher Temperatur soll der Alarm auslösen?"
    assert (k2.nr, k2.status, k2.frist.datum, k2.antwort) == (
        "K-002", "geklärt", dt.date(2027, 3, 1), "bestätigt per Mail vom 10.01.2027",
    )


# [utest~test_andere_reihenfolge_und_weitere_spalten~1->req~KLA-0001~1]
def test_andere_reihenfolge_und_weitere_spalten():
    liste = lies(
        "| Status | Quelle | Zuständig | Punkt | Art | Nr |\n|:---|---|---:|---|---|---|\n"
        "| offen | Lastenheft S. 4 | Muster GmbH | Zeichnung liefern | Zulieferung | K-003 |\n"
    )
    (p,) = liste.punkte
    assert (p.nr, p.art, p.punkt, p.zustaendig, p.status, p.bezug, p.antwort) == (
        "K-003", "Zulieferung", "Zeichnung liefern", "Muster GmbH", "offen", (), "",
    )


# [utest~test_senkrechter_strich_im_text~1->req~KLA-0001~1]
def test_senkrechter_strich_im_text():
    (p,) = lies(mit_zeilen(r"| K-001 | Frage | Spannung 12 V \| 24 V | | Muster GmbH | | offen | |")).punkte
    assert p.punkt == "Spannung 12 V | 24 V"


# [utest~test_ohne_abschnitt_keine_klaerungsliste~1->req~KLA-0001~1]
def test_ohne_abschnitt_keine_klaerungsliste(tmp_path):
    wurzel = projekt(tmp_path, liste="kaputt", abschnitt=None)
    assert pruefung.lies_konfiguration(wurzel).klaerungen is None
    ergebnis = pruefe(wurzel)
    assert ergebnis.ok and not any("Klärung" in h for h in ergebnis.hinweise)


def test_erste_tabelle_mit_allen_pflichtspalten_zaehlt():
    text = "| Begriff | Bedeutung |\n|---|---|\n| K | Klärung |\n\n" + mit_zeilen("| K-001 | Frage | Wer nimmt ab? | | Muster GmbH | | offen | |")
    assert [p.nr for p in lies(text).punkte] == ["K-001"]


# ---------------------------------------------------------------- KLA-0002: Prüfung der Einträge


# [utest~test_doppelte_nummer~1->req~KLA-0002~1]
def test_doppelte_nummer(tmp_path):
    ergebnis = pruefe(projekt(tmp_path, mit_zeilen(
        "| K-004 | Frage | Erste | | Muster GmbH | | offen | |",
        "| K-004 | Frage | Zweite | | Muster GmbH | | offen | |",
    )))
    (befund,) = zur_liste(ergebnis)
    assert "docs/klaerungen.md:4:" in befund and "K-004" in befund and "zuerst in Zeile 3" in befund
    assert not ergebnis.ok


# [utest~test_unbekannter_status~1->req~KLA-0002~1]
def test_unbekannter_status(tmp_path):
    ergebnis = pruefe(projekt(tmp_path, mit_zeilen("| K-001 | Frage | Wer nimmt ab? | | Muster GmbH | | erledigt | x |")))
    (befund,) = zur_liste(ergebnis)
    assert "„erledigt“" in befund and "offen, geklärt, entfällt" in befund and not ergebnis.ok


# [utest~test_geklaert_ohne_antwort~1->req~KLA-0002~1]
def test_geklaert_ohne_antwort(tmp_path):
    ergebnis = pruefe(projekt(tmp_path, mit_zeilen(
        "| K-001 | Frage | Wer nimmt ab? | | Muster GmbH | | geklärt | |",
        "| K-002 | Frage | Wann? | | Muster GmbH | | entfällt | |",
    )))
    gemeldet = zur_liste(ergebnis)
    assert len(gemeldet) == 2 and "docs/klaerungen.md:3:" in gemeldet[0] and "ohne Antwort" in gemeldet[0]
    assert "docs/klaerungen.md:4:" in gemeldet[1] and not ergebnis.ok


# [utest~test_fehlende_pflichtspalte~1->req~KLA-0002~1]
def test_fehlende_pflichtspalte(tmp_path):
    text = "| Nr | Art | Punkt | Status |\n|---|---|---|---|\n| K-001 | Frage | Wer? | offen |\n"
    ergebnis = pruefe(projekt(tmp_path, text))
    (befund,) = zur_liste(ergebnis)
    assert "Spalte „Zuständig“" in befund and not ergebnis.ok


# [utest~test_fehlerhafte_eintraege~1->req~KLA-0002~1]
@pytest.mark.parametrize("zeile, teil", [
    ("| | Frage | Wer? | | Muster GmbH | | offen | |", "leere Nummer"),
    ("| K-001 | Bitte | Wer? | | Muster GmbH | | offen | |", "Art „Bitte“ unbekannt – erlaubt sind Frage, Annahme, Widerspruch, Zulieferung"),
    ("| K-001 | | Wer? | | Muster GmbH | | offen | |", "leere Art"),
    ("| K-001 | Frage | | | Muster GmbH | | offen | |", "leerer Punkt"),
    ("| K-001 | Frage | Wer? | | | | offen | |", "kein Zuständiger"),
    ("| K-001 | Frage | Wer? | | Muster GmbH | | | |", "leerer Status"),
])
def test_fehlerhafte_eintraege(tmp_path, zeile, teil):
    ergebnis = pruefe(projekt(tmp_path, mit_zeilen(zeile)))
    (befund,) = zur_liste(ergebnis)
    assert teil in befund and "docs/klaerungen.md:3:" in befund and not ergebnis.ok


# [utest~test_fehlerhafte_datei~1->req~KLA-0002~1]
@pytest.mark.parametrize("liste, abschnitt, teil", [
    (None, 'datei = "docs/klaerungen.md"\n', "Klärungsliste nicht gefunden"),
    ("Nur Text, keine Tabelle.\n", 'datei = "docs/klaerungen.md"\n', "keine Tabelle gefunden"),
    ("| Nr | Art |\n|---|---|\n| Ü | ä |\n".encode("cp1252"), 'datei = "docs/klaerungen.md"\n', "nicht in UTF-8"),
    (LISTE, 'beteiligte = ["Muster GmbH"]\n', "nennt keine Datei"),
    (LISTE, 'datei = "docs/klaerungen.md"\nbeteiligte = "Muster GmbH"\n', "beteiligte ist keine Liste"),
])
def test_fehlerhafte_datei(tmp_path, liste, abschnitt, teil):
    ergebnis = pruefe(projekt(tmp_path, liste, abschnitt))
    assert any(teil in b for b in ergebnis.befunde) and not ergebnis.ok


def test_gross_und_kleinschreibung_von_art_und_status():
    (p,) = lies(mit_zeilen("| K-001 | frage | Wer? | | Muster GmbH | | Geklärt | ja |")).punkte
    assert (p.art, p.status) == ("Frage", "geklärt")


# [utest~test_fehlerfreie_liste~1->req~KLA-0002~1]
def test_fehlerfreie_liste(tmp_path):
    ergebnis = pruefe(projekt(tmp_path))
    assert zur_liste(ergebnis) == [] and ergebnis.ok


# ---------------------------------------------------------------- KLA-0003: Bezug


# [utest~test_bezug_auf_anforderung_und_kundenkennung~1->req~KLA-0003~1]
def test_bezug_auf_anforderung_und_kundenkennung(tmp_path):
    wurzel = projekt(tmp_path, mit_zeilen("| K-001 | Frage | Wer? | SAF-0001, LH-017 | Muster GmbH | | offen | |"), kundendokument=True)
    ergebnis = pruefe(wurzel)
    assert zur_liste(ergebnis) == [] and ergebnis.ok


# [utest~test_bezug_mit_tippfehler~1->req~KLA-0003~1]
def test_bezug_mit_tippfehler(tmp_path):
    ergebnis = pruefe(projekt(tmp_path, mit_zeilen("| K-001 | Frage | Wer? | SAF-001 | Muster GmbH | | offen | |"), kundendokument=True))
    (befund,) = zur_liste(ergebnis)
    assert "docs/klaerungen.md:3:" in befund and "SAF-001 " in befund and not ergebnis.ok


# [utest~test_bezug_ohne_kundendokument~1->req~KLA-0003~1]
def test_bezug_ohne_kundendokument(tmp_path):
    ergebnis = pruefe(projekt(tmp_path, mit_zeilen("| K-001 | Frage | Wer? | LH-017 | Muster GmbH | | offen | |")))
    (befund,) = zur_liste(ergebnis)
    assert "LH-017" in befund and not ergebnis.ok


# [utest~test_allgemeiner_punkt_ohne_bezug~1->req~KLA-0003~1]
def test_allgemeiner_punkt_ohne_bezug(tmp_path):
    ergebnis = pruefe(projekt(tmp_path, mit_zeilen("| K-001 | Frage | Wer nimmt ab? | | Muster GmbH | | offen | |")))
    assert zur_liste(ergebnis) == []


def test_bezug_als_volle_kennung_nennt_den_kurznamen(tmp_path):
    ergebnis = pruefe(projekt(tmp_path, mit_zeilen("| K-001 | Frage | Wer? | req~SAF-0001~1 | Muster GmbH | | offen | |")))
    (befund,) = zur_liste(ergebnis)
    assert "ohne req~ und Revision schreiben: SAF-0001" in befund


def test_fehlerhaftes_kundendokument_laesst_seine_kennungen_ungeprueft(tmp_path):
    wurzel = projekt(tmp_path, mit_zeilen("| K-001 | Frage | Wer? | LH-099 | Muster GmbH | | offen | |"), kundendokument=True)
    (wurzel / "kunde/lastenheft.csv").write_text("Nummer\nLH-017\n", encoding="utf-8")
    assert zur_liste(pruefe(wurzel)) == []  # der Befund zur Liste des Kundendokuments genügt


# ---------------------------------------------------------------- KLA-0004: Beteiligte

BETEILIGTE = 'datei = "docs/klaerungen.md"\nbeteiligte = ["Muster GmbH", "Auftragnehmer"]\n'


# [utest~test_unbekannter_zustaendiger~1->req~KLA-0004~1]
def test_unbekannter_zustaendiger(tmp_path):
    ergebnis = pruefe(projekt(tmp_path, mit_zeilen("| K-001 | Frage | Wer? | | Muster Gmbh | | offen | |"), BETEILIGTE))
    (befund,) = zur_liste(ergebnis)
    assert "„Muster Gmbh“" in befund and "„Muster GmbH“, „Auftragnehmer“" in befund and not ergebnis.ok


# [utest~test_beteiligte_mit_liste_ohne_befund~1->req~KLA-0004~1]
def test_beteiligte_mit_liste_ohne_befund(tmp_path):
    ergebnis = pruefe(projekt(tmp_path, mit_zeilen("| K-001 | Frage | Wer? | | Muster  GmbH | | offen | |"), BETEILIGTE))
    assert zur_liste(ergebnis) == []


# [utest~test_ohne_liste_der_beteiligten~1->req~KLA-0004~1]
def test_ohne_liste_der_beteiligten(tmp_path):
    ergebnis = pruefe(projekt(tmp_path, mit_zeilen("| K-001 | Frage | Wer? | | irgendwer | | offen | |")))
    assert zur_liste(ergebnis) == []


# ---------------------------------------------------------------- KLA-0005: Fristen


def hinweise(ergebnis: pruefung.Ergebnis) -> list[str]:
    return [h for h in ergebnis.hinweise if h.startswith("Klärungsliste")]


# [utest~test_ueberfaellig~1->req~KLA-0005~1]
def test_ueberfaellig(tmp_path):
    ergebnis = pruefe(projekt(tmp_path, mit_zeilen("| K-009 | Frage | Wer? | | Muster GmbH | 2027-01-15 | offen | |")))
    (hinweis,) = hinweise(ergebnis)
    assert "K-009 überfällig seit 15.01.2027 (Muster GmbH)" in hinweis and ergebnis.ok


# [utest~test_baseline_schon_freigegeben~1->req~KLA-0005~1]
def test_baseline_schon_freigegeben(tmp_path):
    wurzel = projekt(tmp_path, mit_zeilen("| K-001 | Frage | Wer? | | Muster GmbH | baseline/1.0 | offen | |"))
    (wurzel / "freigaben").mkdir()
    (wurzel / "freigaben/baseline-1.0.toml").write_text(
        'baseline = "baseline/1.0"\ncommit = "abc1234"\ndatum = 2027-01-10\nfreigegeben_von = "M. Muster"\n'
        'dokument = "baseline-1.0.pdf"\n', encoding="utf-8",
    )
    ergebnis = pruefe(wurzel)
    (hinweis,) = hinweise(ergebnis)
    assert "K-001 verstrichen: baseline/1.0 ist schon freigegeben" in hinweis and zur_liste(ergebnis) == []


# [utest~test_ungueltiges_datum~1->req~KLA-0005~1]
@pytest.mark.parametrize("frist", ["2027-02-30", "31.04.2027"])
def test_ungueltiges_datum(tmp_path, frist):
    ergebnis = pruefe(projekt(tmp_path, mit_zeilen(f"| K-001 | Frage | Wer? | | Muster GmbH | {frist} | offen | |")))
    (befund,) = zur_liste(ergebnis)
    assert "docs/klaerungen.md:3:" in befund and f"Frist {frist} ist kein gültiges Datum" in befund and not ergebnis.ok


# [utest~test_freie_frist_wird_nicht_ausgewertet~1->req~KLA-0005~1]
def test_freie_frist_wird_nicht_ausgewertet(tmp_path):
    ergebnis = pruefe(projekt(tmp_path, mit_zeilen("| K-001 | Frage | Wer? | | Muster GmbH | vor Projektstart | offen | |")))
    assert hinweise(ergebnis) == [] and zur_liste(ergebnis) == []


# [utest~test_geklaerter_punkt_mit_verstrichener_frist~1->req~KLA-0005~1]
def test_geklaerter_punkt_mit_verstrichener_frist(tmp_path):
    ergebnis = pruefe(projekt(tmp_path, mit_zeilen("| K-001 | Frage | Wer? | | Muster GmbH | 01.01.2027 | geklärt | ja |")))
    assert hinweise(ergebnis) == []


def test_beide_schreibweisen_des_datums():
    assert klaerungen.lies_frist("2027-01-15").datum == klaerungen.lies_frist("15.01.2027").datum == dt.date(2027, 1, 15)
    assert klaerungen.lies_frist("15.01.2027").anzeige == "15.01.2027"
    assert klaerungen.lies_frist("baseline/1.1").baseline == "baseline/1.1"
    assert klaerungen.lies_frist("Ende Q1").text == "Ende Q1" and klaerungen.lies_frist("Ende Q1").datum is None


# ---------------------------------------------------------------- KLA-0006, KLA-0007: Übersicht und PDF

from hilfen import pdf_seiten, pdf_text  # noqa: E402
from nachweis import __main__, dokumente  # noqa: E402
from nachweis.stand import Stand  # noqa: E402

PROJEKT = '[projekt]\nname = "Temperaturlogger"\nauftraggeber = "Muster GmbH"\nauftragnehmer = "Beispiel Entwicklung"\n\n'
DREI = mit_zeilen(
    "| K-002 | Frage | Welche Spannung? | SAF-0001 | Muster GmbH | 2099-01-01 | offen | |",
    "| K-009 | Annahme | Eine Anzeige genügt. | | Muster GmbH | 2020-01-15 | offen | |",
    "| K-003 | Zulieferung | Prüfaufbau beschreiben | FNC-0001 | Auftragnehmer | | offen | |",
    "| K-004 | Frage | Erledigt | | Muster GmbH | | geklärt | ja, laut Mail |",
)


def im_repo(git_repo, liste: str | None = DREI, abschnitt: str | None = 'datei = "docs/klaerungen.md"\n') -> Path:
    wurzel = projekt(git_repo.wurzel, liste, abschnitt)
    toml = (wurzel / "nachweis.toml").read_text(encoding="utf-8")
    (wurzel / "nachweis.toml").write_text(PROJEKT + toml, encoding="utf-8")
    git_repo.commit()
    return wurzel


def befehl(wurzel: Path, ausgabe: Path, *weiteres: str) -> int:
    return __main__.main(["klaerungen", "--wurzel", str(wurzel), "--ausgabe", str(ausgabe), *weiteres])


# [utest~test_uebersicht_in_gruppen~1->req~KLA-0006~1]
def test_uebersicht_in_gruppen(git_repo, tmp_path, capsys):
    assert befehl(im_repo(git_repo), tmp_path / "aus") == 0
    aus = capsys.readouterr().out
    assert "3 offen" in aus and "\nMuster GmbH (2)\n" in aus and "\nAuftragnehmer (1)\n" in aus and "K-004" not in aus
    text = pdf_text(tmp_path / "aus/klaerungen.pdf")
    assert all(nr in text for nr in ("K-002", "K-009", "K-003")) and "K-004" not in text


# [utest~test_ueberfaellig_zuerst~1->req~KLA-0006~1]
def test_ueberfaellig_zuerst(git_repo, tmp_path, capsys):
    befehl(im_repo(git_repo), tmp_path / "aus")
    aus = capsys.readouterr().out
    assert aus.index("K-009") < aus.index("K-002")
    assert "Frist 15.01.2020 überfällig" in aus


def test_reihenfolge_nach_frist_und_nummer():
    liste = lies(mit_zeilen(
        "| K-010 | Frage | a | | X | | offen | |",
        "| K-002 | Frage | b | | X | vor Projektstart | offen | |",
        "| K-001 | Frage | c | | X | baseline/1.0 | offen | |",
        "| K-005 | Frage | d | | X | 2027-02-01 | offen | |",
        "| K-004 | Frage | e | | X | 2027-03-01 | offen | |",
        "| K-003 | Frage | f | | X | 2027-03-01 | offen | |",
        "| K-011 | Frage | g | | X | baseline/0.9 | offen | |",
    ))
    ((_, punkte),) = klaerungen.gruppen(liste, HEUTE, {"baseline/0.9"})
    assert [x.nr for x in punkte] == ["K-011", "K-005", "K-003", "K-004", "K-001", "K-002", "K-010"]


def test_gruppen_in_der_reihenfolge_der_beteiligten():
    liste = lies(mit_zeilen("| K-1 | Frage | a | | Zeta | | offen | |", "| K-2 | Frage | b | | Alpha | | offen | |",
                            "| K-3 | Frage | c | | Muster GmbH | | offen | |"))
    assert [n for n, _ in klaerungen.gruppen(liste, HEUTE, set(), ("Muster GmbH",))] == ["Muster GmbH", "Alpha", "Zeta"]


# [utest~test_uebersicht_fuer_einen_zustaendigen~1->req~KLA-0006~1]
def test_uebersicht_fuer_einen_zustaendigen(git_repo, tmp_path, capsys):
    assert befehl(im_repo(git_repo), tmp_path / "aus", "--zustaendig", "muster  gmbh") == 0
    assert not (tmp_path / "aus/klaerungen.pdf").exists()
    text = pdf_text(tmp_path / "aus/klaerungen-muster-gmbh.pdf")
    assert "K-002" in text and "K-009" in text and "K-003" not in text and "Für Muster GmbH" in text
    assert "Auftragnehmer (1)" not in capsys.readouterr().out


def test_unbekannter_zustaendiger_auf_der_kommandozeile(git_repo, tmp_path, capsys):
    assert befehl(im_repo(git_repo), tmp_path / "aus", "--zustaendig", "Niemand") == 2
    assert "„Niemand“ ist für keinen Punkt" in capsys.readouterr().err


def test_dateiname_ohne_umlaute():
    assert klaerungen.dateiname("Müller & Söhne GmbH") == "klaerungen-mueller-soehne-gmbh.pdf"


# [utest~test_uebersicht_mit_befunden_ohne_pdf~1->req~KLA-0006~1]
def test_uebersicht_mit_befunden_ohne_pdf(git_repo, tmp_path, capsys):
    wurzel = im_repo(git_repo, mit_zeilen("| K-001 | Frage | Wer? | | Muster GmbH | | erledigt | |"))
    assert befehl(wurzel, tmp_path / "aus") == 1
    assert "„erledigt“" in capsys.readouterr().out and not (tmp_path / "aus").exists()


# [utest~test_uebersicht_nicht_eingerichtet~1->req~KLA-0006~1]
def test_uebersicht_nicht_eingerichtet(git_repo, tmp_path, capsys):
    assert befehl(im_repo(git_repo, None, None), tmp_path / "aus") == 2
    assert "[klaerungen]" in capsys.readouterr().err


# [utest~test_uebersicht_ohne_offene_punkte~1->req~KLA-0006~1]
def test_uebersicht_ohne_offene_punkte(git_repo, tmp_path, capsys):
    wurzel = im_repo(git_repo, mit_zeilen("| K-001 | Frage | Wer? | | Muster GmbH | | geklärt | ja |"))
    assert befehl(wurzel, tmp_path / "aus") == 0
    assert "Keine offenen Punkte." in capsys.readouterr().out
    assert "Keine offenen Punkte." in pdf_text(tmp_path / "aus/klaerungen.pdf")


SAUBER = Stand("baseline/1.0", "abc123def456", "2027-01-20T10:00:00+01:00", False)
PROJEKT_ = dokumente.Projekt("Temperaturlogger", "Muster GmbH", "Beispiel Entwicklung")


def pdf_der_uebersicht(tmp_path: Path, s: Stand = SAUBER, zustaende: dict | None = None) -> Path:
    liste = lies(DREI)
    gruppen = klaerungen.gruppen(liste, HEUTE, set())
    titel = {"SAF-0001": "Alarm bei Übertemperatur", "FNC-0001": "Messgenauigkeit"}
    return dokumente.schreibe_klaerungen(gruppen, zustaende or {"K-009": klaerungen.UEBERFAELLIG}, titel, s, PROJEKT_, tmp_path / "k.pdf")


# [utest~test_pdf_erste_seite~1->req~KLA-0007~1]
def test_pdf_erste_seite(tmp_path):
    erste = pdf_seiten(pdf_der_uebersicht(tmp_path))[0]
    for teil in ("OFFENE KLÄRUNGEN", "Temperaturlogger", "Auftraggeber Muster GmbH", "Auftragnehmer Beispiel Entwicklung",
                 "Commit abc123def456", "20.01.2027"):
        assert teil in erste, teil


# [utest~test_pdf_was_zu_tun_ist~1->req~KLA-0007~1]
def test_pdf_was_zu_tun_ist(tmp_path):
    text = pdf_text(pdf_der_uebersicht(tmp_path))
    muster = text[text.index("Muster GmbH 2 offene Punkte"):]
    assert muster.index("Fragen – bitte beantworten") < muster.index("K-002")
    assert muster.index("Annahmen – bitte bestätigen oder berichtigen") < muster.index("K-009")
    assert "Zulieferungen – bitte liefern" in text and "Widersprüche" not in text


# [utest~test_pdf_bezug_mit_titel~1->req~KLA-0007~1]
def test_pdf_bezug_mit_titel(tmp_path):
    assert "SAF-0001 Alarm bei Übertemperatur" in pdf_text(pdf_der_uebersicht(tmp_path))


# [utest~test_pdf_ueberfaellig_mit_wort_und_symbol~1->req~KLA-0007~1]
def test_pdf_ueberfaellig_mit_wort_und_symbol(tmp_path):
    assert "15.01.2020 überfällig" in pdf_text(pdf_der_uebersicht(tmp_path))
    (x,) = [p for p in lies(DREI).punkte if p.nr == "K-009"]
    zelle = dokumente._frist(x, klaerungen.UEBERFAELLIG)
    symbol = zelle._cellvalues[0][0]
    assert symbol.form == "kreuz"  # dasselbe Symbol wie „nicht erfüllt“


# [utest~test_pdf_entwurf_auf_jeder_seite~1->req~KLA-0007~1]
def test_pdf_entwurf_auf_jeder_seite(tmp_path):
    entwurf = Stand("baseline/1.0", "abc123def456", "2027-01-20T10:00:00+01:00", True, ("docs/klaerungen.md",))
    seiten = pdf_seiten(pdf_der_uebersicht(tmp_path, entwurf))
    assert seiten and all("ENTWURF" in s for s in seiten)
    assert not any("ENTWURF" in s for s in pdf_seiten(pdf_der_uebersicht(tmp_path / "sauber")))
