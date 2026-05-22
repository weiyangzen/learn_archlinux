# Research: sources/base-system/btrfs-progs/Documentation/ch-sysfs.rst

## Purpose
Reference for Btrfs sysfs hierarchy, per-filesystem/per-device/qgroup/discard knobs, and versioned availability.

## Important symbols/config
- Root path: `/sys/fs/btrfs/` with feature capability vs enabled-feature split.
- Key files: `commit_stats`, `exclusive_operation`, `read_policy`, `quota_override`, allocation `chunk_size`, qgroup inconsistency flags.
- Device introspection: `devinfo/<DEVID>/error_stats`, `missing`, `scrub_speed_max`.
- Discard tunables: `kbps_limit`, `iops_limit`, `max_discard_size`.

## Dependencies
- Mirrors and supplements CLI outputs (`btrfs device stats`, scrub limit, quota tools).
- Heavily kernel-version-dependent; many nodes appear/remove dynamically.

## Integration role
- Primary low-level observability/control interface for runtime tuning and health checks.

## Risks
- Misinterpreting transient counters/state can cause false alerts.
- Writing RW sysfs tunables without persistence strategy yields inconsistent behavior after remount.
- Qgroup threshold tuning can intentionally trade correctness for latency until rescan.

## Study notes
- Build version-aware collectors that tolerate missing paths.
- Correlate sysfs observations with command outputs for incident triage.
- Treat sysfs writes as operational changes needing audit logging.
