"""Ermittelt den Stand, für den eine Nachweismatrix gilt: Baseline, Commit, Zeitpunkt, Entwurf."""

from __future__ import annotations

import datetime as dt
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

GitLauf = Callable[[list[str]], subprocess.CompletedProcess[str]]
KEINE_BASELINE = "keine Baseline"


@dataclass(frozen=True)
class Stand:
    baseline: str
    commit: str
    zeitpunkt: str
    entwurf: bool


def git_lauf(wurzel: Path) -> GitLauf:
    def lauf(args: list[str]) -> subprocess.CompletedProcess[str]:
        try:
            return subprocess.run(["git", *args], cwd=wurzel, capture_output=True, text=True, encoding="utf-8")
        except FileNotFoundError:
            return subprocess.CompletedProcess(["git", *args], 127, "", "git ist nicht installiert")

    return lauf


# [impl->req~versionsstempel~1]
def ermittle(git: GitLauf, baseline: str | None = None, jetzt: dt.datetime | None = None) -> Stand:
    commit_lauf = git(["rev-parse", "--short=12", "HEAD"])
    commit = commit_lauf.stdout.strip() if commit_lauf.returncode == 0 else "unbekannt"
    status = git(["status", "--porcelain"])
    # Ohne lesbaren Git-Status lässt sich ein sauberer Stand nicht belegen: dann Entwurf.
    entwurf = status.returncode != 0 or bool(status.stdout.strip()) or commit == "unbekannt"
    if baseline is None:
        tag = git(["describe", "--tags", "--abbrev=0", "--match", "baseline/*"])
        baseline = tag.stdout.strip() if tag.returncode == 0 and tag.stdout.strip() else KEINE_BASELINE
    zeitpunkt = (jetzt or dt.datetime.now().astimezone()).isoformat(timespec="seconds")
    return Stand(baseline=baseline, commit=commit, zeitpunkt=zeitpunkt, entwurf=entwurf)
