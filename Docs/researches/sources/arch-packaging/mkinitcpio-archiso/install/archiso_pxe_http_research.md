# Research: sources/arch-packaging/mkinitcpio-archiso/install/archiso_pxe_http

## Purpose
Transport-specific mkinitcpio install hook for PXE-over-HTTP boot. Adds HTTP client and CA trust bundle for retrieving boot artifacts over TLS-enabled endpoints.

## Important Symbols And Config
- `build()`: calls `add_runscript`, `add_binary curl`, and `add_file /etc/ssl/certs/ca-certificates.crt`.
- `help()`: identifies scope as PXE plus HTTP.

## Dependencies
- mkinitcpio API.
- `curl` binary and dependent libraries on host.
- System CA bundle file at `/etc/ssl/certs/ca-certificates.crt`.

## Integration Role
Layered on top of `archiso_pxe_common`; it provides protocol-specific fetch tooling once networking is available.

## Risks
- Missing or stale CA bundle can block HTTPS retrieval or reduce trust guarantees.
- If `curl` or linked libs are unavailable at build time, HTTP boot path breaks.

## Study Notes
- No network module selection here; this file intentionally delegates generic networking to `archiso_pxe_common`.
