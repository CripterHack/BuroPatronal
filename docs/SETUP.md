# Configuración inicial de GitHub

El código y los workflows ya están en `master`. La conexión utilizada para la
inicialización pudo escribir contenido, pero GitHub rechazó con HTTP 403 las
operaciones para cambiar la descripción y activar Pages; esos ajustes se
completaron después desde una cuenta con los permisos adecuados. Esta página
registra el estado final y los pasos necesarios si se vuelve a configurar el
repositorio.

## Estado completado (2026-12-02)

- **Descripción** configurada con el texto de la sección siguiente.
- **Website** apuntando a `https://cripterhack.github.io/BuroPatronal/`.
- **Topics**: `labor-rights`, `mexico`, `ley-federal-del-trabajo`,
  `transparency`, `accountability`, `static-site`, `github-pages`,
  `javascript`, `python`.
- **GitHub Pages** habilitado con origen *GitHub Actions* y rama `master`.
- Ejecución de publicación `46999687218` (commit `85d046d`): `build` y `deploy`
  correctos. El sitio responde HTTP 200 y `data/reports.json` sirve el catálogo
  vacío (`schema_version: 1`, `reports: []`).

## Descripción del repositorio

En [la página del repositorio](https://github.com/CripterHack/BuroPatronal), abre
el engranaje de **About**. El texto configurado en **Description** es:

> Directorio público de reportes sobre presuntos abusos laborales e incumplimientos de la Ley Federal del Trabajo en México, con fuentes, contexto y revisión humana.

La URL configurada en **Website** es `https://cripterhack.github.io/BuroPatronal/`.
Confirma que el despliegue funciona antes de anuncirla como sitio disponible.

## Habilitar GitHub Pages (si se deshabilita o se reconfigura)

1. Abre [Settings → Pages](https://github.com/CripterHack/BuroPatronal/settings/pages).
2. En **Build and deployment → Source**, selecciona **GitHub Actions**.
3. Abre [Actions → Publicar en GitHub Pages](https://github.com/CripterHack/BuroPatronal/actions/workflows/pages.yml).
4. Pulsa **Run workflow**, selecciona `master` y ejecuta.
5. Espera a que `build` y `deploy` terminen correctamente; usa la URL que
   indique el entorno `github-pages` y comprueba la carga del catálogo.

La primera ejecución de publicación (commit `62d37e8`) falló en
`configure-pages` porque Pages todavía no estaba habilitado; la validación de
datos, las nueve pruebas y la comprobación de JavaScript sí pasaron. Esa
ejecución se conserva como registro histórico y no se vuelve a ejecutar.

Una vez configurado, cada push a `master` publica `site/` tras sus
comprobaciones. Para otra rama predeterminada, actualiza la rama del workflow
y los enlaces de documentación antes de cambiarla.
