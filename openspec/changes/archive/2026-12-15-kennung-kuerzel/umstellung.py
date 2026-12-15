"""Einmalige Umstellung dieses Repositorys und seines Beispiels auf Kennungen mit Bereichskürzel (#41).

Aufruf aus der Wurzel des Repositorys:

    python openspec/changes/archive/2026-12-15-kennung-kuerzel/umstellung.py

Bildet die Zuordnung alt → neu (die Revision bleibt), ersetzt die alten Kennungen in den unten genannten
Bereichen, schreibt die Zuordnung als ``umstellung.csv`` neben dieses Skript und endet mit 1, wenn danach
noch eine alte Kennung in einer Datei unter Git steht, die nicht bewusst ausgenommen ist. Gibt es
``umstellung.csv`` schon, gilt die Zuordnung daraus: Ein zweiter Aufruf ändert nichts und prüft nur.

Nicht angefasst werden archivierte Vorschläge, ``CHANGELOG.md``, der Mutationsvermerk (er wird im PR von
1.5.0 neu erzeugt) sowie Bericht und PDF des Bestandteils im Beispiel: Sie stammen aus einem anderen
Repository und stehen mit Prüfsumme in der Stückliste. Tests, die ein eigenes Beispiel mit sprechenden
Kennungen nachbauen (etwa ``req~export`` in ``tests/test_ausgabe.py``), behalten es; in ``tests/`` ändern
sich nur die Verweise in Tags.
"""

import csv
import re
import subprocess
import sys
from pathlib import Path

ORDNER = Path(__file__).resolve().parent
WURZEL = ORDNER.parents[3]

# Kürzel dieses Repositorys je Ordner der Spezifikation; Nummern in der Reihenfolge der Anforderungen.
REPOSITORY = {
    "abnahmeunterlagen": "ABN",
    "einbindung": "EIN",
    "mutation": "MUT",
    "nachweiskette": "KET",
    "nachweismatrix": "MAT",
    "pruefzeugnis": "PRZ",
}

# Beispielprojekt mit der Standardlegende, je Anforderung ein anderes Kürzel (design.md).
BEISPIEL = {
    "alarm": "SAF-0001",
    "messgenauigkeit": "FNC-0001",
    "typenschild": "REG-0001",
    "knopfzelle": "PFM-0001",
    "fahrenheit": "USE-0001",
    "sensormodul": "INF-0001",
}

ANFORDERUNG = re.compile(r"^### Requirement: (?P<titel>.+)\n`req~(?P<name>[a-z0-9-]+)~(?P<rev>[0-9]+)`$", re.MULTILINE)
TAG = re.compile(r"\[(?:impl|utest|itest|negtest)[^\]\n]*->[^\]\n]*\]")
BESTANDTEIL = {"beispiel/nachweise/in-02-sensormodul-pruefzeugnis.json", "beispiel/nachweise/in-02-sensormodul-pruefzeugnis.pdf"}
# Bleiben unverändert; tests/ ist über die Tags abgedeckt, die Vorlagen von nachweis.toml zeigen die Form ohne Legende.
AUSNAHMEN = (
    "openspec/changes/archive/", "CHANGELOG.md", "nachweise/mutation.json", "tests/", *sorted(BESTANDTEIL),
    "src/nachweis/vorlagen/nachweis.toml.vorlage", "src/nachweis/vorlagen/nachweis-ohne-code.toml.vorlage",
)


def anforderungen(spec: Path) -> list[tuple[str, str]]:
    """(Kurzname, Titel) in der Reihenfolge der Datei."""
    return [(m["name"], m["titel"].strip()) for m in ANFORDERUNG.finditer(spec.read_text(encoding="utf-8"))]


def zuordnung() -> tuple[dict[str, str], dict[str, str], list[tuple[str, str, str]]]:
    if (ORDNER / "umstellung.csv").is_file():  # schon umgestellt: die Spezifikationen tragen die neuen Kennungen
        with (ORDNER / "umstellung.csv").open(encoding="utf-8-sig", newline="") as f:
            zeilen = [tuple(z) for z in list(csv.reader(f, delimiter=";"))[1:]]
        alle = {alt.removeprefix("req~"): neu.removeprefix("req~") for alt, neu, _ in zeilen}
        return {k: v for k, v in alle.items() if k not in BEISPIEL}, BEISPIEL, zeilen
    repository, zeilen = {}, []
    for ordner, kuerzel in REPOSITORY.items():
        for nummer, (name, titel) in enumerate(anforderungen(WURZEL / "openspec/specs" / ordner / "spec.md"), 1):
            repository[name] = f"{kuerzel}-{nummer:04d}"
            zeilen.append((f"req~{name}", f"req~{repository[name]}", titel))
    titel_beispiel = dict(anforderungen(WURZEL / "beispiel/openspec/specs/temperaturlogger/spec.md"))
    if set(titel_beispiel) != set(BEISPIEL):
        sys.exit(f"Beispiel hat andere Anforderungen als erwartet: {sorted(titel_beispiel)}")
    zeilen += [(f"req~{alt}", f"req~{neu}", titel_beispiel[alt]) for alt, neu in BEISPIEL.items()]
    return repository, BEISPIEL, zeilen


