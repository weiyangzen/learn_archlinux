# Research: sources/arch-packaging/packages/util-linux/util-linux.sysusers

## Purpose
Systemd-sysusers declaration creating the `rfkill` group at install/boot provisioning time.

## Important Symbols / Config
- Entry: `g rfkill - - -`.
- Type `g` indicates group creation without fixed GID.

## Dependencies
- Consumed by `systemd-sysusers` from `/usr/lib/sysusers.d/util-linux.conf` (installed via `PKGBUILD`).
- Supports `60-rfkill.rules` group assignment.

## Integration Role
Ensures required group exists so rfkill device permission model functions correctly.

## Risks
- If sysusers processing is skipped/fails, rfkill group-based access control may not work.

## Study Notes
- Single-line file but operationally critical due to tight coupling with udev rule and rfkill tooling.
