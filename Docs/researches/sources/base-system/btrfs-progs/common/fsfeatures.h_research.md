# Research: sources/base-system/btrfs-progs/common/fsfeatures.h

- Purpose: Public feature flags/state structures and feature utility APIs.
- Important symbols/config: `struct btrfs_mkfs_features`, runtime feature bits, default and convert-allowed feature presets, `BTRFS_FEATURE_STRING_BUF_SIZE`, sectorsize/nodesize/kernel version check APIs.
- Dependencies: btrfs uapi flags and size constants.
- Integration role: Central declarative header for mkfs/convert command feature handling.
- Risks: Default/allowed sets are policy-critical; accidental changes alter filesystem format defaults.
- Study notes: Convert preset deliberately excludes multi-device/zoned-specific incompatible features.
