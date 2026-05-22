# Research: sources/base-system/btrfs-progs/libbtrfsutil/python/subvolume.c

## Purpose
Implements the bulk of Python bindings for subvolume/query operations and iterator/type abstractions.

## Important Symbols / Config
- Wrapper functions map Python APIs to libbtrfsutil calls:
  - Validation/lookup: `is_subvolume`, `subvolume_id`, `subvolume_path`, `subvolume_info`.
  - Properties/defaults: `get_subvolume_read_only`, `set_subvolume_read_only`, `get_default_subvolume`, `set_default_subvolume`.
  - Lifecycle: `create_subvolume`, `create_snapshot`, `delete_subvolume`, `deleted_subvolumes`.
- `SubvolumeInfo` conversion:
  - `subvolume_info_to_object` builds `PyStructSequence` containing IDs, flags, UUID bytes, transids, and float timestamps.
  - Field metadata in `SubvolumeInfo_fields`/`SubvolumeInfo_desc`.
- `SubvolumeIterator` type:
  - Stores `btrfs_util_subvolume_iterator*` and `info` mode.
  - Supports iteration, `close()`, `fileno()`, context manager methods.
  - `post_order` flag maps to `BTRFS_UTIL_SUBVOLUME_ITERATOR_POST_ORDER`.
- Flag mapping:
  - Snapshot: `BTRFS_UTIL_CREATE_SNAPSHOT_RECURSIVE`, `...READ_ONLY`.
  - Delete: `BTRFS_UTIL_DELETE_SUBVOLUME_RECURSIVE`.

## Dependencies
- Heavily depends on `btrfsutil.h` API families and shared helpers (`path_converter`, `SetFromBtrfsUtilError*`, `list_from_uint64_array`).
- Uses `QgroupInherit_type` from `qgroup.c` for typed optional inheritance objects.

## Integration Role
Core feature implementation file behind most public module methods exposed in `module.c`.

## Risks
- Recursive snapshot/delete semantics are delegated and may be non-atomic from user perspective.
- Iterator methods must guard closed-state correctly (`ValueError` paths) to avoid UAF-style misuse.
- `SubvolumeInfo_desc.n_in_sequence` is set to `14` while 16 fields are populated; verify CPython struct-sequence behavior and intent.

## Study Notes
- `async_` parameters still exist in create wrappers for compatibility, returning `transid` when requested.
- Two-path dispatch (path vs fd) is consistent except operations intentionally forbidding fd destination/path (`allow_fd = false`).
