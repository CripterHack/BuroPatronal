# Recepción privada — evaluación y piloto

**Estado:** cerrado al público. No enviar testimonios reales. No provisionar un servicio de pago sin presupuesto aprobado.

## Render (preferido por el propietario)

GlobaLeaks 5.0.101 documenta Docker linux/amd64 con datos persistentes en `/var/globaleaks`, puertos del contenedor 8080 y 8443; especificación recomendada de 1 GB RAM, 20 GB de almacenamiento y CPU dual-core. [Instalación oficial](https://docs.globaleaks.org/en/stable/setup/installation.html) · [Requisitos](https://docs.globaleaks.org/en/stable/technical/requirements.html).

Render admite Docker y discos persistentes exclusivamente en servicios de pago; un servicio gratuito reinicia y pierde archivos fuera de una base gestionada. No sustituir el almacenamiento propio de GlobaLeaks por una base arbitraria. [Discos](https://render.com/docs/disks) · [Plan gratuito](https://render.com/docs/free) · [Docker](https://render.com/docs/docker) · [Precios](https://render.com/pricing).

La oferta publicada de Render de 512 MB / USD 7 mensuales no alcanza la memoria recomendada; la opción publicada de 1 CPU / 2 GB parte de USD 25 mensuales, más disco, posibles impuestos y costos de respaldo. La CPU y la topología siguen sujetas a prueba: no afirmar compatibilidad ni costo final. Un VPS Debian/Ubuntu con almacenamiento persistente y acceso administrativo, o alojamiento especializado, es alternativa si Render no soporta correctamente el proxy/TLS, persistencia y modelo de privacidad. Vercel no se propone para este servicio persistente.

### Paso siguiente (piloto no público)
- Verificar imagen oficial estable, arquitectura y digest, licencia y actualizaciones. Ejecutar en entorno aislado con datos ficticios, sin exposición pública de configuración inicial.
- Confirmar compatibilidad de terminación TLS, rutas, cabeceras, políticas de logs/metadatos, persistencia de archivos y respaldos, recuperación tras reinicio. No abrir acceso público al asistente de instalación ni omitir controles.
- Evaluar proveedores, ubicación, retención, contrato de tratamiento, costos y límites. Confirmar workspace de Render y presupuesto antes de aprovisionar un servicio pagado.
- Configurar cuestionario mínimo y seguimiento mediante el mecanismo nativo; adjuntos desactivados. Prueba de 5–10 casos íntegramente ficticios con revisión manual. No usar API de terceros/IA sobre reportes.
- G0/G1/G2 y autorización de apertura explícita antes de recepción real.

## Campos del cuestionario propuesto

Empresa y centro/entidad (permitir desconocido), categoría, periodo aproximado, descripción factual, enlace público opcional, advertencia previa sobre datos identificables y finalidad. Consentimiento y aviso legal según revisión. No nombre, email, teléfono ni documentos requeridos. El acuse privado y la aprobación editorial son distintos. La evidencia privada no se publica y los reportes sin fuente pública revisable permanecen fuera del catálogo hasta cumplir el criterio.
