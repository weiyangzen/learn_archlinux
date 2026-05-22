# Research: sources/arch-packaging/packages/polkit/polkit.install

## Purpose
Package lifecycle script handling pre-upgrade transitions for directory setup and systemd socket state migrations.

## Important symbols/config
- `pre_upgrade()` uses `vercmp` against previous package version (`$2`).
- For upgrades from `<124-2`: creates `usr/share/polkit-1/rules.d` with `root:root` and mode `755`.
- For upgrades in `[127-1, 127-3)`: runs `systemctl disable polkit-agent-helper.socket`.

## Dependencies
Requires `systemd` at runtime (declared in `PKGBUILD`) and Arch install script execution context.

## Integration role
Bridges behavioral/package-layout changes introduced by patched build logic, reducing upgrade regressions.

## Risks
- Version-window logic can become stale and miss future migration needs.
- `systemctl` invocation assumptions may fail in nonstandard upgrade environments.

## Study notes
This script directly supports patch `0003` rollout by explicitly disabling legacy socket enablement states for affected versions.
