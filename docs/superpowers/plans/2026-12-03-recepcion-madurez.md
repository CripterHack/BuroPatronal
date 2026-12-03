# Buró Patronal — Plan de implementación por especificaciones

> Para agentes de desarrollo: ejecutar cada tarea por separado con superpowers:executing-plans y revisiones independientes. Cada tarea requiere prueba, evidencia, commit y PR. Los pasos usan casillas para seguimiento.

**Objetivo:** madurar el directorio público y preparar recepción confidencial con aprobación humana, preservando independencia operativa y trazabilidad.

**Arquitectura:** mantener GitHub Pages y JSON público; separar el canal de recepción en un servicio especializado, inicialmente GlobaLeaks en entorno de prueba. El único vínculo entre ambos es un registro público sanitizado y aprobado.

**Stack:** HTML/CSS/JS sin framework en el sitio; Python 3 y GitHub Actions para validación; plataforma de recepción open source en infraestructura separada (por validar). No activar canales, bases o servicios de producción desde este plan.

**Spec:** [BP-010–030](../specs/2026-12-03-recepcion-madurez-design.md).

## Restricciones globales y método

- No datos reales, no activación de recepción, no adjuntos, no secreto en Git/CI, no expediente privado en herramientas generativas.
- No automatizar aprobación/subir acusaciones; aprobación humana y condiciones G0–G5 de la spec.
- Registro público conserva esquema v1 salvo migración explícita y compatible; fuentes públicas obligatorias.
- TDD para cambios, pruebas sintéticas fuera de site/, revisión de contratos, lint/sintaxis, accesibilidad, revisión de diffs, PR, CI y prueba posterior.
- No cambios de hosting, contratación, configuración de cuentas, difusión de material ni contacto externo sin autorización explícita.
- Cada tarea: ID, spec, criterios de aceptación, dependencias, estado, evidencia, riesgos no resueltos. Actualizar ROADMAP / CHANGELOG al cerrar; evitar tickets duplicados.

## Fase 0 · Consolida la base (BP-001; 1–2 sesiones)
Dependencias: ninguna. Automatizable.
- [ ] Inventariar estado de master, Actions, esquema y documentación; registrar versión/commit.
- [ ] Crear `docs/DECISIONS.md`, `docs/ACCEPTANCE.md`, `CHANGELOG.md` (sin repetir ROADMAP); vincular specs y gates.
- [ ] Añadir pruebas sintéticas de validación de campos, duplicados, fechas, vínculos y catálogo vacío. Mantener catálogo vacío.
- [ ] Revisar estructura y copy del sitio, navegación, WCAG y carga/error con Chromium; documentar baseline 320/390/768/1440.
- [ ] Verificar CI y Pages con `python3 scripts/validate.py && python3 -m unittest discover -s tests -v && node --check site/assets/app.js`. No publicar si falla.

## Fase 1 · Gobernanza y evaluación de recepción (BP-010; 1–2 semanas, depende de revisión humana)
- [ ] Crear `docs/RECEPCION.md` con cuestionario, seguimiento, advertencias y separación de finalidades; `docs/OPERACION-PRIVADA.md` con roles, capacidad, retención propuesta, respuesta a incidentes, acceso/backup, criterios de cierre.
- [ ] Prototipo sintético de cuestionario y flujo en una instancia separada no publicada ni accesible al público. Comparar GlobaLeaks vs proveedor gestionado; documentar versiones, licencia, datos procesados, límites y costo real. No almacenar datos reales.
- [ ] Ensayo de caso ficticio de principio a fin; documentar qué campos son necesarios y cuál es la información que no se solicita.
- [ ] Definir responsables, asesoría laboral y de datos, finalidades, contacto real, aviso de privacidad y procedimiento de derechos; aprobar G0.
- [ ] Evaluar disponibilidad, acceso individual/MFA, retención, gestión de incidentes y recuperación con datos ficticios; aprobar G1. No habilitar el canal sin ambos gates.

## Fase 2 · Moderación y exportación (BP-020; 1–2 semanas)
Dependencias: especificación del canal; puede desarrollarse en local con fixtures mientras G0/G1 esperan.
- [ ] Crear `docs/EDITORIAL-WORKFLOW.md` con matriz estados/rol/acción/revisión, criterios de identificación empresarial y decisión de publicación; plantillas de rechazo, aclaración y rectificación neutrales.
- [ ] Crear `tests/fixtures/synthetic-public-candidate.json` (empresa inequívocamente ficticia y URLs reservadas de ejemplo, exclusivamente local/CI); crear tests de contrato `tests/test_public_candidate.py` que prueben campos permitidos, ausencia de datos privados y rechazo de estados no aprobados.
- [ ] Crear `scripts/validate_public_candidate.py`: entrada un único JSON público preparado manualmente, validador del esquema existente y verificación de fechas/IDs; errores sin incluir contenido privado. No importar base de datos ni automatizar escritura en catálogo. No interpretar validador como aprobación.
- [ ] Ensayar dos trayectorias: fuente insuficiente (rechazo, cero cambios al catálogo) y fuente ficticia con respaldo de fixture (aprobación simulada, validación en directorio temporal). Ensayar rectificación/retirada, conflicto de identidad y ausencia de segunda revisión requerida.
- [ ] Actualizar MODERATION.md y PRIVACY.md para distinguir etapas, manteniendo recepción cerrada; aprobar G2 con responsables y evidencia.
- [ ] Definir PR manual: solo JSON público, aprobación del texto exacto por responsable, CI verde y autorización explícita. Ningún bot puede aceptar/publish automáticamente.