def muster(namen: dict[str, str]) -> re.Pattern:
    # Längste zuerst und kein Zeichen eines Kurznamens danach: req~export trifft nicht req~export-filter.
    alternativen = "|".join(re.escape(n) for n in sorted(namen, key=len, reverse=True))
    return re.compile(rf"req~({alternativen})(?![a-z0-9_-])")


def ersetze(text: str, namen: dict[str, str]) -> str:
    return muster(namen).sub(lambda m: "req~" + namen[m[1]], text)


# Art, wie ein Bereich umgestellt wird: ganzer Text, nur Tags, nur das Feld kennung, alle Zeilen außer denen,
# die die Form ohne Legende zeigen.
def ganz(text, namen):
    return ersetze(text, namen)


def nur_tags(text, namen):
    return TAG.sub(lambda m: ersetze(m[0], namen), text)


def nur_kennung(text, namen):
    return re.sub(r"^kennung\s*=.*$", lambda m: ersetze(m[0], namen), text, flags=re.MULTILINE)


def ohne_legende_bleibt(text, namen):
    return "".join(z if re.search("ohne (Legende|Kürzel)", z) else ersetze(z, namen) for z in text.splitlines(keepends=True))


def bereiche(repository: dict[str, str], beispiel: dict[str, str]):
    """(Dateien, Zuordnung, Art) je umgestelltem Bereich."""
    def dateien(*muster_):
        return sorted({p for m in muster_ for p in WURZEL.glob(m) if p.is_file() and "__pycache__" not in p.parts})

    beispiel_dateien = [p for p in dateien("beispiel/**/*") if p.relative_to(WURZEL).as_posix() not in BESTANDTEIL
                        and p.suffix in {".md", ".toml", ".py", ".yaml"}]
    return [
        (dateien("openspec/specs/**/*.md"), repository, ganz),
        (dateien("src/**/*.py", "aktion/**/*"), repository, ganz),
        (dateien("tests/**/*.py"), repository, nur_tags),
        (dateien("nachweise/*.toml"), repository, nur_kennung),
        (beispiel_dateien, beispiel, ohne_legende_bleibt),
        (dateien("tests/test_beispiel.py", "src/nachweis/manuell.py"), beispiel, ganz),
        (dateien("README.md", "docs/konventionen.md", "src/nachweis/vorlagen/konventionen.md.vorlage"), beispiel,
         ohne_legende_bleibt),
    ]


def reste(repository: dict[str, str], beispiel: dict[str, str]) -> list[str]:
    """Dateien unter Git, in denen noch eine alte Kennung steht: in einem umgestellten Bereich nach dessen Art,
    sonst irgendwo im Text. Ausgenommen ist nur, was bewusst bleibt (AUSNAHMEN)."""
    abgedeckt: dict[Path, list] = {}
    for dateien, namen, art in bereiche(repository, beispiel):
        for datei in dateien:
            abgedeckt.setdefault(datei, []).append((namen, art))
    alle = {**repository, **beispiel}
    unter_git = subprocess.run(["git", "ls-files"], cwd=WURZEL, capture_output=True, text=True, check=True).stdout
    funde = []
    for name in unter_git.splitlines():
        if name.startswith(AUSNAHMEN):
            continue
        try:
            text = (WURZEL / name).read_text(encoding="utf-8")
        except (UnicodeDecodeError, FileNotFoundError):
            continue  # Bilder, PDFs
        if any(art(text, namen) != text for namen, art in abgedeckt.get(WURZEL / name, [(alle, ganz)])):
            funde.append(name)
    return funde


def main() -> int:
    repository, beispiel, zeilen = zuordnung()
    geaendert = []
    for dateien, namen, art in bereiche(repository, beispiel):
        for datei in dateien:
            alt = datei.read_text(encoding="utf-8")
            neu = art(alt, namen)
            if neu != alt:
                datei.write_text(neu, encoding="utf-8", newline="")
                geaendert.append(datei.relative_to(WURZEL).as_posix())

    with (ORDNER / "umstellung.csv").open("w", encoding="utf-8-sig", newline="") as f:
        schreiber = csv.writer(f, delimiter=";", lineterminator="\n")
        schreiber.writerow(["alt", "neu", "Titel"])
        schreiber.writerows(zeilen)

    rest = reste(repository, beispiel)
    print(f"{len(zeilen)} Kennungen zugeordnet, {len(geaendert)} Dateien geändert:")
    for name in geaendert:
        print(f"  {name}")
    if rest:
        print("Noch alte Kennungen in:", *rest, sep="\n  ", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
