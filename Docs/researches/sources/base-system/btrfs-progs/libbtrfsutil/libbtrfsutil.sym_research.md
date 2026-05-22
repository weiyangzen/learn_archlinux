# Research: sources/base-system/btrfs-progs/libbtrfsutil/libbtrfsutil.sym

## Purpose
GNU ld version script defining exported symbols and symbol-version history for ABI compatibility.

## Important symbols/config
- Version blocks: `LIBBTRFSUTIL_1.1`, `1.2`, `1.3`, `1.4`.
- `1.1`: baseline API exports.
- `1.2`: adds `btrfs_util_delete_subvolume_by_id_fd`.
- `1.3`: adds broad alias-name exports for all functions.
- `1.4`: no symbol change, version bump kept in sync with Python binding expectations.
- `local: *;` hides everything else.

## Dependencies
- Coupled with declarations in `btrfsutil.h` and implementation symbols in `.c` files.
- Build/linker must consume this script during shared library creation.

## Integration role
- Enforces stable public ABI while permitting internal refactors.
- Supports old and new function names without breaking existing binaries.

## Risks
- Missing symbol entries cause runtime link failures for downstream users.
- Incorrect version inheritance can break compatibility guarantees.

## Study notes
- Mandatory touchpoint for any new exported API.
