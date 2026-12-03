# Criterios iniciales de moderación

Este documento define el proceso previsto para el catálogo. **La recepción confidencial y publicación de reportes reales permanece cerrada** hasta contar con responsables de moderación, revisión legal, aviso de privacidad y un canal privado de recepción, réplica y rectificación.

## Principios de publicación

Un registro informa sobre un reporte y sus fuentes; no constituye una declaración de culpabilidad. Debe permitir a quien lo consulta entender qué se afirma, quién lo afirma, qué documentación existe y qué sigue sin esclarecerse.

- Redactar con lenguaje neutral y atribuir cada afirmación relevante.
- Identificar correctamente a la empresa y evitar confundir homónimos, sucursales o razones sociales distintas.
- Explicar el lugar, periodo y contexto cuando estén respaldados por la fuente.
- Publicar únicamente información necesaria para el propósito del directorio.
- Separar el relato de una fuente de las conclusiones de una autoridad.
- Mantener visibles las correcciones, actualizaciones y réplicas pertinentes.
- Evitar rankings, puntuaciones de culpabilidad o llamadas al hostigamiento.

## Fuentes y respaldo

Cada registro debe enlazar fuentes públicas accesibles y pertinentes, con título y fecha de publicación. La persona revisora debe leerlas, comprobar que corresponden a la empresa y al hecho resumido, y evaluar sus límites. La existencia de una URL o de varios enlaces no verifica por sí sola una acusación.

No se publican rumores sin fuente, acusaciones anónimas sin respaldo evaluable, contenido manipulado, documentos obtenidos ilícitamente ni datos personales innecesarios. Una publicación en redes sociales puede describir lo que su autor reporta, pero no se transforma en un hecho probado por incorporarla al catálogo.

Se prioriza enlazar las fuentes frente a copiar documentos. Antes de enlazar una fuente, se revisa también si expone datos personales que harían improcedente su difusión desde el proyecto. La evidencia privada, si más adelante se admite mediante un canal adecuado, nunca se agrega al repositorio público ni a sus ramas.

## Estados de un registro

| Estado | Significado editorial |
| --- | --- |
| `reportado` | Una fuente pública atribuye un reporte; el proyecto no da sus hechos por acreditados. |
| `documentado` | Hay documentos o fuentes pertinentes revisados. No implica una determinación jurídica ni que todos los hechos estén verificados. |
| `resolucion` | Se enlaza una resolución de autoridad y se describe su contenido y alcance. |

En un registro con estado `resolucion`, el resumen debe indicar la autoridad, fecha, personas jurídicas o centros de trabajo a los que aplica, qué se resolvió y si se conoce su firmeza. No se debe presentar una denuncia, una audiencia, un acuerdo inicial o una resolución impugnable como sanción definitiva. Si la firmeza se desconoce, debe decirse.

Un cambio de estado necesita revisión editorial; no se infiere del número de reportes o fuentes.

## Flujo de revisión previsto

1. **Propuesta de fuente pública:** recibir referencias ya públicas por Issues, con advertencia visible de que son públicos y muestran la cuenta. No solicitar testimonios, acusaciones nuevas ni evidencia privada. La recepción confidencial sigue cerrada hasta habilitar un canal adecuado.
2. **Evaluación inicial:** verificar pertinencia, duplicados, identidad de la empresa y datos personales. Rechazar o pedir aclaraciones cuando el respaldo no sea suficiente.
3. **Revisión de fuentes y redacción:** preparar un resumen neutral y documentar internamente las decisiones, fuera del repositorio público si contienen información reservada.
4. **Revisión humana:** el responsable del proyecto autoriza expresamente el registro público exacto tras confirmar criterios y minimización de datos. Ningún Issue ni etiqueta constituye aprobación automática.
5. **Publicación:** incorporar solo el registro aprobado y sus fuentes públicas; asignar identificador y fechas. La comprobación automática es un control adicional de estructura.
6. **Seguimiento:** revisar nuevas fuentes, enlaces rotos, respuestas, resoluciones y solicitudes de corrección.

Antes de habilitar este flujo se deben definir responsables, tiempos de atención y mecanismos de seguimiento. Este documento no promete plazos que el proyecto todavía no puede cumplir.

## Réplica, rectificación y retiro

Las empresas y las personas afectadas podrán aportar contexto, señalar errores de identidad o solicitar correcciones mediante el canal privado pendiente de habilitación. No se exigirá publicar información personal para solicitar una revisión. Se evaluará la pertinencia y el respaldo de la solicitud, sin condicionar su atención a pagos.

La réplica pública puede añadirse al campo opcional `response` con resumen, URL pública y fecha, después de revisarla. No se deben publicar documentos privados para justificar una corrección.

Si se confirma un error, se corrige el resumen, el estado, las fuentes o la identificación, y se actualiza `updated_at`. Si no hay base para mantener el registro, se retira del catálogo. Debe explicarse la corrección sin repetir datos que deban suprimirse. Un retiro del sitio no elimina automáticamente versiones históricas de Git, bifurcaciones, cachés ni copias de terceros; consulta [privacidad](PRIVACY.md).

## Situaciones que requieren detener la publicación

Una duda sobre identidad de empresa, datos personales, legitimidad de documentos, seguridad de una persona, alcance de una resolución o derechos de redistribución impide publicar hasta resolverla. Cuando corresponda, se solicita revisión profesional antes de continuar.
