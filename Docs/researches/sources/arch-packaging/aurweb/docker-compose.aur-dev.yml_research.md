# Research: sources/arch-packaging/aurweb/docker-compose.aur-dev.yml

## Purpose
Production-leaning compose overlay for aur-dev-like deployments, mostly adjusting restart policy and persistent volume wiring.

## Important symbols/config
- Enables `restart: always` on core long-running services (`redis`, `mariadb`, `git`, `smartgit`, `cgit-fastapi`, `fastapi`, `nginx`).
- Uses externalized git data mount via `${GIT_DATA_DIR}` for `git`/`smartgit`/`cgit-fastapi`.
- `fastapi` switches backend to gunicorn and injects prefixes/worker count/commit hash.
- Defines shared volumes (`mariadb_run`, `mariadb_data`, `git_data`, `smartgit_run`, `data`, `logs`).

## Dependencies
- Layered on top of base `docker-compose.yml`.
- Pulls values from `.env` (`FASTAPI_*`, prefixes, git data path).

## Integration role
Transforms developer stack into a more persistent always-on environment closer to hosted aur-dev behavior.

## Risks
- Restart policies can mask crash loops unless logs/healthchecks are monitored.
- Incorrect `${GIT_DATA_DIR}` leads to repo persistence or permission issues.

## Study notes
This overlay is environment-specific; it should be composed intentionally, not as default local behavior.
