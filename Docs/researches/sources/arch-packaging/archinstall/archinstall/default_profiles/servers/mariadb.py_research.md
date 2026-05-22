# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/servers/mariadb.py

## Purpose
Defines a MariaDB server profile and initializes the database data directory after installation.

## Important symbols/config
- `MariadbProfile(Profile)`
- Constructor name `Mariadb`, type `ProfileType.ServerType`.
- `packages`: `['mariadb']`
- `services`: `['mariadb']`
- `post_install(self, install_session)`: executes `mariadb-install-db --user=mysql --basedir=/usr --datadir=/var/lib/mysql`.

## Dependencies
- Runtime: `Profile`, `ProfileType`
- Type-checking only: `Installer`
- Uses `install_session.arch_chroot(...)` for initialization command.

## Integration role
- Extends simple package/service setup by performing required DB bootstrap in post-install stage.

## Risks
- Command arguments are hardcoded; changes in MariaDB tooling flags could break initialization.
- Re-running after initialization may error depending on existing datadir state.
- No explicit error handling in module-level logic.

## Study notes
- Uses `post_install` rather than `provision`, indicating host-level setup independent of user list.
