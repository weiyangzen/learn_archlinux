# Research: sources/arch-packaging/aurweb/docker-compose.yml

## Purpose
Defines the full multi-service aurweb container topology for app runtime, tests, and observability helpers.

## Important symbols/config
- Core runtime chain: `mariadb`/`mariadb_init` -> `git`/`smartgit`/`cgit-fastapi`/`cron`/`redis` -> `fastapi` -> `nginx`.
- Test services under `dev` profile: `sharness`, `pytest-mysql`, `test`.
- Observability stack: `grafana`, `prometheus`, `tempo`.
- Uses healthchecks and `depends_on` conditions heavily for sequencing.
- Ports expose major services on localhost (`8444`, `2222`, `13306`, `3000`, `9090`, etc.).

## Dependencies
- Depends on built `aurweb:latest` image and numerous scripts under `/docker`.
- Environment values from `.env`; volumes for db/git/archive state.

## Integration role
Primary orchestration contract for local integration testing and development parity.

## Risks
- Large dependency graph increases startup complexity and failure surface.
- Conditional startup can still race if healthchecks are weak.
- Mixed concerns (runtime + tests + observability) can overwhelm contributors if not profile-scoped carefully.

## Study notes
Read alongside both override files to understand effective final configuration in each environment mode.
