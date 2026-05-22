# Research: sources/base-system/btrfs-progs/libbtrfsutil/filesystem.c

## Purpose
Implements filesystem-wide sync APIs (`sync`, `start_sync`, `wait_sync`) and fd/path variants.

## Important symbols/config
- Path wrappers open read-only fd then delegate to fd variant.
- Ioctl calls:
  - `BTRFS_IOC_SYNC`
  - `BTRFS_IOC_START_SYNC`
  - `BTRFS_IOC_WAIT_SYNC`
- Alias exports maintain old/new naming pairs (`btrfs_util_sync` vs `btrfs_util_fs_sync`, etc.).

## Dependencies
- Uses `btrfsutil_internal.h`, `ioctl`, `open`, and `SAVE_ERRNO_AND_CLOSE`.
- Error constants from `btrfsutil.h`.

## Integration role
- Thin, stable adapter translating generic path/fd inputs into kernel sync operations.

## Risks
- No argument validation for `transid` pointer beyond kernel ioctl behavior.
- Operation failure granularity is coarse (single error type per ioctl family).

## Study notes
- Pattern is representative of broader library style: path wrappers + fd core + symbol aliases.
