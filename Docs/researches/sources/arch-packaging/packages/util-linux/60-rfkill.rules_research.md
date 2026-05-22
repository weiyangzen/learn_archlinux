# Research: sources/arch-packaging/packages/util-linux/60-rfkill.rules

## Purpose
Udev rule setting ownership/permissions for rfkill device nodes.

## Important Symbols / Config
- Rule: `KERNEL=="rfkill", GROUP="rfkill", MODE="0664"`.
- Grants group write access while keeping world read-only.

## Dependencies
- Requires `rfkill` group existence (provided via `util-linux.sysusers`).
- Loaded by udev from `/usr/lib/udev/rules.d` via `PKGBUILD` install logic.

## Integration Role
Coordinates permissions so non-root users in group `rfkill` can control radio kill switches.

## Risks
- If group provisioning fails, rule may map to unknown group and access control degrades.
- Overly broad mode/group changes would affect device security posture.

## Study Notes
- Tight coupling with `util-linux.sysusers` means both files must ship together.
