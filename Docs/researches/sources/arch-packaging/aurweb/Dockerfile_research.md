# Research: sources/arch-packaging/aurweb/Dockerfile

## Purpose
Builds the `aurweb:latest` container image used by compose services, tests, and CI-like local environments.

## Important symbols/config
- Base image: `archlinux:base-devel`.
- Sets env defaults (`PATH` for poetry, `PYTHONPATH=/aurweb`, `AUR_CONFIG=conf/config`, `COMPOSE=1`).
- Copies repo and docker scripts, installs system + Python dependencies, compiles docs/translations.
- Creates `aur` user and runs `pre-commit run -a` during build.

## Dependencies
- Shell scripts under `docker/scripts` and `docker/*-entrypoint.sh`.
- `make` targets in `doc` and `po` directories.
- Pre-commit and Ruff ecosystem versions from config files.

## Integration role
Single build artifact anchor for all runtime/test services in `docker-compose.yml`.

## Risks
- Running full pre-commit in build increases build time and can fail on tooling changes.
- `COPY . /aurweb` means image invalidation scope is broad.

## Study notes
This image is intentionally “developer-heavy” (lint/docs/i18n included), trading speed for environment parity and early failures.
