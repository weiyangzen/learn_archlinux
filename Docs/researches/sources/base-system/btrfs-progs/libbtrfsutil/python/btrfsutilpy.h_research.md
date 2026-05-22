# Research: sources/base-system/btrfs-progs/libbtrfsutil/python/btrfsutilpy.h

## Purpose
Shared internal header for the Python extension; centralizes object/type declarations, helper structs, and cross-file function prototypes.

## Important Symbols / Config
- `QgroupInherit` wrapper struct with `struct btrfs_util_qgroup_inherit *inherit`.
- Runtime-exposed type declarations:
  - `BtrfsUtilError_type`
  - `SubvolumeInfo_type` / descriptor
  - `SubvolumeIterator_type`
  - `QgroupInherit_type`
- `struct path_arg`: normalized argument carrier for path/fd parsing.
- Utility APIs:
  - `path_converter`, `path_cleanup`
  - `list_from_uint64_array`
  - `SetFromBtrfsUtilError*` helpers
- Public wrapper entry points for filesystem/subvolume methods.

## Dependencies
- Includes CPython C API (`Python.h`, `structmember.h`) and `btrfsutil.h`.
- Consumed by all C units in this directory.

## Integration Role
Defines the extension’s internal ABI across translation units; keeps parser/error/type contracts consistent.

## Risks
- Any signature drift here can silently desynchronize multiple `.c` files.
- `path_arg` ownership semantics must stay consistent with `path_cleanup` to avoid leaks.

## Study Notes
- `allow_fd` in `path_arg` is the policy switch that determines which wrappers accept file descriptors.
