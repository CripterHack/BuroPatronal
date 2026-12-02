# Verificación de la base inicial

Comprobaciones realizadas el 2 de diciembre de 2026 antes de la publicación:

- `python3 scripts/validate.py`: catálogo válido y vacío.
- `python3 -m unittest discover -s tests -v`: nueve pruebas aprobadas.
- `node --check site/assets/app.js`: sintaxis válida.
- Revisión independiente de código, documentación, licencia y workflows.
- Prueba de navegador con Chromium/Playwright: escritorio 1488 × 1056 y móvil
  390 × 844, sin desbordamiento horizontal. El navegador compartido no pudo
  iniciar por un error de su entorno; se utilizó automatización local.
- Búsqueda con acentos, filtros por estado/categoría, reinicio, cero resultados,
  renderizado de fuentes/réplica, carga fallida y alternativa sin JavaScript.
- Prueba de la ruta de proyecto `/BuroPatronal/` mediante montaje de las mismas
  respuestas HTTP bajo ese prefijo, sin cambiar las URLs del navegador.
- Fixture temporal interceptado en el navegador, fuera del catálogo: el texto
  con etiquetas no se interpreta como HTML y una URL `javascript:` no se
  convierte en enlace navegable.

## Revisión visual

Se compararon la referencia generada y las capturas del sitio mediante
inspección de imágenes. Se conservaron fondo blanco, acento verde oscuro,
título serif, tipografía de controles sans, estructura con reglas finas y
orden de secciones. La vista móvil apila controles y columnas sin recortar
contenido. No hay imágenes decorativas que descargar ni fuentes externas.

| Punto revisado | Resultado y decisión |
| --- | --- |
| Copia de cabecera y presentación | Se mantienen marca, navegación, título, párrafo y dos enlaces de la referencia. |
| Paleta y contenedores | Blanco, texto oscuro, verde y banda gris; sin tarjetas añadidas. |
| Tipografía | Título serif, texto y controles sans del sistema; métricas ajustadas a fuentes disponibles. |
| Directorio | Etiquetas explícitas, filtros operativos, mensaje vacío separado del error. |
| Continuación y móvil | Criterios en tres columnas en escritorio y una en móvil; foco visible y enlaces accesibles. |
| Desviaciones intencionales | URL real del repositorio en vez de la URL inventada en la referencia; enlace a metodología; alcance/firmeza de resoluciones y carácter independiente en el pie. |

Los ajustes de copia aportan precisión al proyecto. No se usa una imagen como
interfaz y no se publican fixtures en `site/`. Esta revisión no constituye una
auditoría legal, una verificación de testimonios ni una certificación completa
de accesibilidad. La verificación estructural deberá seguir ejecutándose en CI.
