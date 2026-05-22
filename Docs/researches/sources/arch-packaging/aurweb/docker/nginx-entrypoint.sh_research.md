# Research: sources/arch-packaging/aurweb/docker/nginx-entrypoint.sh

## Purpose
Prepares TLS material and nginx config for web entrypoint, preferring user-provided production certs and falling back to generated localhost cert chain.

## Important Symbols / Config
- Preferred inputs: `/data/production.cert.pem` and `/data/production.key.pem`.
- Fallback inputs: `/data/localhost.cert.pem` + `/data/root_ca.crt` (concatenated into web cert), key `/data/localhost.key.pem`.
- Destination paths:
  - cert: `/etc/ssl/certs/web.cert.pem`
  - key: `/etc/ssl/private/web.key.pem`
- Nginx config install: copies `/docker/config/nginx.conf` to `/etc/nginx/nginx.conf`.

## Dependencies
- Depends on `ca` service artifacts in `/data` or operator-provided production certs.
- Requires nginx runtime to read installed cert/key and config.

## Integration Role
Connects certificate provisioning with frontend reverse proxy service for HTTPS termination.

## Risks
- Assumes if production cert exists then production key also exists; missing key causes startup failure.
- Cert concatenation order must remain correct for chain presentation.

## Study Notes
- Clear precedence model enables local default TLS with optional override.
