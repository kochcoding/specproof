"""Der GitHub-Baustein (aktion/action.yml). Ohne YAML-Bibliothek: geprüft werden die Schritte als Textblöcke."""

import re
from pathlib import Path

WURZEL = Path(__file__).resolve().parents[1]
AKTION = (WURZEL / "aktion" / "action.yml").read_text(encoding="utf-8")


def schritte(text: str) -> list[str]:
    """Die Blöcke unter ``steps:``, je beginnend mit ``- ``."""
    bereich = text[text.index("  steps:"):]
    bloecke, aktuell = [], []
    for zeile in bereich.splitlines()[1:]:
        if zeile.startswith("    - "):
            if aktuell:
                bloecke.append("\n".join(aktuell))
            aktuell = [zeile]
        elif aktuell:
            aktuell.append(zeile)
    if aktuell:
        bloecke.append("\n".join(aktuell))
    return bloecke


# [utest~test_baustein_installiert_aus_eigenem_ordner~1->req~EIN-0004~1]
def test_baustein_installiert_aus_eigenem_ordner():
    (installieren,) = [s for s in schritte(AKTION) if "pip install" in s]
    assert 'python -m pip install --quiet "$GITHUB_ACTION_PATH/.."' in installieren
    # Keine zweite Versionsangabe: nicht aus einem Paketindex oder einer anderen Git-Adresse.
    assert "git+" not in AKTION and "pip install nachweis" not in AKTION


# [utest~test_baustein_fuehrt_den_festen_ablauf_aus~1->req~EIN-0004~1]
def test_baustein_fuehrt_den_festen_ablauf_aus():
    assert "using: composite" in AKTION
    (nachweis,) = [s for s in schritte(AKTION) if "python -m nachweis" in s]
    assert 'python -m nachweis ci --ausgabe "$AUSGABE"' in nachweis
    assert "AUSGABE: ${{ inputs.ausgabe }}" in nachweis
    reihenfolge = [s for s in schritte(AKTION)]
    assert reihenfolge.index(nachweis) > max(i for i, s in enumerate(reihenfolge) if "pip install" in s)


# [utest~test_baustein_legt_dokumente_auch_bei_fehlschlag_ab~1->req~EIN-0004~1]
def test_baustein_legt_dokumente_auch_bei_fehlschlag_ab():
    (ablegen,) = [s for s in schritte(AKTION) if "upload-artifact" in s]
    assert "if: always()" in ablegen
    assert "${{ inputs.wurzel }}/${{ inputs.ausgabe }}" in ablegen


def test_eigene_ci_nutzt_den_baustein():
    ci = (WURZEL / ".github" / "workflows" / "nachweis.yml").read_text(encoding="utf-8")
    assert "uses: ./aktion" in ci and "fetch-depth: 0" in ci


def eingaben(text: str) -> str:
    return text[text.index("inputs:"):text.index("runs:")]


# [utest~test_baustein_haengt_nur_bei_einem_release_an~1->req~EIN-0014~3]
def test_baustein_haengt_nur_bei_einem_release_an():
    (nachweis,) = [s for s in schritte(AKTION) if "python -m nachweis" in s]
    assert "EREIGNIS: ${{ github.event_name }}" in nachweis
    verzweigung = (
        '        if [ "$EREIGNIS" = "release" ]; then\n'
        '          python -m nachweis ci --ausgabe "$AUSGABE" --release-anhang "$RUNNER_TEMP/nachweis-release-anhang.txt"\n'
        "        else\n"
        '          python -m nachweis ci --ausgabe "$AUSGABE"\n'
        "        fi\n"
    )
    assert verzweigung in nachweis + "\n"
    assert nachweis.count("--release-anhang") == 1  # nur im Zweig für release

    (anhaengen,) = [s for s in schritte(AKTION) if "gh release upload" in s]
    assert "if: ${{ !cancelled() && github.event_name == 'release' }}" in anhaengen
    assert 'gh release upload "$TAG" "${dateien[@]}" --clobber' in anhaengen
    assert "$RUNNER_TEMP/nachweis-release-anhang.txt" in anhaengen
    assert "GH_TOKEN: ${{ inputs.token }}" in anhaengen and "TAG: ${{ github.event.release.tag_name }}" in anhaengen
    assert anhaengen.count("$GITHUB_STEP_SUMMARY") == 2  # angehängt oder nicht: die Zusammenfassung sagt es
    assert "  token:\n" in eingaben(AKTION) and "default: ${{ github.token }}" in eingaben(AKTION)
    # Kein anderer Schritt hängt etwas an ein Release.
    assert sum("gh release" in s for s in schritte(AKTION)) == 1


