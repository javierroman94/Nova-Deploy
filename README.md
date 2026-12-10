# Nova Deploy

Experimental Linux deployment utility for externally obtained server binaries. Supply an independently verified SHA-256 digest. Releases are stored separately from world data. No automatic external mod downloads.

Usage: python3 deploy.py install VERSION HTTPS_URL SHA256
Rollback: python3 deploy.py rollback

Set NOVA_ROOT to an absolute writable installation directory. Stop the server before activation or rollback. This prototype rolls back binaries only, not world data. Verify upstream licenses before redistribution. Pterodactyl/Calagopus templates require real-panel validation.

## Complete engine bundles
Use `python3 bundle.py VERSION LOCAL_TAR_GZ SHA256` with an independently verified archive containing an executable `horizon-server` at its root. The installer rejects links, special files, unsafe paths and oversized archives. It stages before activation and supports the existing rollback command. Stop all engine processes before activation; world data is not rolled back. This is a local archive format contract, not a verified match for any specific upstream release. Do not redistribute Minecraft assets. The `server` alias is not a configured Horizon startup command; use the documented Horizon adapter with explicit world directory.
