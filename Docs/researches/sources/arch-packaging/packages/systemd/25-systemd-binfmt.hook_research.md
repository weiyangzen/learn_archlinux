# Research: sources/arch-packaging/packages/systemd/25-systemd-binfmt.hook

## Purpose
ALPM hook to register kernel binary format handlers after binfmt configuration changes.

## Important symbols/config
- Trigger path: `usr/lib/binfmt.d/*.conf` on install/upgrade.
- PostTransaction action: `systemd-hook binfmt`.

## Dependencies
- Uses `systemd-hook` guard logic and `/usr/lib/systemd/systemd-binfmt`.

## Integration role
- Refreshes binfmt registrations so newly installed interpreters/formats become active.

## Risks
- Skips in non-booted/chroot environments by design; expected state may differ from live systems.

## Study notes
- Hook is safe in chroots due script-level detection and skip behavior.
