# Plan de inicialización

**Objetivo:** documentación y sitio estático inicial para GitHub Pages.

**Arquitectura:** archivos nativos en `site/`, JSON versionado y Actions.
**Herramientas:** Python 3.12 para validación, JavaScript sin dependencias.
**Diseño:** [Base inicial](../specs/2026-12-02-inicializacion-design.md).

## Restricciones

Catálogo vacío; GPL-2.0-only; español; sin recepción pública de testimonios;
rutas relativas compatibles con `/BuroPatronal/`; conservar rama `master`.

## Tareas

- [x] Redactar README, criterios de contribución, moderación y privacidad.
- [x] Agregar licencia oficial, configuración de edición y avisos de alcance.
- [x] Crear esquema y validador con pruebas de entradas inválidas.
- [x] Implementar catálogo, filtros, estado vacío y error de carga.
- [x] Añadir CI y publicación Pages con permisos mínimos.
- [x] Verificar escritorio/móvil, rutas, filtros y texto no interpretado como HTML.
- [x] Revisar el conjunto e inicializar GitHub.
- [ ] Comprobar publicación: pendiente de habilitar Pages desde GitHub; la conexión rechaza los ajustes de administración con HTTP 403. Pasos en `docs/SETUP.md`.

## Foco de revisión

URLs inseguras, estados editoriales ambiguos, exposición de datos personales,
confusión entre fallo de red y cero resultados, y rutas bajo subdirectorio Pages.
Probar esas condiciones con fixtures temporales, sin publicarlos en el catálogo.
