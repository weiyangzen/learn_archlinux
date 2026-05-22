# Research: sources/arch-packaging/packages/dbus/dbus-reload.hook

## Purpose
Pacman ALPM transaction hook to reload the system dbus service when bus configuration/service files are installed, upgraded, or removed.

## Important symbols/config
- Trigger type: `Type = Path`.
- Operations: `Install`, `Upgrade`, `Remove`.
- Trigger targets:
- `etc/dbus-1/system.d/*.conf`
- `usr/share/dbus-1/system.d/*.conf`
- `usr/share/dbus-1/system-services/*.service`
- Action timing: `When = PostTransaction`.
- Action command: `/usr/share/libalpm/scripts/systemd-hook reload dbus.service`.

## Dependencies
- Installed by `PKGBUILD package_dbus()` into `/usr/share/libalpm/hooks`.
- Depends on systemd hook helper script availability and service name `dbus.service`.

## Integration role
Ensures config/database consistency by applying updated bus policies/services without requiring manual administrator reload actions.

## Risks
- If helper script path or service naming changes, reload may silently fail.
- Post-transaction reload ordering could interact with concurrent package operations affecting dbus consumers.

## Study notes
- Scope intentionally excludes session bus and targets system bus policy/service directories only.
