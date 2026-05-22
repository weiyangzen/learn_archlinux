# Research: sources/arch-packaging/packages/systemd/21-systemd-tmpfiles.hook

## Purpose
ALPM hook for applying tmpfiles definitions after package operations.

## Important symbols/config
- Trigger on `usr/lib/tmpfiles.d/*.conf` for install/upgrade.
- PostTransaction action executes `systemd-hook tmpfiles`.

## Dependencies
- Depends on `systemd-hook` and `systemd-tmpfiles --create` path in that script.

## Integration role
- Creates runtime/state directories and files declared by packages.

## Risks
- Missed execution can cause missing directories/permissions until manual `systemd-tmpfiles --create`.

## Study notes
- Sequenced directly after sysusers to ensure ownership targets usually exist first.
