"""Der GitHub-Baustein (aktion/action.yml). Ohne YAML-Bibliothek: geprüft werden die Schritte als Textblöcke."""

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


# [utest~test_baustein_installiert_aus_eigenem_ordner~1->req~ci-baustein~1]
def test_baustein_installiert_aus_eigenem_ordner():
    (installieren,) = [s for s in schritte(AKTION) if "pip install" in s]
    assert 'python -m pip install --quiet "$GITHUB_ACTION_PATH/.."' in installieren
    # Keine zweite Versionsangabe: nicht aus einem Paketindex oder einer anderen Git-Adresse.
    assert "git+" not in AKTION and "pip install nachweis" not in AKTION


# [utest~test_baustein_fuehrt_den_festen_ablauf_aus~1->req~ci-baustein~1]
def test_baustein_fuehrt_den_festen_ablauf_aus():
    assert "using: composite" in AKTION
    (nachweis,) = [s for s in schritte(AKTION) if "python -m nachweis" in s]
    assert 'python -m nachweis ci --ausgabe "${{ inputs.ausgabe }}"' in nachweis
    reihenfolge = [s for s in schritte(AKTION)]
    assert reihenfolge.index(nachweis) > max(i for i, s in enumerate(reihenfolge) if "pip install" in s)


# [utest~test_baustein_legt_dokumente_auch_bei_fehlschlag_ab~1->req~ci-baustein~1]
def test_baustein_legt_dokumente_auch_bei_fehlschlag_ab():
    (ablegen,) = [s for s in schritte(AKTION) if "upload-artifact" in s]
    assert "if: always()" in ablegen
    assert "${{ inputs.wurzel }}/${{ inputs.ausgabe }}" in ablegen


def test_eigene_ci_nutzt_den_baustein():
    ci = (WURZEL / ".github" / "workflows" / "nachweis.yml").read_text(encoding="utf-8")
    assert "uses: ./aktion" in ci and "fetch-depth: 0" in ci
