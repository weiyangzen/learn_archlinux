# Research: sources/base-system/btrfs-progs/libbtrfsutil/btrfsutil.h

## Purpose
Public C API contract for `libbtrfsutil`: exported functions, error enums, feature flags, iterator/Qgroup opaque types, and ABI version macros.

## Important symbols/config
- Version macros: `BTRFS_UTIL_VERSION_MAJOR 1`, `MINOR 4`, `PATCH 0`.
- Error enum `btrfs_util_error` covering open/stat/ioctl-specific failures.
- Alias strategy: legacy names retained via `LIBBTRFSUTIL_ALIAS(...)` declarations.
- Subvolume info struct (`btrfs_util_subvolume_info`) mirrors key metadata fields.
- Operational flags:
  - Snapshot: `BTRFS_UTIL_CREATE_SNAPSHOT_RECURSIVE`, `..._READ_ONLY`.
  - Deletion: `BTRFS_UTIL_DELETE_SUBVOLUME_RECURSIVE`.
  - Iterator: `BTRFS_UTIL_SUBVOLUME_ITERATOR_POST_ORDER`.
- API groups: filesystem sync, subvolume CRUD/info/list, iterator, deleted list, qgroup inheritance.

## Dependencies
- Standard C headers for fixed types/time.
- Implemented by `filesystem.c`, `subvolume.c`, `qgroup.c`, and `errors.c`.
- Export set/versioning enforced by `libbtrfsutil.sym`.

## Integration role
- Primary include for downstream C consumers and Python binding wrappers.
- Provides stable ABI surface while keeping deprecated names usable.

## Risks
- Mixed old/new symbol names can confuse consumers if docs and code usage diverge.
- Header comments note privilege/kernel constraints; ignoring them causes runtime failures despite compile success.

## Study notes
- Use the `*_subvolume_*` and `*_fs_*` canonical names for new code.
- Any API additions require synchronized updates across header, symbols, errors, bindings, and tests.
