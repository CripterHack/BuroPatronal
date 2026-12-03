# SPDX-License-Identifier: GPL-2.0-only
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:3000/"
SOURCE_LINK = "https://github.com/CripterHack/BuroPatronal/issues/new?template=public_source.yml"

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for width in (320, 390, 768, 1440):
            page = browser.new_page(viewport={"width": width, "height": 900})
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.goto(BASE)
            page.get_by_text("Aún no hay reportes publicados.").wait_for()
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), width
            assert page.get_by_role("link", name="Buró Patronal").count() == 1
            assert page.get_by_role("link", name="Proponer una fuente pública en GitHub").get_attribute("href") == SOURCE_LINK
            assert page.get_by_text("No son un canal anónimo", exact=False).is_visible()
            page.keyboard.press("Tab")
            assert page.evaluate("document.activeElement.textContent.trim()") == "Saltar al contenido"
            page.get_by_role("link", name="Consultar reportes").click()
            page.get_by_role("searchbox").fill("sin coincidencias")
            page.get_by_role("button", name="Limpiar filtros").click()
            assert page.get_by_role("searchbox").input_value() == ""
            assert not errors, errors
            page.close()

        page = browser.new_page(viewport={"width": 390, "height": 844})
        synthetic = {"schema_version": 1, "reports": [{
            "id": "BP-2026-0001", "company": "Entidad ficticia de prueba",
            "state": "Ciudad de México", "category": "otros",
            "summary": "Registro sintético de prueba, sin hechos reales.",
            "status": "reportado", "published_at": "2026-02-01",
            "updated_at": "2026-03-01", "sources": [{"title": "Fuente de prueba",
            "url": "https://example.org/fuente", "published_at": "2026-01-01"}]
        }]}
        page.route("**/data/reports.json", lambda route: route.fulfill(status=200, json=synthetic))
        page.goto(BASE)
        page.get_by_role("heading", name="Entidad ficticia de prueba").wait_for()
        page.get_by_role("searchbox").fill("ENTIDAD")
        assert page.get_by_role("heading", name="Entidad ficticia de prueba").is_visible()
        page.get_by_role("searchbox").fill("sin coincidencias")
        page.get_by_text("No hay resultados para estos filtros.").wait_for()
        page.get_by_role("button", name="Limpiar filtros").click()
        page.get_by_role("heading", name="Entidad ficticia de prueba").wait_for()
        assert page.get_by_role("link", name="Fuente de prueba").get_attribute("href") == "https://example.org/fuente"
        page.close()
        page = browser.new_page(java_script_enabled=False, viewport={"width": 320, "height": 800})
        page.goto(BASE)
        assert page.get_by_role("heading", name="Información laboral para decidir mejor.").is_visible()
        assert page.get_by_role("link", name="catálogo público en JSON").is_visible()
        page.close()
        browser.close()
    print("Browser checks passed.")

if __name__ == "__main__":
    main()
