# Research: sources/base-system/btrfs-progs/Documentation/ch-zoned-intro.rst

## Purpose
Introduces Btrfs zoned mode architecture, constraints, incompatible features, reclaim behavior, and test hardware options.

## Important symbols/config
- Zoned mode support baseline: kernel 5.12+.
- Hard constraints: uniform zone size across devices, min/max zone size bounds, special superblock placement (0, 512GiB, 4TiB with two-zone ring per copy).
- Feature incompatibilities/limits: no `NODATACOW`, no mixed-bg, limited profile support in early implementation.
- Reclaim/GC concept: append-only zones require relocation and reset cycles, can cause intermittent ENOSPC.

## Dependencies
- Depends on zoned-capable block devices (HM-SMR/ZBC/ZNS) or emulation (`null_blk`, TCMU).
- Interacts with mkfs auto-detection and incompat feature bits.

## Integration role
- Defines storage-class-specific deployment rules for zoned media.
- Supports both production hardware awareness and developer test setup recipes.

## Risks
- Confusing DM-SMR/host-managed capabilities leads to non-functional setups.
- Zoned constraints break assumptions from classic Btrfs workflows (in-place updates, bootloader placement at zone 0).
- Mixed zoned/non-zoned setups are described as test-oriented, not production baseline.

## Study notes
- Validate zone geometry early in provisioning pipeline.
- Treat zoned reclaim thresholds and free-space behavior as first-class capacity SLO inputs.
- Keep kernel-feature compatibility matrix near operational docs.
