"""Ergänzt die SBOM des Pakets um das, was cyclonedx-py nicht sieht.

cyclonedx-py liest die installierten Python-Pakete. Es kennt weder die Version von nachweis (sie steht dynamisch
in nachweis.__version__) noch die beiden Programme, die nachweis zur Laufzeit in fester Version lädt und nicht
mitliefert: OpenFastTrace und OpenSpec (SECURITY.md). Dieses Skript trägt sie nach; die CI prüft das Ergebnis
danach gegen das Schema von CycloneDX.

Aufruf (CI, Job pruefen und release), mit dem Python, in dem nachweis installiert ist:

    python .github/sbom.py <sbom.cdx.json>
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import nachweis
from nachweis import oft
from nachweis.ablauf import OPENSPEC_VERSION

ZUR_LAUFZEIT = "Nicht im Paket enthalten; nachweis lädt es zur Laufzeit in dieser festen Version und führt es als eigenen Prozess aus."


def openfasttrace() -> dict:
    return {
        "type": "application",
        "bom-ref": f"openfasttrace=={oft.VERSION}",
        "name": "openfasttrace",
        "group": "org.itsallcode",
        "version": oft.VERSION,
        "description": ZUR_LAUFZEIT + " Jedes Archiv wird vor dem Entpacken gegen seine SHA-256-Prüfsumme geprüft.",
        "licenses": [{"license": {"name": "GPL-3.0"}}],
        "purl": f"pkg:github/itsallcode/openfasttrace@{oft.VERSION}",
        "externalReferences": [
            {
                "type": "distribution",
                "url": oft.BASIS_URL + paket.datei,
                "hashes": [{"alg": "SHA-256", "content": paket.sha256}],
            }
            for paket in oft.PAKETE.values()
        ],
    }


def openspec() -> dict:
    return {
        "type": "application",
        "bom-ref": f"openspec=={OPENSPEC_VERSION}",
        "name": "openspec",
        "group": "@fission-ai",
        "version": OPENSPEC_VERSION,
        "description": ZUR_LAUFZEIT + " Aufruf über npx mit DO_NOT_TRACK=1.",
        "licenses": [{"license": {"id": "MIT"}}],
        "purl": f"pkg:npm/%40fission-ai/openspec@{OPENSPEC_VERSION}",
    }


def ergaenze(bom: dict) -> dict:
    wurzel = bom["metadata"]["component"]
    wurzel["version"] = nachweis.__version__
    wurzel["purl"] = f"pkg:pypi/nachweis@{nachweis.__version__}"
    # Die virtuelle Umgebung bringt pip mit; zu nachweis gehört es nicht.
    bom["components"] = [k for k in bom.get("components", []) if k["name"] != "pip"]
    bom["dependencies"] = [d for d in bom.get("dependencies", []) if not d["ref"].startswith("pip==")]
    neu = [openfasttrace(), openspec()]
    bom["components"] += neu
    for abhaengigkeit in bom["dependencies"]:
        if abhaengigkeit["ref"] == wurzel["bom-ref"]:
            abhaengigkeit["dependsOn"] = sorted(abhaengigkeit.get("dependsOn", []) + [k["bom-ref"] for k in neu])
    bom["dependencies"] += [{"ref": k["bom-ref"]} for k in neu]
    return bom


def main(pfad: str) -> int:
    datei = Path(pfad)
    bom = ergaenze(json.loads(datei.read_text(encoding="utf-8")))
    datei.write_text(json.dumps(bom, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    namen = ", ".join(f"{k['name']} {k['version']}" for k in bom["components"])
    print(f"SBOM für nachweis {nachweis.__version__}: {namen}")
    return 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
