# BP-010 / BP-020 — Recepción privada, moderación y madurez
Fecha: 2026-12-03 · Estado: propuesta para revisión; NO autoriza abrir recepción real.

## Objetivo y decisión de arquitectura

Buró Patronal es un directorio independiente de información documentada sobre prácticas laborales en México. No es autoridad, bolsa de empleo, tribunal, registro oficial ni asesoría jurídica. La base pública de GitHub Pages (HTML/CSS/JS y JSON) seguirá siendo simple e independiente. No se incorporará un flujo de envío directamente al repositorio público.

**ADR-001 (propuesta):** evaluar primero GlobaLeaks autohospedado, software especializado de recepción de información confidencial, en un servicio privado separado y de mínimo privilegio. Permite cuestionario, comunicación de seguimiento mediante recibo sin exigir cuenta personal y controles para quienes revisan. Software sin costo de licencia no equivale a alojamiento, mantenimiento o seguridad sin costo. Verificar versión estable, licencia y atribución, soporte operativo, región/proveedores y requisitos reales antes de elegir alojamiento. El proyecto público no necesita acceder a ese sistema ni importar su base de datos. No se personalizará el motor criptográfico ni se implementará un sustituto casero de autenticación o cifrado.

### Alternativas evaluadas

| Opción | Ventaja | Riesgo y costo operativo | Decisión |
| --- | --- | --- | --- |
| GlobaLeaks separado, autohospedado | Modelo especializado, código abierto y portabilidad, seguimiento privado | Requiere servidor, actualizaciones, administración, respaldos probados, evaluación jurídica y de privacidad | Preferida para piloto privado; no abrir sin responsables y operación acreditados |
| GlobaLeaks gestionado por proveedor evaluado | Menor mantenimiento propio | Costos, contrato, jurisdicción, subprocesadores y dependencia; verificar opciones reales | Alternativa si no hay capacidad operativa propia |
| Formulario propio + API + Supabase/Neon o Cloudflare Workers/D1 | Bajo costo inicial y control de UX | Mucho trabajo para confidencialidad, identidad, permisos, historial, borrado, soporte y retención; cuotas y registros de terceros | Solo prototipo sintético; no primera opción para denuncias sensibles |
| Google Forms, correo, WhatsApp, Issues de GitHub | Fácil de desplegar | Identificadores/metadatos, registros y notificaciones; no garantiza privacidad; Git perdura | No aptos para recepción confidencial |

