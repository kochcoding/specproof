import tomllib
from pathlib import Path

from hilfen import echtes_oft, messprotokoll
from nachweis import __version__, generator, grundausstattung, kennungen, matrix, pruefung, stand

WURZEL = Path(__file__).resolve().parents[1]
ALLE = [
    "nachweis.toml",
    "docs/konventionen.md",
    "nachweise/README.md",
    "freigaben/README.md",
    "openspec/config.yaml",
    ".gitignore",
]


def lies_text(datei: Path) -> str:
    return datei.read_text(encoding="utf-8").replace("\r\n", "\n")


# [utest~test_leeres_projekt_bekommt_die_grundausstattung~1->req~init-grundausstattung~1]
def test_leeres_projekt_bekommt_die_grundausstattung(tmp_path):
    ergebnis = grundausstattung.lege_an(tmp_path)
    assert ergebnis.angelegt == ALLE and ergebnis.vorhanden == []
    assert all((tmp_path / pfad).is_file() for pfad in ALLE)
    konfig = tomllib.loads(lies_text(tmp_path / "nachweis.toml"))
    assert konfig["trace"]["quellen"] == ["openspec/specs", "src", "tests"] and "projekt" in konfig
    assert f"nachweis {__version__}" in lies_text(tmp_path / "docs/konventionen.md")
    assert "ausgabe/" in lies_text(tmp_path / ".gitignore")


# [utest~test_vorhandene_dateien_bleiben_unveraendert~1->req~init-grundausstattung~1]
def test_vorhandene_dateien_bleiben_unveraendert(tmp_path):
    (tmp_path / "openspec").mkdir()
    (tmp_path / "nachweis.toml").write_text("# eigene Einstellungen\n", encoding="utf-8")
    (tmp_path / "openspec/config.yaml").write_text("schema: spec-driven\n", encoding="utf-8")

    ergebnis = grundausstattung.lege_an(tmp_path)

    assert lies_text(tmp_path / "nachweis.toml") == "# eigene Einstellungen\n"
    assert lies_text(tmp_path / "openspec/config.yaml") == "schema: spec-driven\n"
    assert ergebnis.vorhanden == ["nachweis.toml", "openspec/config.yaml"]
    regeln = next(h for h in ergebnis.hinweise if h.startswith("openspec/config.yaml"))
    assert "rules:" in regeln and "Needs:" in regeln


# [utest~test_projekt_ohne_software~1->req~init-grundausstattung~1]
def test_projekt_ohne_software(tmp_path):
    ergebnis = grundausstattung.lege_an(tmp_path, ohne_code=True)
    assert "openspec/specs/beispiel/spec.md" in ergebnis.angelegt
    konfig = tomllib.loads(lies_text(tmp_path / "nachweis.toml"))
    assert konfig["trace"]["quellen"] == ["openspec/specs"] and konfig["matrix"]["junit"] == []
    (beispiel,) = kennungen.sammle(tmp_path / "openspec/specs")
    assert beispiel.kennungen == ("req~beispiel-messgenauigkeit~1",) and "Needs: meas" in beispiel.text
    assert kennungen.pruefe([beispiel]) == []


def test_konventionen_verweisen_auf_die_passende_version(tmp_path):
    text = grundausstattung.konventionen()
    assert text.startswith(f"<!-- Stand: nachweis {__version__}.")
    assert "](../" not in text
    assert f"{grundausstattung.REPOSITORY}/blob/v{__version__}/tests/daten/" in text


def test_vorlagen_entsprechen_den_quellen_im_repository():
    # Die Vorlagen sind Kopien; die Quelle ist docs/konventionen.md bzw. openspec/config.yaml dieses Repositorys.
    # Schlägt der Test fehl: Datei nach src/nachweis/vorlagen/<name>.vorlage kopieren.
    for vorlage, quelle in (("konventionen.md", "docs/konventionen.md"), ("openspec-config.yaml", "openspec/config.yaml")):
        assert grundausstattung.vorlage(vorlage).replace("\r\n", "\n") == lies_text(WURZEL / quelle), quelle


def test_probe_ohne_software_mit_echtem_openfasttrace(git_repo, tmp_path):
    grundausstattung.lege_an(git_repo.wurzel, ohne_code=True)
    git_repo.schreibe("nachweise/mp-01-genauigkeit.toml", messprotokoll("req~beispiel-messgenauigkeit~1"))
    git_repo.commit("Grundausstattung und erstes Messprotokoll")
    oft_lauf = echtes_oft(git_repo.wurzel)
    git = stand.git_lauf(git_repo.wurzel)

    ergebnis = pruefung.pruefe_projekt(git_repo.wurzel, oft_lauf)
    assert ergebnis.ok, ergebnis.befunde

    m, gruende, dateien = generator.abnahme(git_repo.wurzel, oft_lauf, git, tmp_path / "aus")
    assert m.anzahl()[matrix.ERFUELLT] == 1 and len(m.zeilen) == 1
    assert gruende == ["Es gibt keine Baseline: Der Anforderungsstand ist nicht vom Auftraggeber freigegeben."]
    assert all(d.is_file() for d in dateien)


def _regeln_ohne_schluesselpaar(text: str) -> list[str]:
    """Listeneinträge unter rules:, die YAML als Schlüssel-Wert-Paar liest (ungequotet mit „: “ oder „:“ am Ende).
    OpenSpec verwirft dann alle Regeln des Abschnitts."""
    falsch = []
    for zeile in text[text.index("rules:"):].splitlines():
        eintrag = zeile.strip()
        if not eintrag.startswith("- "):
            continue
        wert = eintrag[2:]
        gequotet = len(wert) > 1 and wert[0] == wert[-1] and wert[0] in "'\""
        if not gequotet and (": " in wert or wert.endswith(":")):
            falsch.append(wert)
    return falsch


# [utest~test_openspec_regeln_sind_zeichenketten~1->req~init-grundausstattung~1]
def test_openspec_regeln_sind_zeichenketten():
    for datei in (
        WURZEL / "src/nachweis/vorlagen/openspec-config.yaml.vorlage",
        WURZEL / "openspec/config.yaml",
        WURZEL / "beispiel/openspec/config.yaml",
    ):
        assert _regeln_ohne_schluesselpaar(datei.read_text(encoding="utf-8")) == [], datei


def test_pruefung_der_regeln_erkennt_schluesselpaar():
    assert _regeln_ohne_schluesselpaar("rules:\n  specs:\n    - Zeile `Feld: wert` steht\n") == ["Zeile `Feld: wert` steht"]
    assert _regeln_ohne_schluesselpaar("rules:\n  specs:\n    - 'Zeile `Feld: wert` steht'\n") == []