def jobs(text: str) -> dict[str, str]:
    """Die Jobs eines Workflows als Textblöcke, nach Namen."""
    bereich = text[text.index("\njobs:\n") + 7:]
    bloecke: dict[str, str] = {}
    name = None
    for zeile in bereich.splitlines():
        if zeile.startswith("  ") and not zeile.startswith("   ") and zeile.strip().endswith(":") and not zeile.strip().startswith("#"):
            name = zeile.strip()[:-1]
            bloecke[name] = ""
        elif name:
            bloecke[name] += zeile + "\n"
    return bloecke


# [utest~test_eigene_ci_haengt_das_pruefzeugnis_an_releases~1->req~EIN-0014~3]
def test_eigene_ci_haengt_das_pruefzeugnis_an_releases():
    ci = (WURZEL / ".github" / "workflows" / "nachweis.yml").read_text(encoding="utf-8")
    kopf = ci[:ci.index("\njobs:\n")]
    assert "  release:\n    types: [published]\n" in kopf
    assert "permissions:\n  contents: read\n" in kopf  # Vorgabe: nur lesen
    alle = jobs(ci)
    assert set(alle) == {"pruefen", "tests", "release"}
    assert "if: github.event_name != 'release'" in alle["pruefen"] and "if: github.event_name != 'release'" in alle["tests"]
    release = alle["release"]
    assert "if: github.event_name == 'release'" in release
    assert "    permissions:\n      contents: write\n" in release
    assert "uses: ./aktion" in release and "fetch-depth: 0" in release and "--junitxml=ausgabe/junit.xml" in release
    assert not any("contents: write" in alle[j] for j in ("pruefen", "tests"))


def run_bloecke(text: str) -> list[str]:
    """Der Inhalt jedes ``run:``-Schlüssels: die Zeile selbst und alle tiefer eingerückten darunter."""
    zeilen = text.splitlines()
    bloecke = []
    for i, zeile in enumerate(zeilen):
        schluessel = zeile.lstrip().removeprefix("- ")
        if not schluessel.startswith("run:"):
            continue
        einzug = len(zeile) - len(zeile.lstrip())
        inhalt = [schluessel[4:]]
        for folgende in zeilen[i + 1:]:
            if folgende.strip() and len(folgende) - len(folgende.lstrip()) <= einzug:
                break
            inhalt.append(folgende)
        bloecke.append("\n".join(inhalt))
    return bloecke


WORKFLOWS = sorted((WURZEL / ".github" / "workflows").glob("*.yml"))


def test_ausdruecke_stehen_nie_in_einem_run_block():
    """Eingaben gelangen über env in die Shell; ein ${{ … }} im Skript würde als Code ausgeführt (Script-Injection)."""
    for datei in [WURZEL / "aktion" / "action.yml", *WORKFLOWS]:
        bloecke = run_bloecke(datei.read_text(encoding="utf-8"))
        assert bloecke, datei
        for block in bloecke:
            assert "${{" not in block, f"{datei.name}: {block.strip()}"


def test_fremde_bausteine_sind_auf_einen_commit_festgelegt():
    """Ein Tag lässt sich verschieben, ein Commit nicht. Der Kommentar nennt die Version; Dependabot erneuert beide."""
    festgelegt = re.compile(r"^[\w.-]+/[\w./-]+@[0-9a-f]{40}  # v\d+\.\d+\.\d+$")
    for datei in [WURZEL / "aktion" / "action.yml", *WORKFLOWS]:
        for zeile in datei.read_text(encoding="utf-8").splitlines():
            schluessel = zeile.lstrip().removeprefix("- ")
            if schluessel.startswith("uses:"):
                ziel = schluessel[5:].strip()
                assert ziel.startswith("./") or festgelegt.match(ziel), f"{datei.name}: {ziel}"
