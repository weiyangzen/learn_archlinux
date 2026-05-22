# Research: sources/arch-packaging/aurweb/TESTING

## Purpose
Step-by-step guide for setting up development/testing environments via Docker or bare metal, then running full and targeted tests.

## Important symbols/config
- Docker workflow: build image, bring up stack, optional dummy data generation.
- Bare-metal workflow: install packages, configure MariaDB, init DB and dummy dataset, run app service.
- Test execution guidance: `docker compose run test`, `pytest`, sharness, coverage report generation.
- Environment variables emphasized: `AUR_CONFIG`, `LOG_CONFIG`, `TEST_RECURSION_LIMIT`.

## Dependencies
- Relies on Docker Compose services, Poetry, MariaDB, doc/i18n build prerequisites.

## Integration role
Bridges contributor setup to reproducible CI-like test behavior.

## Risks
- Mixed path (container + host DB/test modes) can confuse new contributors.
- Manual config edits for DB host/port are sensitive to local environment drift.

## Study notes
The doc intentionally sequences from quick setup to deeper per-test workflows; follow in order to reduce setup failures.
