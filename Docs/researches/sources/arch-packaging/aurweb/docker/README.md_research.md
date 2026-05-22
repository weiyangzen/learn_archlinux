# Research: sources/arch-packaging/aurweb/docker/README.md

## Purpose
Documents local aurweb development/testing with Docker Compose: building images, starting services, running tests, generating dummy data, and querying RPC endpoints.

## Important Symbols / Config
- `docker compose build`, `docker compose up`, `docker compose start`, `docker compose stop` lifecycle commands.
- Test entrypoint usage: `docker compose run test`.
- Dummy data workflow uses `schema/gendummydata.py` and loads into MariaDB via `mariadb aurweb < dummy.sql`.
- RPC endpoint reference: `https://localhost:8444/rpc/?v=5&type=search&arg=python` with `curl -k` for local TLS.

## Dependencies
- Requires `docker` and `docker-compose` tooling plus active Docker daemon.
- Assumes working cluster services include `fastapi` and `mariadb` containers.
- Dummy data generation may require additional Arch packages (`words`, `fortune-mod`, possibly more).

## Integration Role
Acts as operator-facing guide for orchestrating the Dockerized aurweb stack and for validating API behavior with seeded data.

## Risks
- Instructions assume TLS and ports are pre-configured; mismatched local setup may cause failures.
- `curl -k` bypasses certificate validation and can normalize insecure habits outside local dev.
- Dummy data instructions run inside container shell and can drift if package/script names change.

## Study Notes
- This file is procedural, not normative config.
- It complements entrypoint scripts by explaining expected manual operator actions.