Fuentes técnicas consultadas el 3 de diciembre de 2026: [GlobaLeaks introducción](https://docs.globaleaks.org/en/stable/getting-started/introduction.html), [funcionalidades](https://docs.globaleaks.org/en/stable/technical/features.html), [FAQ/licencia](https://globaleaks.org/faqs/), [precios Supabase](https://supabase.com/pricing), [D1 cuotas](https://developers.cloudflare.com/d1/platform/pricing/). No se asume disponibilidad ni cumplimiento legal de ningún proveedor.

## BP-010: experiencia de recepción

- Separar claramente «Enviar reporte privado», «Consultar el catálogo» y «Solicitar réplica/rectificación».
- El formulario explica antes de escribir: propósito, quién revisa, qué se puede publicar, límites de confidencialidad, conservación, derechos y medios oficiales; no promete anonimato absoluto ni ausencia de registros de infraestructura.
- No exigir nombre, correo, teléfono, cuenta ni identificadores personales. Campos mínimos: razón social/nombre comercial y centro o entidad, categoría, periodo aproximado, relato factual, URL pública opcional, aclaración sobre fuentes (sin nombres de trabajadores o testigos). El usuario puede indicar que desconoce detalles.
- Primera versión sin adjuntos; indicar que no debe enviar documentos identificativos, expedientes, imágenes o datos de terceros. No pedir contraseñas, CURP, RFC personal, nómina, datos médicos o financieros. Adjuntos solo en una fase posterior tras revisión especializada de riesgos y tratamiento.
- Acuse privado mediante recibo de la plataforma, acceso a seguimiento y solicitudes de aclaración/retirada. No revelar el recibo a terceros ni publicarlo. Sin correo obligatorio ni notificaciones con contenido del reporte. Aclarar que la pérdida del recibo puede impedir recuperar el seguimiento, según plataforma.
- La autorización para tratar un reporte con fines de revisión y la aprobación editorial para publicar un resumen son actos distintos: no implican publicar material privado. Mostrar consentimiento/aviso aplicable según asesoría jurídica; la persona puede solicitar corrección o retirar su propuesta. Cuando proceda, acordar con ella el texto y los límites de difusión vía seguimiento. Ninguna autorización del remitente sustituye la revisión humana ni legitima compartir datos de terceros.
- El canal de réplica/rectificación es igualmente privado y no exige exponer datos en público. No decidir si una empresa merece respuesta por pago, notoriedad o puntuación.

## BP-020: revisión y publicación

Estados privados: recibido → clasificación → requiere aclaración / descartado / en revisión → preparado → aprobado → publicado; rectificación/retiro y cierre son transiciones explícitas. Los estados privados no equivalen a `reportado`, `documentado` o `resolucion` del catálogo. Ningún envío se publica automáticamente.

1. Persona moderadora verifica alcance, identidad de la empresa, duplicados, posibles datos de terceros, pertinencia y suficiencia de respaldo. Si es inseguro o insuficiente, mantener privado/rechazar; no atribuir acusación pública.
2. Revisión editorial: corroborar fuentes públicas e identidad; redactar resumen neutral, diferenciar relato, documentación y resolución. Una denuncia anónima con evidencia exclusivamente privada no cumple la regla actual de fuente pública mínima y no se publica.
3. Revisión jurídica especializada cuando corresponda: riesgo de daño, identificación de personas, tratamiento de datos, controversias, firmeza de resoluciones y responsabilidad editorial. Sobre fuentes, no publicar documentos ni enlaces con datos personales innecesarios.
4. Aprobación explícita del registro sanitizado exacto por persona responsable; preferir segunda revisión independiente para casos sensibles/conflictos de interés. Si solo hay una persona, no simular dos firmas: diferir casos que requieran segunda revisión.
5. Exportación manual asistida del resumen público conforme al esquema v1, nunca de la base privada. Verificar que no incluya recibo, relato bruto, nombres personales, contacto, ubicaciones precisas, identificadores ni notas internas. ID público independiente. PR y CI validan datos y estructura; publicar solo después de aprobación humana del contenido final. El historial público de Git no puede garantizar borrado. Mantener trazabilidad privada de decisión sin incluir material reservado en Git.
6. Revisar réplica, corrección, enlaces rotos y solicitudes de retiro. No enviar comunicaciones externas automáticamente; revisión de destinatario, texto y autorización antes del envío.

## Seguridad, datos, operación y límites de autonomía

- Separación de infraestructura, redes y permisos: únicamente personal autorizado con MFA, mínimo privilegio, cuentas individuales, actualizaciones y revisión periódica de accesos. Los reportes no entran a GitHub, Actions, analítica, herramientas generativas, alertas de chat, telemetría, almacenamiento público ni dashboards externos.
- Privacidad por defecto: minimizar metadatos; revisar políticas y registros del servicio de alojamiento, tránsito, retención, backups y terceros. Evaluar cómo afectan a personas con contextos de trabajo sensibles. No afirmar que TLS, anonimización o software por sí solos garantizan anonimato.
- Conservación propuesta para revisión jurídica: borradores no enviados no se almacenan de forma persistente si plataforma lo permite; descartados 30 días desde cierre; pendientes revisión a 90 días; materiales de publicados hasta 180 días desde cierre si no hay razón justificada. Definir procedimiento de retención extraordinaria, eliminación de copias/backups según ciclo verificable, derechos y respuesta a incidentes. Son máximos propuestos, no política adoptada ni obligación legal.
- Prueba de respaldo/restauración con material ficticio antes de abrir; copia independiente, cifrada, control de acceso, recuperación verificada. Registros operativos agregados sin relato ni identidad.
- Capacidad: cola limitada según horas disponibles; piloto con 5–10 reportes sintéticos, luego cupo real controlado solo tras abrir gates. Si se excede capacidad/cuota o hay incidente, cerrar recepción de forma explícita sin perder reportes ya aceptados; mantener consulta estática vigente. No fallback a formularios públicos, no automatizar decisión editorial.
- Automatización permitida: CI, esquema, disponibilidad sin contenido privado, recordatorios por conteos agregados, verificación de enlaces públicos apropiados, revisión de fechas, borradores de tareas técnicas, backups verificados. No scraping indiscriminado, acusaciones generadas por IA, publicación sin autorización, inferencias de culpabilidad ni acceso de modelos a testimonios.
- Costos propuestos: establecer presupuesto mensual antes de contratar, probar uso/capacidad, alertar al 50/80/100% (umbrales internos propuestos), no contratar ni exponer nada real hasta aprobar. Alojamiento y dominios concretos requieren cotización actual y elección responsable.

## BP-030: marca y accesibilidad

Consolidar «Buró Patronal» como marca cívica independiente, seria y neutral. Evitar escudos institucionales, sellos de gobierno/certificación, semáforos de culpabilidad, estrellas, listas de peores empleadores y estética de denuncia sensacionalista. Proponer tagline: «Información laboral con fuentes y contexto». Mantener dirección inicial blanco, tipografía editorial serif de títulos y sans de controles, verde oscuro, contraste explícito y limitada paleta. Definir logo tipográfico + isotipo abstracto de archivo/documento verificado (no representar como veredicto), variantes SVG monocromas, favicon y OG; usar fuentes locales o de sistema con licencia comprobada. Identidad visual consistente en portada, búsqueda, fichas, estados, metodología, réplica y avisos. Accesibilidad objetivo WCAG 2.2 AA, con pruebas de contraste, navegación teclado, foco, lectores de pantalla manuales y diseño 320/390/768/1440 px; no afirmar certificación. Modo de impresión de ficha, fecha y fuentes claras, indicación de corrección no punitiva.

## Puertas de aceptación (bloqueantes)

G0: responsable del tratamiento y moderación nombrados, revisión profesional laboral/privacidad/publicación de información, aviso específico y contacto efectivo; revisar marco vigente y autoridad competente. [LFPDPPP vigente](https://www.diputados.gob.mx/LeyesBiblio/pdf/LFPDPPP.pdf), [LFT](https://www.diputados.gob.mx/LeyesBiblio/pdf/LFT.pdf). No es asesoría jurídica.
G1: prueba de plataforma y proveedores con datos sintéticos, exposición y registros evaluados, acceso/revocación/MFA y restauración verificados, retención aprobada, plan de respuesta a exposición.
G2: flujo recibo→aclaración→aprobación/rechazo→exportación con casos íntegramente ficticios; validación rechaza contenidos no aptos y no publica por defecto.
G3: interfaz accesible y marca consistente; sitio no muestra botón de recepción activa mientras G0–G2 estén abiertas; enlaces oficiales verificables: [PROFEDET](https://www.gob.mx/profedet), [SIQAL/STPS](https://siqal.stps.gob.mx/) (orientación; confirmar competencia federal/local y plazos con especialista).
G4: autorización explícita de apertura por el responsable; primera publicación manual aprobada, nunca ejemplo real; seguimiento de corrección/réplica probado. No confundir autorización a desarrollar con autorización de recibir datos.
G5: operación estable, capacidad y costos medidos, revisiones periódicas, pruebas de recuperación, informe agregado sin identificar personas. 
