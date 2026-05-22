# Research: sources/arch-packaging/packages/systemd/20-systemd-sysusers.hook

## Purpose
Pacman ALPM hook to create/update system users and groups after transactions affecting sysusers definitions.

## Important symbols/config
- Trigger: `Type=Path`, `Operation=Install|Upgrade`, `Target=usr/lib/sysusers.d/*.conf`.
- Action: PostTransaction call to `/usr/share/libalpm/scripts/systemd-hook sysusers`.

## Dependencies
- Requires `systemd-hook` helper script and `systemd-sysusers` binary.

## Integration role
- Automates account/group provisioning during package updates.

## Risks
- Hook omission or script failure leaves expected service users/groups uncreated.

## Study notes
- Ordered as `20-*`, so it runs early in hook sequencing.
