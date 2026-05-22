# Research: sources/arch-packaging/aurweb/docker/health/nginx.sh

## Purpose
HTTPS reachability check for nginx front end on `https://localhost:8444`.

## Important Symbols / Config
- Shebang: `#!/bin/bash`
- Command: `exec curl -k -q https://localhost:8444`
- Uses `-k` to bypass certificate validation for local/dev certificates.

## Dependencies
- Runtime binary: `curl`
- Local nginx listener on `8444`.

## Integration Role
- Wired as `services.nginx.healthcheck.test: "bash /docker/health/nginx.sh"`.
- Final top-level readiness signal for the composed web stack after CA/cgit/smartgit/fastapi dependencies are healthy.

## Risks
- Insecure TLS verify mode can hide cert-chain issues.
- A basic GET can pass even if specific upstream routes are misconfigured.

## Study Notes
- Good balance of cheap probe and end-to-end ingress verification.
- Keeps health logic independent from host port publishing by checking container-local endpoint.
