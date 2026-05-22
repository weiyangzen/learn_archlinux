# Research: sources/arch-packaging/packages/btrfs-progs/btrfs-scrub@.timer

## Purpose
Systemd template timer scheduling monthly Btrfs scrub jobs for per-mount service instances.

## Important symbols/config
- `OnCalendar=monthly` baseline cadence.
- `AccuracySec=1d` and `RandomizedDelaySec=1w` spread start times to reduce load spikes.
- `Persistent=true` runs missed jobs after downtime.
- Install target: `WantedBy=timers.target`.

## Dependencies
- Requires corresponding `btrfs-scrub@.service` template.
- Depends on systemd timer subsystem.

## Integration role
Acts as maintenance scheduler and operational entry point administrators enable for specific filesystems.

## Risks
- Monthly cadence may be insufficient for high-churn environments unless adjusted.
- Randomized delay can make scrub timing less predictable for strict maintenance windows.

## Study notes
- Template design pairs directly with `%f`-based service instance semantics.
