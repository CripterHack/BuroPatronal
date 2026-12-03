# Recepción privada — evaluación y piloto

**Estado:** cerrado al público. No enviar testimonios reales. Presupuesto confirmado por el propietario: USD 0. No provisionar servicios pagos, trials que se conviertan en pagos ni recursos con excedentes de facturación sin autorización nueva.

## Render (preferido por el propietario)

GlobaLeaks 5.0.101 documenta Docker linux/amd64 con datos persistentes en `/var/globaleaks`, puertos del contenedor 8080 y 8443; especificación recomendada de 1 GB RAM, 20 GB de almacenamiento y CPU dual-core. [Instalación oficial](https://docs.globaleaks.org/en/stable/setup/installation.html) · [Requisitos](https://docs.globaleaks.org/en/stable/technical/requirements.html).

Render admite Docker y discos persistentes exclusivamente en servicios de pago; un servicio gratuito reinicia y pierde archivos fuera de una base gestionada. No sustituir el almacenamiento propio de GlobaLeaks por una base arbitraria. [Discos](https://render.com/docs/disks) · [Plan gratuito](https://render.com/docs/free) · [Docker](https://render.com/docs/docker) · [Precios](https://render.com/pricing).

La oferta publicada de Render de 512 MB / USD 7 mensuales no alcanza la memoria recomendada; la opción publicada de 1 CPU / 2 GB parte de USD 25 mensuales, más disco, posibles impuestos y costos de respaldo. La CPU y la topología siguen sujetas a prueba: no afirmar compatibilidad ni costo final. Un VPS Debian/Ubuntu con almacenamiento persistente y acceso administrativo, o alojamiento especializado, es alternativa si Render no soporta correctamente el proxy/TLS, persistencia y modelo de privacidad. Vercel no se propone para este servicio persistente.

### Paso siguiente (piloto no público)
- Verificar imagen oficial estable, arquitectura y digest, licencia y actualizaciones. Ejecutar en entorno aislado con datos ficticios, sin exposición pública de configuración inicial.
- Confirmar compatibilidad de terminación TLS, rutas, cabeceras, políticas de logs/metadatos, persistencia de archivos y respaldos, recuperación tras reinicio. No abrir acceso público al asistente de instalación ni omitir controles.
- Evaluar proveedores, ubicación, retención, contrato de tratamiento, costos y límites. Workspace Render autorizado para opciones gratuitas únicamente; no aprovisionar un servicio pagado.
- Configurar cuestionario mínimo y seguimiento mediante el mecanismo nativo; adjuntos desactivados. Prueba de 5–10 casos íntegramente ficticios con revisión manual. No usar API de terceros/IA sobre reportes.
- G0/G1/G2 y autorización de apertura explícita antes de recepción real.

## Ruta gratuita revisada (2026-12-03)

| Alternativa | Persistencia / restricciones | Aptitud |
| --- | --- | --- |
| Render Free | Sin disco persistente, reinicio/pausa; no almacenar expedientes o claves reales | Solo prueba efímera, no canal real |
| Oracle Cloud Always Free | Hasta 200 GB de bloques compartidos; AMD micro 1 GB pero CPU fraccionada; A1 ARM con más recursos, compatibilidad de instalación por confirmar; instancias inactivas pueden ser reclamadas | Primera alternativa de evaluación gratuita, si hay cuenta/cupo y configuración sin cargos; no prometer disponibilidad |
| Google Cloud Free Tier | e2-micro en regiones elegibles, 30 GB-mes disco estándar y 1 GB/mes salida; cargos potenciales fuera de cuota | Alternativa condicionada a límites, red, región y costo efectivo USD 0 |
| Vercel Functions | Ejecución limitada y filesystem temporal | No apto para daemon y estado persistente de GlobaLeaks |
| Servidor donado/propio separado | Capacidad/administración y costo de electricidad/conectividad no confirmados | Considerar donación de infraestructura y respaldo seguro, no exponer PC personal |
| Servicio gestionado o apoyo externo | Requiere convenio, evaluación de tratamiento de datos, costo real USD 0 | Preferible si un aliado se compromete a persistencia y operación; no contactar sin autorización |

Fuentes primarias: [Oracle Always Free](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm), [Google Free Tier](https://docs.cloud.google.com/free/docs/free-cloud-features), [Vercel runtimes](https://vercel.com/docs/functions/runtimes). No se ha confirmado cuenta ni cuota/conectividad; no abrir nuevas cuentas por cuenta del propietario ni introducir pago.

**Apoyo externo:** [Digital Whistleblowing Fund](https://whistleblowing.fund/apply/) anuncia hasta EUR 3,000 y soporte, pero exige organización pequeña sin fines de lucro basada en Europa y respaldo de red; Buró Patronal en México no acredita elegibilidad. Buscar aliados locales de derechos laborales/digitales y hospedaje donado sin compartir expedientes ni datos sensibles; cualquier acercamiento requiere aprobación.

**Almacenamiento:** no sustituir una ruta de archivos persistente por objetos, base externa o sincronización periódica improvisada. Solo evaluar almacenamiento gratuito externo como respaldo cifrado independiente cuando proveedor, retención, restauración real y ausencia de cargos hayan sido verificados. Un respaldo no reemplaza disco vivo; la pérdida de estado o claves haría inaceptable la recepción. Mientras no haya opción gratuita verificada, avanzar con pruebas sintéticas aisladas, no anunciar canal activo.

## Campos del cuestionario propuesto

Empresa y centro/entidad (permitir desconocido), categoría, periodo aproximado, descripción factual, enlace público opcional, advertencia previa sobre datos identificables y finalidad. Consentimiento y aviso legal según revisión. No nombre, email, teléfono ni documentos requeridos. El acuse privado y la aprobación editorial son distintos. La evidencia privada no se publica y los reportes sin fuente pública revisable permanecen fuera del catálogo hasta cumplir el criterio.
