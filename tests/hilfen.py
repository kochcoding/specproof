"""Hilfen für Tests: Spezifikationstexte bauen und ein echtes Git-Repository im Testordner führen."""

from __future__ import annotations

import subprocess
from pathlib import Path

# Eigene Identität und keine fremden Hooks/Signaturen: Die Tests laufen so auch in der CI ohne Git-Einstellungen.
GIT_EINSTELLUNGEN = [
    "-c", "user.name=Test",
    "-c", "user.email=test@example.invalid",
    "-c", "commit.gpgsign=false",
    "-c", "tag.gpgsign=false",
    "-c", "core.autocrlf=false",
    "-c", "core.hooksPath=keine-hooks",
    "-c", "init.defaultBranch=main",
]


def anforderung_md(kennung: str, titel: str, text: str = "Das System SHALL etwas tun.", needs: str = "impl, utest") -> str:
    return f"### Requirement: {titel}\n{text}\n\n`{kennung}`\n\nNeeds: {needs}\n\n#### Scenario: S\n- **WHEN** a\n- **THEN** b\n"


def anforderung_neu(
    kennung: str,
    titel: str,
    stufe: str = "MUST",
    aussage: str = "Das System speichert den Wert.",
    needs: str = "impl, utest",
    sichtbarkeit: str = "",
) -> str:
    """Anforderung im Feldformat ab 1.1.0: Kennung, Feldzeilen, Aussage, Needs, Szenario."""
    felder = f"Verbindlichkeit: {stufe}\n\n" + (f"Sichtbarkeit: {sichtbarkeit}\n\n" if sichtbarkeit else "")
    return (
        f"### Requirement: {titel}\n`{kennung}`\n\n{felder}{aussage}\n\nNeeds: {needs}\n\n"
        "#### Scenario: S\n- **WHEN** a\n- **THEN** b\n"
    )


def spec_md(*bloecke: str, name: str = "x") -> str:
    return f"# {name} Specification\n\n## Purpose\nZweck.\n\n## Requirements\n\n" + "\n".join(bloecke)


class GitRepo:
    def __init__(self, wurzel: Path):
        self.wurzel = wurzel
        self.wurzel.mkdir(parents=True, exist_ok=True)
        self.git("init", "-q")

    def git(self, *args: str) -> str:
        lauf = subprocess.run(
            ["git", *GIT_EINSTELLUNGEN, *args], cwd=self.wurzel, capture_output=True, text=True, encoding="utf-8"
        )
        assert lauf.returncode == 0, f"git {' '.join(args)}: {lauf.stderr}"
        return lauf.stdout

    def schreibe(self, pfad: str, text: str) -> Path:
        datei = self.wurzel / pfad
        datei.parent.mkdir(parents=True, exist_ok=True)
        datei.write_text(text, encoding="utf-8", newline="\n")
        return datei

    def commit(self, nachricht: str = "Stand") -> str:
        self.git("add", "-A")
        self.git("commit", "-q", "-m", nachricht)
        return self.git("rev-parse", "HEAD").strip()

    def tag(self, name: str, annotiert: bool = True) -> None:
        if annotiert:
            self.git("tag", "-a", name, "-m", name)
        else:
            self.git("tag", name)


def echtes_oft(wurzel: Path):
    """OpenFastTrace in der festgelegten Version (Zwischenspeicher wie die Kommandozeile)."""
    import os

    from nachweis import oft

    zwischenspeicher = Path(os.environ.get("NACHWEIS_CACHE", Path(__file__).resolve().parents[1] / ".cache"))
    programm = oft.hole(zwischenspeicher)
    return lambda args: oft.fuehre_aus(programm, args, wurzel)


def messprotokoll(kennung: str, urteil: str = "bestanden") -> str:
    return (
        f'kennung = "{kennung}"\nmethode = "messung"\nversion = "v1.0"\ndatum = 2026-12-04\n'
        f'pruefer = "M. Muster"\nurteil = "{urteil}"\n'
    )
