# Research: sources/arch-packaging/packages/systemd/25-systemd-hwdb.hook

## Purpose
ALPM hook for updating udev hardware database after hwdb file changes.

## Important symbols/config
- Trigger: install/upgrade/remove on `usr/lib/udev/hwdb.d/*`.
- Action: `systemd-hook hwdb` in PostTransaction.

## Dependencies
- Relies on `systemd-hwdb --usr update` command from helper script.

## Integration role
- Recompiles hardware property database used by udev device identification.

## Risks
- Stale hwdb can produce outdated device naming/properties until next update.

## Study notes
- Includes remove events to handle deletions and replacement cleanly.
