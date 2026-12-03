# Configuración inicial de GitHub

El código y los workflows ya están en `master`. La conexión utilizada para la
inicialización puede escribir contenido, pero GitHub rechazó con HTTP 403 las
operaciones para cambiar la descripción y activar Pages. Es necesario completar
esos ajustes desde una cuenta con los permisos adecuados en GitHub.

## Descripción del repositorio

En [la página del repositorio](https://github.com/CripterHack/BuroPatronal), abre
el engranaje de **About** y copia en **Description**:

> Directorio público de reportes sobre presuntos abusos laborales e incumplimientos de la Ley Federal del Trabajo en México, con fuentes, contexto y revisión humana.

La URL prevista para **Website** es `https://cripterhack.github.io/BuroPatronal/`.
Confirma que el despliegue funciona antes de anunciarla como sitio disponible.

## Habilitar GitHub Pages

1. Abre [Settings → Pages](https://github.com/CripterHack/BuroPatronal/settings/pages).
2. En **Build and deployment → Source**, selecciona **GitHub Actions**.
3. Abre [Actions → Publicar en GitHub Pages](https://github.com/CripterHack/BuroPatronal/actions/workflows/pages.yml).
4. Pulsa **Run workflow**, selecciona `master` y ejecuta.
5. Espera a que `build` y `deploy` terminen correctamente; usa la URL que
   indique el entorno `github-pages` y comprueba la carga del catálogo.

La primera ejecución de publicación falló en `configure-pages` porque Pages
todavía no estaba habilitado. La validación de datos, las nueve pruebas y la
comprobación de JavaScript sí pasaron. Habilitar Pages y volver a ejecutar el
workflow es necesario para comprobar el despliegue completo.

Una vez configurado, cada push a `master` publica `site/` tras sus
comprobaciones. Para otra rama predeterminada, actualiza la rama del workflow
y los enlaces de documentación antes de cambiarla.
