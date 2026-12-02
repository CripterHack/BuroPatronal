# Diseño de la base inicial

## Propósito y alcance

Inicializar el repositorio público Buró Patronal para ayudar a personas
trabajadoras en México a consultar reportes de prácticas laborales antes de
postularse. El usuario solicita descripción, README, GPL v2 y base para GitHub
Pages. No se incorporarán casos reales en esta etapa.

## Arquitectura elegida

Decisión de implementación: HTML, CSS y JavaScript nativos en `site/`, catálogo
JSON público y publicación mediante GitHub Actions en la rama existente
`master`. Evita dependencias y compilación. Un generador estático permitiría
plantillas, pero añade herramientas innecesarias para la base; una aplicación
con servidor requeriría alojamiento fuera de Pages. La recepción privada y la
moderación operativa quedan pendientes; no se simulan formularios de envío.

## Superficie

Página en español con presentación breve, búsqueda por empresa/palabra,
filtros por entidad y categoría, resultados y estados de catálogo vacío/error,
criterios de lectura y aviso de privacidad. Los enlaces llevan a la
documentación pública. No hay puntuaciones ni listas de culpabilidad.

Dirección visual: blanco, texto azul oscuro, acento verde oscuro, título serif,
cuerpo sans del sistema, reglas finas, sin imágenes ni iconos. Navegación y
controles semánticos, foco visible, diseño móvil y textos accesibles. La
referencia visual es auxiliar y no incorpora datos al catálogo.

## Datos y garantías técnicas

Dataset versionado con `schema_version: 1`, `reports: []`. Cada reporte futuro
requiere empresa, entidad, categoría, resumen neutral, estado editorial,
fechas y fuentes HTTPS. Réplica opcional enlazada. El validador y CI rechazan
estructuras inválidas; la veracidad y la anonimización requieren revisión humana.
La interfaz usa nodos de texto y enlaces validados, nunca HTML desde los datos.

## Límites y próximos pasos

Código GPL-2.0-only con texto oficial íntegro. Fuentes de terceros conservan
sus derechos. Documentar moderación, réplica, rectificación y privacidad antes
de publicar casos. Los Issues son solo técnicos. No se ofrece anonimato ni
asesoría legal, ni se interpretan reportes como sentencias.

## Verificación

Validar dataset, probar rechazos de registros inválidos, revisar sintaxis JS,
probar navegación y búsqueda con fixtures temporales, error de carga y ausencia
de desbordamiento móvil. Verificar Actions y Pages tras la inicialización.
