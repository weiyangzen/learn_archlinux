# Research: sources/base-system/btrfs-progs/Documentation/dev/Experimental.rst

## Purpose
Documents how experimental features are enabled and guarded in userspace (`btrfs-progs`) and kernel btrfs.

## Important symbols/config
- Userspace enable flag: `./configure --enable-experimental`.
- Compile-time guard usage: `EXPERIMENTAL` macro with `if (EXPERIMENTAL)` or `#if EXPERIMENTAL`.
- Explicit note: avoid `#ifdef` because macro is always defined.
- Kernel-side switch: `CONFIG_BTRFS_EXPERIMENTAL` (introduced in cited kernel timeframe).
- Runtime visibility via load log and optional sysfs feature export.

## Dependencies
- Build-system option plumbing in `btrfs-progs`.
- Kernel Kconfig and runtime feature reporting.
- Issue-tracking discipline via `experimental` labels.

## Integration role
Provides lifecycle gatekeeping for unstable interfaces and keeps unsafe/unfinished behavior isolated from default builds.

## Risks
- Experimental interfaces are explicitly unstable; scripts/tools built atop them may break.
- Incomplete issue tracking can hide maturity status.

## Study notes
- Strongly coupled to release discipline: experimental flags must be reviewed for promotion/removal.
