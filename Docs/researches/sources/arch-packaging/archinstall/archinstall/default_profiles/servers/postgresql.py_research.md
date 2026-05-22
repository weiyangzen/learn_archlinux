# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/servers/postgresql.py

## Purpose
Defines a PostgreSQL server profile and initializes its data directory in post-install.

## Important symbols/config
- `PostgresqlProfile(Profile)`
- Constructor name `Postgresql`, type `ProfileType.ServerType`.
- `packages`: `['postgresql']`
- `services`: `['postgresql']`
- `post_install(self, install_session)`: runs `initdb -D /var/lib/postgres/data` with `run_as='postgres'`.

## Dependencies
- Runtime: `Profile`, `ProfileType`
- Type-checking only: `Installer`
- Uses installer chroot execution with explicit service user context.

## Integration role
- Provides a DB server preset with required one-time cluster initialization, complementing package/service setup.

## Risks
- Hardcoded data path assumes default Arch PostgreSQL layout.
- Repeated `initdb` on existing data directory can fail.
- No guardrails for locale/encoding customization.

## Study notes
- Compared with MariaDB, this module explicitly changes effective user for bootstrap.
