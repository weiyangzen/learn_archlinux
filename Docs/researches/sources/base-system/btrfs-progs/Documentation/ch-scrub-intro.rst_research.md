# Research: sources/base-system/btrfs-progs/Documentation/ch-scrub-intro.rst

## Purpose
Describes scrub scope, repair behavior, limitations, interruption handling, and IO-limiting methods.

## Important symbols/config
- Entry points: `btrfs scrub start|resume|limit`.
- Status state files: `/var/lib/btrfs/scrub.status.UUID` and progress pipe.
- Sysfs throttling: `/sys/fs/btrfs/FSID/devinfo/DEVID/scrub_speed_max`.
- Warning focus: `NOCOW (+C)` implies `NODATASUM`, reducing scrub’s ability to identify bad replicas.

## Dependencies
- Requires mounted filesystem; interacts with kernel RAID replication and checksum verification.
- Integrates with scheduler/cgroup controls (`ionice`, `systemd-run` with IO controller).

## Integration role
- Operational maintenance guidance for integrity verification.
- Bridges tooling docs and sysfs controls for production automation.

## Risks
- Users may confuse scrub with fsck-level structural validation.
- Read-only scrub on RW mount still causes writes (design limitation).
- Corruption in `+C` files can evade automatic good-copy selection.

## Study notes
- Pair scrub cadence with checksum policy and workload profile.
- Capture scrub cancellation/resume behavior in system suspend/freeze runbooks.
- For critical data, avoid unchecked `+C` usage unless explicitly justified.
