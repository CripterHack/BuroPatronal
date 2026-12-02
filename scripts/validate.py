#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-only
"""Validate the public catalog using only Python's standard library.

This is a validator for this project's data model, not a general JSON Schema
implementation. Enums, field sets, and string patterns come from the schema.
Editorial checks also enforce unique IDs and chronological consistency.
"""

import argparse
from datetime import date
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "site/data/reports.schema.json").read_text(encoding="utf-8"))
REPORT_SCHEMA = SCHEMA["properties"]["reports"]["items"]
SOURCE_SCHEMA = REPORT_SCHEMA["properties"]["sources"]["items"]
RESPONSE_SCHEMA = REPORT_SCHEMA["properties"]["response"]


def validate_document(document):
    """Return human-readable errors; an empty list means structurally valid."""
    errors = []

    def error(path, message):
        errors.append(f"{path}: {message}")

    def object_fields(value, schema, path):
        if not isinstance(value, dict):
            error(path, "debe ser un objeto")
            return False
        for name in schema["required"]:
            if name not in value:
                error(path, f"falta el campo {name}")
        for name in value:
            if name not in schema["properties"]:
                error(path, f"campo desconocido {name}")
        return True

    def text_value(value, schema, path):
        if not isinstance(value, str) or not value.strip():
            error(path, "debe ser texto no vacío")
            return False
        if "pattern" in schema and re.search(schema["pattern"], value) is None:
            error(path, "formato no válido")
            return False
        if "enum" in schema and value not in schema["enum"]:
            error(path, "valor fuera del catálogo permitido")
            return False
        return True

    def date_value(value, schema, path):
        if not text_value(value, schema, path):
            return None
        try:
            return date.fromisoformat(value)
        except ValueError:
            error(path, "debe ser una fecha real AAAA-MM-DD")
            return None

    def url_value(value, schema, path):
        if not text_value(value, schema, path):
            return
        try:
            parsed = urlsplit(value)
            port = parsed.port  # Access also validates the port range.
            if (parsed.scheme != "https" or not parsed.hostname
                    or parsed.username is not None or parsed.password is not None
                    or "\\" in value or any(ord(char) <= 32 or ord(char) == 127 for char in value)):
                raise ValueError("unsafe URL")
            if port is not None and not 1 <= port <= 65535:
                raise ValueError("invalid port")
        except ValueError:
            error(path, "debe ser una URL HTTPS sin credenciales ni espacios")

    def publication(value, schema, path, updated):
        if not object_fields(value, schema, path):
            return
        props = schema["properties"]
        for name in ("title", "summary"):
            if name in props and name in value:
                text_value(value[name], props[name], f"{path}.{name}")
        if "url" in value:
            url_value(value["url"], props["url"], f"{path}.url")
        if "published_at" in value:
            published = date_value(value["published_at"], props["published_at"], f"{path}.published_at")
            if published and updated and published > updated:
                error(path, "la fecha de la fuente o respuesta no puede superar updated_at")

    if not object_fields(document, SCHEMA, "catálogo"):
        return errors
    if "schema_version" in document and (type(document["schema_version"]) is not int or document["schema_version"] != 1):
        error("schema_version", "debe ser el entero 1")
    if "reports" not in document:
        return errors
    if not isinstance(document["reports"], list):
        error("reports", "debe ser una lista")
        return errors

    seen = set()
    props = REPORT_SCHEMA["properties"]
    for index, report in enumerate(document["reports"]):
        path = f"reports[{index}]"
        if not object_fields(report, REPORT_SCHEMA, path):
            continue
        for name in ("id", "company", "state", "category", "summary", "status"):
            if name in report:
                text_value(report[name], props[name], f"{path}.{name}")
        report_id = report.get("id")
        if isinstance(report_id, str):
            if report_id in seen:
                error(f"{path}.id", "identificador duplicado")
            seen.add(report_id)
        dates = {}
        for name in ("published_at", "updated_at"):
            if name in report:
                dates[name] = date_value(report[name], props[name], f"{path}.{name}")
        published, updated = dates.get("published_at"), dates.get("updated_at")
        if published and updated and updated < published:
            error(path, "updated_at no puede ser anterior a published_at")
        if "sources" in report:
            if not isinstance(report["sources"], list) or not report["sources"]:
                error(f"{path}.sources", "debe contener al menos una fuente")
            else:
                for source_index, source in enumerate(report["sources"]):
                    publication(source, SOURCE_SCHEMA, f"{path}.sources[{source_index}]", updated)
        if "response" in report:
            publication(report["response"], RESPONSE_SCHEMA, f"{path}.response", updated)
    return errors


def main():
    parser = argparse.ArgumentParser(description="Validar el catálogo público de Buró Patronal")
    parser.add_argument("file", nargs="?", type=Path, default=ROOT / "site/data/reports.json")
    args = parser.parse_args()
    try:
        document = json.loads(args.file.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        print(f"No se pudo leer el catálogo: {exc}", file=sys.stderr)
        return 1
    errors = validate_document(document)
    if errors:
        print("Catálogo inválido:\n" + "\n".join(f"- {item}" for item in errors), file=sys.stderr)
        return 1
    print(f"Catálogo válido: {len(document['reports'])} reporte(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
