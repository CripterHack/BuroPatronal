# Buró Patronal

Directorio público y comunitario de reportes sobre presuntos abusos laborales e incumplimientos de la Ley Federal del Trabajo en México. Busca ayudar a las personas a consultar antecedentes y tomar decisiones informadas antes de postularse o aceptar un empleo.

**Estado del proyecto:** base inicial en desarrollo. El catálogo comienza vacío; todavía no se reciben ni publican denuncias. Antes de incorporar reportes reales deben estar listos el proceso de moderación, la revisión legal y un canal privado de recepción y rectificación.

## Propósito y alcance

- Facilitar la consulta de información pública, con fuentes y contexto.
- Distinguir un reporte, su respaldo documental y una resolución de autoridad.
- Mantener un procedimiento de revisión, actualización y derecho de réplica.
- Construir una herramienta abierta, accesible y fácil de mantener.

Un reporte no equivale a una sentencia ni acredita por sí solo una infracción. La ausencia de reportes tampoco garantiza las condiciones laborales de una empresa. Buró Patronal es una iniciativa independiente: no es una autoridad, un registro oficial ni un servicio de asesoría jurídica.

## Base técnica

El sitio utiliza HTML, CSS y JavaScript, sin dependencias de ejecución ni servidor de aplicación. El catálogo público se carga desde JSON y la publicación está preparada para GitHub Pages. Esta primera versión no incorpora cuentas, recepción de testimonios ni almacenamiento privado.

```text
site/                     Sitio estático publicable
  data/reports.json       Catálogo público; comienza vacío
  data/reports.schema.json Estructura de los datos
scripts/validate.py       Validación del catálogo antes de publicar
docs/                     Moderación, privacidad y siguientes pasos
.github/workflows/        Comprobaciones y publicación en GitHub Pages
```

### Desarrollo local

Requisito: Python 3. Desde la raíz del repositorio:

```sh
python3 -m http.server 3000 --directory site
```

Abre <http://localhost:3000>. Es necesario servir los archivos por HTTP para que el navegador pueda cargar el catálogo JSON.

Para comprobar los datos:

```sh
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

### Publicación con GitHub Pages

1. En el repositorio, abre **Settings → Pages**.
2. En **Build and deployment → Source**, selecciona **GitHub Actions** si aún no está configurado.
3. Si habilitaste Pages después del commit inicial, abre **Actions → Publicar en GitHub Pages → Run workflow**, selecciona `master` y ejecútalo. Los siguientes cambios en `master` publicarán automáticamente.
4. Usa la URL que muestre GitHub en Pages o en la ejecución del workflow.

La dirección prevista para este repositorio es <https://cripterhack.github.io/BuroPatronal/>. Esa dirección depende de que Pages esté habilitado y el despliegue termine correctamente. Solo se publica el contenido de `site/`; los archivos del resto del repositorio siguen siendo públicos en GitHub.

Consulta [la configuración inicial de GitHub](docs/SETUP.md) para copiar la descripción del repositorio y completar la activación de Pages.

## Catálogo público

`site/data/reports.json` contiene `schema_version: 1` y la lista `reports`. Consulta [el esquema](site/data/reports.schema.json) para conocer los campos y restricciones completos.

| Campo | Contenido |
| --- | --- |
| `id` | Identificador estable del reporte. |
| `company` | Nombre de la empresa, desambiguado durante la revisión. |
| `state` | Entidad federativa a la que se refiere el reporte. |
| `category` | `salarios`, `jornada`, `prestaciones`, `discriminacion`, `seguridad`, `contratacion` u `otros`. |
| `summary` | Resumen neutral con atribución, contexto y límites de la información. |
| `status` | `reportado`, `documentado` o `resolucion`. |
| `published_at`, `updated_at` | Fechas de publicación y última actualización. |
| `sources` | Fuentes públicas: título, URL y fecha de publicación. |
| `response` | Réplica pública opcional: resumen, URL y fecha de publicación. |

Los estados describen el respaldo disponible, no una calificación de la empresa:

- **Reportado:** existe un reporte atribuido a una fuente pública; sus hechos no se dan por acreditados.
- **Documentado:** se incorporaron fuentes y documentos pertinentes. Esto no supone verificación jurídica de los hechos ni una resolución de autoridad.
- **Resolución:** se enlaza una resolución de autoridad. El resumen debe precisar qué decidió, a quién se refiere, su fecha, su alcance y si su firmeza es conocida.

No se publican ejemplos con empresas reales ni registros de prueba en el catálogo. Se permiten fixtures completamente sintéticos en `tests/`, separados de `site/`, para comprobar el código. Deben estar identificados como pruebas y no describir acusaciones reales. Las demás pruebas con datos se realizan localmente fuera del catálogo publicable.

## Participar

Lee [la guía de contribución](CONTRIBUTING.md), [los criterios de moderación](docs/MODERATION.md) y [la política inicial de privacidad](docs/PRIVACY.md). Los Issues y las pull requests se utilizan para trabajo técnico y documental; **no son un canal para presentar denuncias, testimonios, documentos laborales ni datos personales**.

La [hoja de ruta](docs/ROADMAP.md) describe las condiciones pendientes antes de abrir el catálogo a reportes reales.

## Licencia

El código de este proyecto se distribuye bajo **GNU General Public License, versión 2 únicamente (`GPL-2.0-only`)**. El texto completo está en [LICENSE](LICENSE).

La licencia del código no concede derechos sobre documentos de terceros, fuentes enlazadas, marcas ni datos personales. Cada fuente conserva sus derechos y condiciones de uso; enlazarla no permite redistribuirla automáticamente.
