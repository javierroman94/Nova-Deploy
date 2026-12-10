# Nova Deploy

Experimental Linux deployment utility for externally obtained server binaries. Supply an independently verified SHA-256 digest. Releases are stored separately from world data. No automatic external mod downloads.

Usage: python3 deploy.py install VERSION HTTPS_URL SHA256
Rollback: python3 deploy.py rollback

Set NOVA_ROOT to an absolute writable installation directory. Stop the server before activation or rollback. This prototype rolls back binaries only, not world data. Verify upstream licenses before redistribution. Pterodactyl/Calagopus templates require real-panel validation.

## Complete engine bundles
Use `python3 bundle.py VERSION LOCAL_TAR_GZ SHA256` with an independently verified archive containing an executable `horizon-server` at its root (current development code also recognizes a single `horizon-server-linux-x86_64` wrapper directory). The installer rejects links, special files, unsafe paths and oversized archives. It stages before activation and supports the existing rollback command. Stop all engine processes before activation; world data is not rolled back. The official Horizon v0.2.97 download and digest were verified, but its executable smoke test remains unsuccessful; full compatibility is not established. Do not redistribute Minecraft assets. The `server` alias is not a configured Horizon startup command; use the documented Horizon adapter with explicit world directory.

## Ecosistema NOVA PX

| Proyecto | Función | Estado |
|---|---|---|
| [Nova PX Launcher](https://github.com/javierroman94/Nova-PX-Event-Launcher) | Eventos, perfiles, mods y acceso a servidores | Disponible; integración Core en revisión |
| [Nova Client](https://github.com/javierroman94/Nova-Client) | Cliente Fabric y módulos HUD | Disponible; identificación Red Nova en revisión |
| [Nova Server](https://github.com/javierroman94/Nova-Server) | Administración, panel web, métricas y respaldos | Alpha experimental |
| [Nova Deploy](https://github.com/javierroman94/Nova-Deploy) | Instalación, integridad, actualizaciones y rollback | Alpha experimental |
| [Nova Core](https://github.com/javierroman94/Nova-PX-Event-Launcher/pull/95) | Catálogo público de servidores mediante Cloudflare Workers | En revisión, sin despliegue de producción confirmado |

La red de servidores oficiales todavía no está abierta a jugadores. Horizon es un motor externo, no desarrollado por NOVA PX; su ejecución real y la conexión multijugador siguen pendientes de validación. [Web de NOVA PX](https://novapx.pages.dev/).

## Descargas Alpha

[v0.1.0-alpha](https://github.com/javierroman94/Nova-Deploy/releases/tag/v0.1.0-alpha): imagen Docker y SHA256SUMS. El soporte de carpeta contenedora se añadió después de este lanzamiento. Consulta las [pruebas de integración](https://github.com/javierroman94/Nova-Deploy/actions) y [guía de paneles](docs/panels.md). GHCR sigue pendiente; descarga mediante GitHub Releases.