## Fase 3 · Branding, UX y presencia pública (BP-030; 1–2 semanas)
Paralelizable con fases 1–2 y publicable sin abrir recepción.
- [ ] Añadir `docs/BRAND.md` con personalidad, tono, posicionamiento, tipografía, tokens de paleta, contraste, sistema de estados, logo/isotipo, usos y prohibiciones; opciones de identidad y revisión visual.
- [ ] Crear SVG locales en `site/assets/brand/`, icono, avatar y OG aprobados, sin imágenes de empresas/testimonios ni insignias institucionales.
- [ ] Aplicar tokens a `site/assets/styles.css`, estructura/metadata en `site/index.html`, consistencia en `site/404.html`, y estados accesibles en `site/assets/app.js`. Conservar filtros/estado vacío, no simular datos reales ni botón de denuncia funcional.
- [ ] Ficha de reporte: identidad empresarial, periodo respaldado, etiqueta editorial no punitiva, fecha, fuentes, réplica/corrección. Diseñar estado vacío y metodología. Probar con datos temporales fuera de site/.
- [ ] Comprobar teclado, lectores de pantalla manualmente, contraste, zoom 200%, anchos, errores y metadatos; capturas antes/después. Aprobar G3 antes de publicar cambios visuales.

## Fase 4 · Piloto controlado y apertura (BP-040; depende de G0–G3)
- [ ] Validación end-to-end con 5–10 casos ficticios; probar confirmación de recibo y recuperación, caída/cuota, cierre, revisión y rollback; informe de riesgos residuales.
- [ ] Aprobar aviso definitivo y responsable, capacidad semanal, calendario de revisión, plan de incidentes y criterios de pausa/abandono. Confirmar costo y autorización del servicio real.
- [ ] Autorizar G4 explícitamente. Habilitar con cupo inicial acorde a horas disponibles y sin adjuntos. Revisar primero cada caso; si no hay fuente pública o riesgo irresuelto, no publicar.
- [ ] Primer registro real solo tras aprobación expresa del responsable y revisión jurídica cuando corresponda. Verificar datos, copy neutral y derecho a réplica antes de publicación. No comprometer plazos de autoridades ni prometer representación legal.

## Fase 5 · Resiliencia y autonomía (BP-050; continuo tras piloto)
- [ ] Métricas agregadas: recibidos, pendientes, antigüedad de cola, porcentaje de aclaraciones, tiempo de respuesta y correcciones; ninguna identidad o detalle sensible. Umbrales propuestos de alerta de capacidad y presupuesto; no prometer disponibilidad absoluta.
- [ ] Automatizar comprobaciones programadas de enlaces públicos autorizados y vigencia de registros; los hallazgos abren tarea editorial, nunca cambian estado por sí solos. Sin scraping masivo ni publicación de acusaciones generadas.
- [ ] Revisiones periódicas de dependencias, licencias, permisos, accesibilidad y restauración de respaldos; simulacro de cierre de recepción y corrección/retiro; no colocar logs o backups en el repo.
- [ ] Definir mantenimiento compartido, guías de incorporación y sucesión; considerar colaboración con organizaciones de derechos laborales solo tras autorización.
- [ ] Aprobar G5 al demostrar capacidad, costos y recuperación; revisar trimestralmente objetivos y riesgos. No medir éxito por número de empresas denunciadas; medir información utilizable, precisión, respuesta, correcciones y protección.

## Fase 6 · Crecimiento responsable (BP-060; solo después de estabilidad)
- [ ] Evaluar buscador, filtros y fichas por entidad, reportes documentados, resoluciones y fuentes; accesibilidad, impresión y vínculos con información oficial.
- [ ] Evaluar colaboración con Tecuiyo mediante enlaces y recursos laborales oficiales, sin compartir bases privadas ni fusionar identidades; conservar independencia de ambos proyectos.
- [ ] Evaluar fuentes oficiales y Open Data con términos de uso, procedencia y revisión jurídica/editorial; incorporar solo información pertinente basada en fuentes, no clasificaciones automáticas.
- [ ] Política de gobernanza pública, sostenibilidad y donaciones sin influencia editorial ni venta de datos. No aceptar patrocinio condicionado a ocultar contenidos.

## Riesgos que deben probarse por fase

- Caso sin respaldo, empresa homónima, información desactualizada o alegación discutida: no publicar hasta aclarar.
- Petición de retiro y corrección, duplicado, caso con datos de terceros: preservar privacidad y no prometer borrado de Git.
- Interrupción del canal, cuota o indisponibilidad: informar fallo sin ofrecer canal público alternativo; consulta estática sigue operativa.
- Moderador sin acceso, conflicto de interés, pérdida de recibo: rutas y límites explícitos; nunca sustituir aprobación por automatización.
- Navegación móvil, sin JS, teclado/foco y alto zoom: el catálogo y la metodología deben seguir siendo comprensibles.

Tiempos son estimaciones de esfuerzo; la apertura no tiene fecha hasta cerrar los gates. Todas las tareas están pendientes salvo la base ya acreditada en docs/VERIFICATION.md.
