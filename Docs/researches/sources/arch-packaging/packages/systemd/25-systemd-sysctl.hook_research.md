# Research: sources/arch-packaging/packages/systemd/25-systemd-sysctl.hook

## Purpose
ALPM hook for reapplying kernel sysctl settings after sysctl config updates.

## Important symbols/config
- Trigger path `usr/lib/sysctl.d/*.conf` on install/upgrade.
- Action uses `systemd-hook sysctl` PostTransaction.

## Dependencies
- `systemd-hook` invokes `/usr/lib/systemd/systemd-sysctl` and requires a booted systemd environment.

## Integration role
- Ensures packaged sysctl defaults are effective immediately on live systems.

## Risks
- Inactive in chroot/unbooted roots; runtime kernel settings may lag until next boot or manual apply.

## Study notes
- Does not trigger on remove; removal effects depend on later reloads/reboots.
