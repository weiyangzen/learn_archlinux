# Research: sources/arch-packaging/packages/sudo/sudo.install

## Purpose
Pacman install script hook handling pre-upgrade migration for historical sudo directory permissions.

## Important symbols/config
- Defines `pre_upgrade()` only.
- Uses `vercmp $2 1.8.10-1` guard.
- For upgrades from older versions, runs `chmod 0711 var/db/sudo`.
- Includes upstream changelog reference comment for rationale.

## Dependencies
- Pacman hook execution semantics and availability of `vercmp`.
- Assumes target path `var/db/sudo` exists during upgrade window.

## Integration role
Ensures backward-compatible permission transition for sudo timestamp/database directory.

## Risks
- Legacy-only logic can become dead weight but is low risk.
- Relative path in `chmod` depends on expected packaging script working directory behavior.

## Study notes
- Script is intentionally minimal; no post-install actions or service management.
