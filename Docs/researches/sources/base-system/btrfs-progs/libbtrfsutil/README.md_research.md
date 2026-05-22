# Research: sources/base-system/btrfs-progs/libbtrfsutil/README.md

## Purpose
Primary human-facing API guide for C and Python `libbtrfsutil`, including operation semantics, privilege requirements, and extension workflow.

## Important symbols/config
- Error model: `enum btrfs_util_error` + `errno`, with `btrfs_util_strerror()`.
- Filesystem ops: sync/start_sync/wait_sync and `_fd` variants.
- Subvolume ops: validity check, ID/path/info, iterators, create/snapshot/delete (including recursive modes), default subvolume, read-only flags, deleted-subvolume list.
- Qgroup API: create/destroy/add/get group inheritance structures.
- Capability notes: many calls require `CAP_SYS_ADMIN`, with documented kernel >=4.18 unprivileged improvements for some ioctls.
- Development checklist for adding API: update headers, implementations, symbol versions, Python bindings, tests, README.

## Dependencies
- Depends conceptually on `btrfsutil.h` (API contract), `.sym` (ABI), and Python binding sources.
- Maps operations to kernel ioctl capabilities and btrfs-progs CLI equivalents.

## Integration role
- Serves as behavior contract and maintenance process guide across C library and Python wrapper.
- Explains legal/architectural boundary: library exposes filesystem/ioctl operations only (not mkfs/fsck internals).

## Risks
- Example snippets contain minor typo (`btrfs_util_qgroup_inherit_create_`) that can mislead copy-paste users.
- Behavior depends on kernel feature level and mount options; integrations must handle privilege/feature variance.

## Study notes
- Best entry point before touching `subvolume.c` due to privilege/fallback semantics.
- Extension checklist is operationally important for API/ABI stability.
