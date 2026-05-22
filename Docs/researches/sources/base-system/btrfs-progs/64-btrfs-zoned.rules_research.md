# Research: sources/base-system/btrfs-progs/64-btrfs-zoned.rules

## Purpose
Udev rule that sets a safe I/O scheduler for host-managed zoned Btrfs devices.

## Important Symbols/Config
- Guards: `SUBSYSTEM==block`, `ACTION add|change`, `ID_FS_TYPE==btrfs`.
- Conditional write: `ATTR{queue/zoned}=="host-managed"` then `ATTR{queue/scheduler}="mq-deadline"`.

## Dependencies
- Requires sysfs queue attributes and udev rule application rights.

## Integration Role
Automates scheduler selection needed for zone write locking behavior in zoned mode.

## Risks
- Scheduler assumption may become stale if kernel adds alternative zoned-safe schedulers.

## Study Notes
This rule encodes a performance/correctness operational policy, not just cosmetic tuning.
