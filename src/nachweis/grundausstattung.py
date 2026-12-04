"""Grundausstattung für ein Projekt: ``python -m nachweis init [--ohne-code]``.

Legt nur an, was fehlt, und verändert keine vorhandene Datei. Die Vorlagen liegen im Paket
(``vorlagen/*.vorlage``; die Endung hält OpenFastTrace davon ab, sie als Anforderungen zu lesen).
Empfohlene Reihenfolge im Projekt: erst ``openspec init``, dann ``python -m nachweis init``.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from importlib import resources
from pathlib import Path

from . import __version__

REPOSITORY = "https://github.com/kochcoding/requirementManagement"
RELATIVER_LINK = re.compile(r"\]\(\.\./([^)]+)\)")


@dataclass
class Ergebnis:
    angelegt: list[str] = field(default_factory=list)
    vorhanden: list[str] = field(default_factory=list)
    hinweise: list[str] = field(default_factory=list)


def vorlage(name: str) -> str:
    return (resources.files("nachweis") / "vorlagen" / f"{name}.vorlage").read_text(encoding="utf-8")


def konventionen() -> str:
    """Konventionen mit Versionsangabe; Verweise in dieses Repository zeigen auf die passende Version."""
    text = RELATIVER_LINK.sub(lambda m: f"]({REPOSITORY}/blob/v{__version__}/{m.group(1)})", vorlage("konventionen.md"))
    kopf = (
        f"<!-- Stand: nachweis {__version__}. Quelle: {REPOSITORY}/blob/v{__version__}/docs/konventionen.md\n"
        "     Mit `python -m nachweis init` angelegt; bei einem Versionswechsel bewusst aktualisieren. -->\n\n"
    )
    return kopf + text


def _openspec_regeln() -> str:
    text = vorlage("openspec-config.yaml")
    return text[text.index("rules:"):].rstrip()


# [impl->req~init-grundausstattung~1]
def lege_an(wurzel: Path, ohne_code: bool = False) -> Ergebnis:
    ergebnis = Ergebnis()
    dateien = {
        "nachweis.toml": vorlage("nachweis-ohne-code.toml" if ohne_code else "nachweis.toml"),
        "docs/konventionen.md": konventionen(),
        "nachweise/README.md": vorlage("nachweise-README.md"),
        "freigaben/README.md": vorlage("freigaben-README.md"),
        "openspec/config.yaml": vorlage("openspec-config.yaml"),
        ".gitignore": vorlage("gitignore"),
    }
    if ohne_code:
        dateien["openspec/specs/beispiel/spec.md"] = vorlage("beispiel-spec.md")

    for pfad, inhalt in dateien.items():
        ziel = wurzel / pfad
        if ziel.exists():
            ergebnis.vorhanden.append(pfad)
            continue
        ziel.parent.mkdir(parents=True, exist_ok=True)
        ziel.write_text(inhalt, encoding="utf-8", newline="\n")
        ergebnis.angelegt.append(pfad)

    if "openspec/config.yaml" in ergebnis.vorhanden:
        ergebnis.hinweise.append(
            "openspec/config.yaml gibt es schon und bleibt unverändert. Diese Regeln bitte übernehmen "
            "(und im Abschnitt context auf docs/konventionen.md verweisen):\n\n" + _openspec_regeln()
        )
    if ".gitignore" in ergebnis.vorhanden:
        ergebnis.hinweise.append(
            ".gitignore gibt es schon und bleibt unverändert. Bitte `ausgabe/` und `.cache/` aufnehmen, sonst "
            "gilt jeder Stand nach einem Lauf als Entwurf."
        )
    schritte = [
        "Nächste Schritte:",
        "  1. Angaben unter [projekt] in nachweis.toml ausfüllen.",
        "  2. Anforderungen über einen OpenSpec-Änderungsvorschlag anlegen (Regeln: docs/konventionen.md).",
    ]
    if ohne_code:
        schritte.append(
            "  3. Die Beispielanforderung (openspec/specs/beispiel/) ersetzen; sie ist unbelegt, bis ein echtes "
            "Messprotokoll unter nachweise/ liegt."
        )
    schritte.append("  Prüfen: python -m nachweis ci (braucht volle Git-Historie und Node.js).")
    ergebnis.hinweise.append("\n".join(schritte))
    return ergebnis
