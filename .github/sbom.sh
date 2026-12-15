#!/usr/bin/env bash
# Erzeugt ausgabe/sbom.cdx.json: die SBOM von nachweis im Format CycloneDX 1.6.
#
# Die Python-Pakete liest cyclonedx-py aus einer frischen Umgebung, in der nur nachweis installiert ist, also
# ohne die Pakete für Tests. sbom.py trägt die Version von nachweis und die zur Laufzeit geladenen Programme
# OpenFastTrace und OpenSpec nach; danach wird das Ergebnis gegen das Schema geprüft.
set -euo pipefail

basis="${RUNNER_TEMP:-$(mktemp -d)}"
ziel="$basis/sbom-ziel"
werkzeug="$basis/sbom-werkzeug"

python -m venv "$ziel"
"$ziel/bin/pip" install --quiet .
python -m venv "$werkzeug"
"$werkzeug/bin/pip" install --quiet -r .github/requirements-sbom.txt

mkdir -p ausgabe
"$werkzeug/bin/cyclonedx-py" environment --pyproject pyproject.toml --sv 1.6 -o ausgabe/sbom.cdx.json "$ziel/bin/python"
"$ziel/bin/python" .github/sbom.py ausgabe/sbom.cdx.json
"$werkzeug/bin/python" - ausgabe/sbom.cdx.json <<'PRUEFUNG'
import sys
from cyclonedx.schema import SchemaVersion
from cyclonedx.validation.json import JsonStrictValidator

fehler = JsonStrictValidator(SchemaVersion.V1_6).validate_str(open(sys.argv[1], encoding="utf-8").read())
if fehler:
    sys.exit(f"SBOM verletzt das Schema von CycloneDX 1.6: {fehler}")
print("SBOM entspricht dem Schema von CycloneDX 1.6.")
PRUEFUNG
