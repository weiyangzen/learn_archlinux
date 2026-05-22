# Research: sources/arch-packaging/aurweb/docker/localhost.ext

## Purpose
Provides X.509 certificate extension definitions for localhost certificates, including SAN and key usage constraints.

## Important Symbols / Config
- `basicConstraints=CA:FALSE` marks issued cert as non-CA.
- `keyUsage` includes signature and key/data encipherment usages.
- `subjectAltName = @alt_names` with `[alt_names] DNS.1 = localhost`.
- Includes `authorityKeyIdentifier=keyid,issuer`.

## Dependencies
- Used by certificate generation tooling (OpenSSL/step-related workflow) when creating localhost certs.
- Expects issuer/root CA context provided externally.

## Integration Role
Ensures browser/client TLS validation for localhost by including SAN and proper end-entity constraints.

## Risks
- SAN only includes `localhost`; access via other hostnames/IPs will fail hostname verification.
- No explicit extended key usage fields; compatibility depends on defaults in issuing workflow.

## Study Notes
- File is static policy metadata rather than executable logic.
