# Research: sources/base-system/btrfs-progs/common/device-utils.h

- Purpose: Public helpers for block-device preparation, querying, and aligned IO.
- Important symbols/config: `PREP_DEVICE_*` option bits, `DEVICE_ZONE_UNUSABLE_UNKNOWN`, wrappers `btrfs_pread/pwrite` selecting direct IO conditionally under `BTRFS_ZONED`.
- Dependencies: `kerncompat.h`, `stdbool`, `unistd.h`, and zoned build configuration.
- Integration role: Centralized device utility API consumed by mkfs/device command paths.
- Risks: API includes both safe reads and destructive prep operations; callers must pass validated targets and flags.
- Study notes: Inline wrappers hide zoned/non-zoned divergence from most callers.
