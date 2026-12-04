"""Der feste Ablauf für jede CI: ``python -m nachweis ci``.

Reihenfolge: flacher Klon? → OpenSpec validieren → Nachweiskette prüfen → Abnahmeprotokoll und Matrix.
Alle Schritte laufen auch nach einem Fehlschlag weiter, damit die Dokumente zur Fehlersuche vorliegen;
der Rückgabewert ist der schlechteste.
"""

from __future__ import annotations

import os
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

from .stand import GitLauf

OPENSPEC_VERSION = "2.3.0"
OHNE_NUTZUNGSDATEN = {"DO_NOT_TRACK": "1", "OPENSPEC_TELEMETRY": "0"}
FLACHER_KLON = (
    "Das Repository ist flach geklont (ohne vollständige Historie). Ohne Historie und Tags sieht die Prüfung "
    "keine Baselines. Abhilfe in GitHub Actions: actions/checkout mit `fetch-depth: 0`; sonst `git fetch --unshallow --tags`."
)
OHNE_NPX = (
    "npx (Node.js) wurde nicht gefunden; es wird für die OpenSpec-Validierung gebraucht. "
    "Abhilfe: Node.js installieren (in GitHub Actions: actions/setup-node)."
)

Lauf = Callable[..., subprocess.CompletedProcess]


@dataclass(frozen=True)
class Schritt:
    name: str
    ausfuehren: Callable[[], int]


# [impl->req~flacher-checkout~1]
def pruefe_klon(git: GitLauf) -> str | None:
    """Meldung, wenn das Repository flach geklont ist; sonst None (auch ohne Git-Repository)."""
    lauf = git(["rev-parse", "--is-shallow-repository"])
    if lauf.returncode == 0 and lauf.stdout.strip() == "true":
        return FLACHER_KLON
    return None


# [impl->req~ci-ablauf~1]
def validiere_openspec(wurzel: Path, lauf: Lauf = subprocess.run, finde: Callable[[str], str | None] = shutil.which) -> int:
    npx = finde("npx")
    if npx is None:
        print(f"Fehler: {OHNE_NPX}")
        return 2
    befehl = [npx, "--yes", f"@fission-ai/openspec@{OPENSPEC_VERSION}", "validate", "--all", "--strict", "--no-interactive"]
    return lauf(befehl, cwd=wurzel, env={**os.environ, **OHNE_NUTZUNGSDATEN}).returncode


# [impl->req~ci-ablauf~1]
def fuehre_aus(schritte: list[Schritt], fehler: tuple[type[BaseException], ...] = ()) -> int:
    ergebnisse: list[tuple[str, int]] = []
    for schritt in schritte:
        print(f"\n== {schritt.name} ==", flush=True)
        try:
            code = schritt.ausfuehren()
        except fehler as ausnahme:
            print(f"Fehler: {ausnahme}")
            code = 2
        ergebnisse.append((schritt.name, code))
    print("\n== Zusammenfassung ==")
    for name, code in ergebnisse:
        print(f"  {name}: {'in Ordnung' if code == 0 else f'fehlgeschlagen (Rückgabewert {code})'}")
    return max((code for _, code in ergebnisse), default=0)
