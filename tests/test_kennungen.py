from pathlib import Path

from nachweis import kennungen

DATEI = Path("openspec/specs/beispiel/spec.md")


def anforderung(titel: str, rumpf: str) -> str:
    return f"### Requirement: {titel}\nDas System SHALL etwas tun.\n\n{rumpf}\n\n#### Scenario: S\n- **WHEN** a\n- **THEN** b\n"


def spezifikation(*bloecke: str) -> str:
    return "# beispiel Specification\n\n## Purpose\nZweck.\n\n## Requirements\n\n" + "\n".join(bloecke)


def befunde(text: str) -> list[str]:
    return [b.text for b in kennungen.pruefe(kennungen.lies_anforderungen(text, DATEI))]


def test_gueltige_anforderung_ohne_befund():
    text = spezifikation(anforderung("A", "`req~a~1`\n\nNeeds: impl, utest"))
    assert befunde(text) == []


# [utest~test_anforderung_ohne_kennung_wird_gemeldet~1->req~kennung-pflicht~1]
def test_anforderung_ohne_kennung_wird_gemeldet():
    text = spezifikation(anforderung("Ohne", "Needs: impl"))
    assert befunde(text) == ["Anforderung „Ohne“ hat keine OpenFastTrace-Kennung"]


# [utest~test_anforderung_mit_zwei_kennungen_wird_gemeldet~1->req~kennung-pflicht~1]
def test_anforderung_mit_zwei_kennungen_wird_gemeldet():
    text = spezifikation(anforderung("Zwei", "`req~a~1` `req~b~1`\n\nNeeds: impl"))
    (befund,) = befunde(text)
    assert "mehrere Kennungen" in befund and "req~a~1" in befund and "req~b~1" in befund


# [utest~test_doppelte_kennung_auch_mit_anderer_revision_wird_gemeldet~1->req~kennung-eindeutig~1]
def test_doppelte_kennung_auch_mit_anderer_revision_wird_gemeldet():
    text = spezifikation(
        anforderung("Erste", "`req~gleich~1`\n\nNeeds: impl"),
        anforderung("Zweite", "`req~gleich~2`\n\nNeeds: impl"),
    )
    (befund,) = befunde(text)
    assert befund.startswith("Kennung req~gleich ist mehrfach vergeben")
    assert befund.count("spec.md:") == 2


# [utest~test_verschiedene_kennungen_sind_kein_befund~1->req~kennung-eindeutig~1]
def test_verschiedene_kennungen_sind_kein_befund():
    text = spezifikation(
        anforderung("Erste", "`req~eins~1`\n\nNeeds: impl"),
        anforderung("Zweite", "`req~zwei~1`\n\nNeeds: impl"),
    )
    assert befunde(text) == []


# [utest~test_anforderung_ohne_needs_wird_gemeldet~1->req~needs-pflicht~1]
def test_anforderung_ohne_needs_wird_gemeldet():
    text = spezifikation(anforderung("Ohne Needs", "`req~a~1`"))
    assert befunde(text) == ["Anforderung „Ohne Needs“ hat keine Needs-Zeile"]


def test_kennung_im_codeblock_zaehlt_nicht():
    text = spezifikation(anforderung("Code", "```\n`req~beispiel~1`\nNeeds: impl\n```"))
    assert set(befunde(text)) == {
        "Anforderung „Code“ hat keine OpenFastTrace-Kennung",
        "Anforderung „Code“ hat keine Needs-Zeile",
    }


def test_block_endet_an_naechster_ueberschrift():
    text = spezifikation(anforderung("A", "`req~a~1`\n\nNeeds: impl")) + "\n## Anhang\n`req~fremd~1`\n"
    (a,) = kennungen.lies_anforderungen(text, DATEI)
    assert a.kennungen == ("req~a~1",)


def test_sammle_liest_alle_spezifikationen(tmp_path):
    for name, kennung in (("eins", "req~eins~1"), ("zwei", "req~zwei~3")):
        ordner = tmp_path / name
        ordner.mkdir()
        (ordner / "spec.md").write_text(spezifikation(anforderung(name, f"`{kennung}`\n\nNeeds: impl")), encoding="utf-8")
    alle = kennungen.sammle(tmp_path)
    assert kennungen.erwartete_kennungen(alle) == {"req~eins~1", "req~zwei~3"}


def test_anforderungstext_ohne_kennungszeile():
    text = spezifikation(anforderung("A", "`req~a~1`\n\nNeeds: impl, utest"))
    (a,) = kennungen.lies_anforderungen(text, DATEI)
    assert a.text.splitlines() == [
        "Das System SHALL etwas tun.",
        "",
        "Needs: impl, utest",
        "",
        "#### Scenario: S",
        "- **WHEN** a",
        "- **THEN** b",
    ]
    assert a.faehigkeit == "beispiel"
