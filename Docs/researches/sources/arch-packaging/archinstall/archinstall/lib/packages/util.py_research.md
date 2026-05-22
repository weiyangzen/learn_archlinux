# Research: sources/arch-packaging/archinstall/archinstall/lib/packages/util.py

## Purpose
Provides a focused helper to check whether the `archinstall` package itself has an available upgrade.

## Important Symbols / Config
- `check_version_upgrade()`: cached wrapper that logs progress, queries `check_package_upgrade('archinstall')`, and returns upgrade info string or `None`.
- Uses `@lru_cache(maxsize=128)` to avoid repeated upgrade checks in-process.

## Dependencies
- `archinstall.lib.packages.packages.check_package_upgrade` for the underlying pacman query.
- `archinstall.lib.log.debug` for trace logging.
- Standard library `functools.lru_cache`.

## Integration Role
Acts as a small utility facade used by higher-level flows that need to display/update installer version status without directly invoking package query logic.

## Risks
- Cache may serve stale results if repository state changes during runtime.
- Relies on upstream `check_package_upgrade` behavior; failures there propagate as `None` and may be interpreted as no updates.

## Study Notes
- Logging sequence is explicit: start check, no-upgrade path, then upgrade-found path.
- Function is intentionally narrow and keeps version-check concern isolated from broader package-menu logic.
