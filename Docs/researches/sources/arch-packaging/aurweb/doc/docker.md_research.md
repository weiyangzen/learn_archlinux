# Research: sources/arch-packaging/aurweb/doc/docker.md

## Purpose
Operational guide for running aurweb with Docker Compose, covering local development and an `aur-dev` deployment profile, plus service-specific behavior.

## Important Symbols / Config
- Profiles:
- `default`: standard local setup (`docker-compose ...`).
- `aur-dev`: layered config (`-f docker-compose.yml -f docker-compose.aur-dev.yml ...`).
- Core service bindings:
- `mariadb` on `127.0.0.1:13306`, `git` on `127.0.0.1:2222`, `redis` on `127.0.0.1:16379`, `fastapi` on `127.0.0.1:18000`, `nginx` on `127.0.0.1:8444` (HTTPS).
- Service variables:
- `MARIADB_SOCKET_DIR` (aur-dev host socket bind mount).
- `GIT_DATA_DIR` (aur-dev bind-mounted git data).
- `FASTAPI_BACKEND`: `gunicorn|uvicorn|hypercorn` (default `uvicorn`).
- `FASTAPI_WORKERS` default `2`.
- `AURWEB_FASTAPI_PREFIX` default `https://localhost:8444`.
- `AURWEB_SSHD_PREFIX` default `ssh://aur@localhost:2222`.

## Dependencies
- Requires `docker-compose` tooling and container runtime.
- Uses `step-ca` for local certificate authority in `ca` service.
- Depends on related docs, especially `doc/maintenance.txt` for cron workload context.

## Integration Role
- Defines reproducible runtime topology for contributors and staging-like environments.
- Bridges FastAPI, git/SSH, DB, Redis, and reverse proxy paths so developers can test full-stack aurweb behavior.

## Risks
- Explicitly marked experimental; behavior may lag production expectations.
- TLS trust can fail until `data/root_ca.crt` is imported into local trust stores.
- Misconfigured prefix variables (`AURWEB_FASTAPI_PREFIX`, `AURWEB_SSHD_PREFIX`) can break callback URLs and git/web links.
- Profile-specific host mounts (`MARIADB_SOCKET_DIR`, `GIT_DATA_DIR`) increase environment drift risk.

## Study Notes
- The doc reflects a transition to FastAPI-centric serving and exposes the expected public endpoints developers should validate.
