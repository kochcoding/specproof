"""Ob die Dokumente eines Laufs an ein Release gehängt werden: ``python -m nachweis ci --release-anhang DATEI``.

Angehängt wird nur, wenn jeder Schritt von ``ci`` bestanden ist, der Stand keinen Vorbehalt hat und nichts offen
ist, weder eine Anforderung noch eine Kennung des Kundendokuments. Sonst bleibt die Datei leer, und die Ausgabe nennt jeden Grund. Die Entscheidung ist eine
Funktion ohne Ein- und Ausgabe, damit sie testbar ist; anhängen tut der GitHub-Baustein (``aktion/action.yml``) oder
die CI des Projekts.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .kundendokument import Zuordnung
from .matrix import Zeile


# Die Dokumente aus ``generator.abnahme``, in dieser Reihenfolge an das Release: zuerst das Prüfzeugnis.
DATEIEN = ("pruefzeugnis.pdf", "pruefzeugnis.json", "abnahmeprotokoll.pdf", "nachweismatrix.pdf", "nachweismatrix.csv")


@dataclass(frozen=True)
class Entscheidung:
    anhaengen: bool
    gruende: tuple[str, ...] = ()


# [impl->req~EIN-0014~4]
def entscheide(
    fehlgeschlagen: list[str], vorbehalte: list[str], offene: list[Zeile], nicht_aufgegriffen: list[Zuordnung] = ()
) -> Entscheidung:
    """``vorbehalte`` sind die Gründe aus ``generator.vorbehalte`` (keine Baseline, Baseline ohne gültigen
    Freigabedatensatz, nicht committete Änderungen mit Pfaden); ``nicht_aufgegriffen`` sind die Kennungen des
    Kundendokuments ohne Anforderung. Treffen mehrere Gründe zu, stehen alle darin."""
    gruende = [f"Schritt fehlgeschlagen: {name}" for name in fehlgeschlagen]
    gruende += vorbehalte
    if offene:
        gruende.append(f"{len(offene)} Anforderung(en) offen: " + ", ".join(f"{z.kennung}~{z.revision}" for z in offene))
    if nicht_aufgegriffen:
        gruende.append(
            f"{len(nicht_aufgegriffen)} Kennung(en) des Kundendokuments nicht aufgegriffen: "
            + ", ".join(z.eintrag.kennung for z in nicht_aufgegriffen)
        )
    return Entscheidung(not gruende, tuple(gruende))


# [impl->req~EIN-0014~4]
def schreibe(entscheidung: Entscheidung, datei: Path, anhaenge: list[Path]) -> Path:
    """Je Zeile ein Pfad, wenn angehängt wird; sonst eine leere Datei."""
    datei.parent.mkdir(parents=True, exist_ok=True)
    inhalt = "".join(f"{pfad.as_posix()}\n" for pfad in anhaenge) if entscheidung.anhaengen else ""
    datei.write_text(inhalt, encoding="utf-8", newline="\n")
    return datei
