# SPDX-License-Identifier: GPL-2.0-only
"""Synthetic fixtures only: no company or allegation from the real world."""

from copy import deepcopy
import importlib.util
from pathlib import Path
import unittest


spec = importlib.util.spec_from_file_location("validate", Path(__file__).resolve().parents[1] / "scripts/validate.py")
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


def catalog():
    return {
        "schema_version": 1,
        "reports": [{
            "id": "BP-2026-0001",
            "company": "Entidad ficticia de prueba",
            "state": "Ciudad de México",
            "category": "otros",
            "summary": "Registro sintético para probar la estructura; no describe hechos reales.",
            "status": "reportado",
            "published_at": "2026-02-01",
            "updated_at": "2026-03-01",
            "sources": [{"title": "Fuente de prueba", "url": "https://example.org/fuente", "published_at": "2026-01-01"}],
            "response": {"summary": "Respuesta de prueba", "url": "https://example.org/respuesta", "published_at": "2026-02-20"},
        }],
    }


class CatalogValidationTests(unittest.TestCase):
    def test_empty_catalog_and_complete_report_are_valid(self):
        self.assertEqual(validator.validate_document({"schema_version": 1, "reports": []}), [])
        self.assertEqual(validator.validate_document(catalog()), [])

    def test_optional_response_can_be_omitted(self):
        data = catalog()
        del data["reports"][0]["response"]
        self.assertEqual(validator.validate_document(data), [])

    def test_rejects_non_integer_schema_version(self):
        for value in (True, "1", 1.0, 2, None):
            with self.subTest(value=value):
                data = catalog()
                data["schema_version"] = value
                self.assertTrue(validator.validate_document(data))

    def test_rejects_duplicate_ids(self):
        data = catalog()
        data["reports"].append(deepcopy(data["reports"][0]))
        self.assertTrue(any("duplicado" in error for error in validator.validate_document(data)))

    def test_rejects_unsafe_urls_in_sources_and_responses(self):
        urls = ("http://example.org", "javascript:alert(1)", "//example.org", "https://user:secret@example.org", "https://example.org/has space", "https://example.org:99999", "https://example.org\\@evil.org", "https://example.org/\n", "https://")
        for url in urls:
            for target in ("source", "response"):
                with self.subTest(url=url, target=target):
                    data = catalog()
                    report = data["reports"][0]
                    publication = report["sources"][0] if target == "source" else report["response"]
                    publication["url"] = url
                    self.assertTrue(validator.validate_document(data))

    def test_rejects_invalid_fields_and_dates(self):
        fields = {"id": "wrong-id", "state": "No existe", "category": "unknown", "status": "verificado", "company": " \n", "summary": None, "published_at": "2026-02-30", "updated_at": "20260301", "sources": []}
        for key, value in fields.items():
            with self.subTest(key=key):
                data = catalog()
                data["reports"][0][key] = value
                self.assertTrue(validator.validate_document(data))

    def test_rejects_reverse_chronology(self):
        for field in ("report", "source", "response"):
            with self.subTest(field=field):
                data = catalog()
                report = data["reports"][0]
                if field == "report":
                    report["updated_at"] = "2026-01-01"
                elif field == "source":
                    report["sources"][0]["published_at"] = "2026-04-01"
                else:
                    report["response"]["published_at"] = "2026-04-01"
                self.assertTrue(validator.validate_document(data))

    def test_rejects_missing_and_unexpected_properties_at_each_level(self):
        for level in ("catalog", "report", "source", "response"):
            for mutation in ("missing", "extra"):
                with self.subTest(level=level, mutation=mutation):
                    data = catalog()
                    report = data["reports"][0]
                    target = {"catalog": data, "report": report, "source": report["sources"][0], "response": report["response"]}[level]
                    if mutation == "missing":
                        del target[next(iter(target))]
                    else:
                        target["private_email"] = "must not be published"
                    self.assertTrue(validator.validate_document(data))

    def test_rejects_invalid_container_types_without_crashing(self):
        for document in (None, [], True, {"schema_version": 1, "reports": {}}, {"schema_version": 1, "reports": [None]}):
            with self.subTest(document=document):
                self.assertTrue(validator.validate_document(document))


if __name__ == "__main__":
    unittest.main()
