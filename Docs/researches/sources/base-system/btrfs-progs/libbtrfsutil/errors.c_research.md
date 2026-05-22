# Research: sources/base-system/btrfs-progs/libbtrfsutil/errors.c

## Purpose
Maps `enum btrfs_util_error` values to human-readable strings via `btrfs_util_strerror()`.

## Important symbols/config
- Static indexed message table keyed by enum constants.
- Includes specific messages for newer ioctl paths (`GET_SUBVOL_INFO`, `GET_SUBVOL_ROOTREF`, `INO_LOOKUP_USER`, FS info).
- Range-check in `btrfs_util_strerror()` returns `NULL` for invalid enum value.

## Dependencies
- Includes `btrfsutil_internal.h` for `PUBLIC` and enum definitions.
- Must remain synchronized with `btrfsutil.h` enum additions.

## Integration role
- User-facing diagnostics for C and wrapped interfaces.
- Critical for actionable error reporting when paired with `%m`/`errno` text.

## Risks
- Missing message for new enum entries degrades observability.
- Invalid enum returns `NULL`; callers should guard before formatting.

## Study notes
- Keep one-to-one mapping discipline with header enum to avoid silent mismatch.
