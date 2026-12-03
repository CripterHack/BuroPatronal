#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-only
"""Validate a manually prepared public-only candidate; never write or publish."""
import argparse
import json
from pathlib import Path
import sys
from validate import validate_document

def candidate_is_valid(candidate):
    return isinstance(candidate, dict) and not validate_document(
        {"schema_version": 1, "reports": [candidate]}
    )

def main():
    parser = argparse.ArgumentParser(description="Validar un candidato público ya sanitizado")
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        candidate = json.loads(args.file.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError):
        print("No se pudo leer un candidato JSON válido.", file=sys.stderr)
        return 1
    if not candidate_is_valid(candidate):
        print("Candidato rechazado por estructura. No se publica ningún dato.", file=sys.stderr)
        return 1
    print("Estructura válida; falta aprobación editorial humana. No se escribió ningún archivo.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
