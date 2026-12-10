# Nova Deploy

Experimental Linux deployment utility for externally obtained server binaries. Supply an independently verified SHA-256 digest. Releases are stored separately from world data. No automatic external mod downloads.

Usage: python3 deploy.py install VERSION HTTPS_URL SHA256
Rollback: python3 deploy.py rollback

Set NOVA_ROOT to an absolute writable installation directory. Stop the server before activation or rollback. This prototype rolls back binaries only, not world data. Verify upstream licenses before redistribution. Pterodactyl/Calagopus templates require real-panel validation.
