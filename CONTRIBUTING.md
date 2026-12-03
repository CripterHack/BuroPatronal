# Contribuir a Buró Patronal

Gracias por ayudar a construir una herramienta pública sobre condiciones laborales en México. En esta etapa recibimos mejoras de código, accesibilidad, documentación, funcionamiento del sitio y propuestas de fuentes ya públicas.

## Antes de abrir un Issue o una pull request

Todo lo publicado en GitHub es público y puede conservarse en el historial, correos, copias o bifurcaciones. No incluyas testimonios, nombres de personas, contactos privados, expedientes, contratos, recibos, identificaciones ni capturas de conversaciones. No abras Issues o pull requests para formular acusaciones nuevas o enviar evidencia privada.

Todavía no existe un canal privado habilitado para recibir reportes ni solicitudes que requieran identificar a una persona. Su definición es un requisito previo a la apertura del catálogo. Los Issues no sustituyen ese canal. Puedes [proponer una fuente ya pública](https://github.com/CripterHack/BuroPatronal/issues/new?template=public_source.yml); el Issue y tu cuenta serán visibles. Proponer una fuente no implica publicar un reporte ni acreditar sus hechos.

## Proponer una mejora

1. Revisa los Issues existentes para evitar duplicados.
2. Abre un reporte de error o una propuesta de mejora con información técnica y reproducible.
3. Para cambios grandes, describe primero el problema y el alcance propuesto.
4. Crea una rama y realiza un cambio acotado.
5. Ejecuta `python3 scripts/validate.py` y `python3 -m unittest discover -s tests -v`; comprueba el sitio local con `python3 -m http.server 3000 --directory site`.
6. Abre una pull request que explique el resultado y cómo lo comprobaste.

En la revisión de interfaz, verifica navegación con teclado, etiquetas de controles, contraste y uso en pantallas pequeñas. Conserva rutas relativas para que el sitio funcione bajo `/BuroPatronal/` en GitHub Pages. Evita incorporar servicios externos, rastreadores o dependencias sin explicar su necesidad.

## Cambios al catálogo

El catálogo permanece vacío mientras no se cumplan los requisitos de [la hoja de ruta](docs/ROADMAP.md). Las propuestas públicas son únicamente referencias para revisión.

Cuando se abra la publicación, cada incorporación requerirá autorización expresa del responsable del proyecto y revisión humana según [los criterios de moderación](docs/MODERATION.md). Una validación automática solo confirma estructura: no acredita los hechos, la legitimidad de una fuente, la licitud del tratamiento ni el cumplimiento de los criterios editoriales.

Se permiten fixtures completamente sintéticos en `tests/`, identificados como pruebas y sin acusaciones reales. Las demás pruebas con datos se realizan localmente. Mantén siempre los datos de prueba fuera de `site/` y del catálogo publicable. No incluyas evidencia privada, registros descartados o material pendiente de revisión en ninguna rama, commit, Issue o pull request del repositorio público.

## Trato entre participantes

Mantén una discusión respetuosa y centrada en hechos y cambios concretos. No se admiten amenazas, acoso, discriminación, publicación de datos personales ni campañas contra personas o empresas. Una réplica o corrección de buena fe se evalúa por su contenido y sus fuentes.

## Licencia de las contribuciones

Al proponer código, debes tener derecho a aportarlo bajo `GPL-2.0-only`, la licencia del proyecto. Conserva los avisos de licencia de cualquier material compatible que reutilices. No adjuntes ni copies documentos de terceros si no tienes autorización para redistribuirlos.
