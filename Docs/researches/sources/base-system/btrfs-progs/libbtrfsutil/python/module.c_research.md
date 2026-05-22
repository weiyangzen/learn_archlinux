# Research: sources/base-system/btrfs-progs/libbtrfsutil/python/module.c

## Purpose
Defines module-wide glue: generic argument conversion utilities, method table registration, and module/type initialization.

## Important Symbols / Config
- `path_converter`:
  - Accepts fd via `PyIndex_Check` when `allow_fd` true.
  - Converts path-like objects through `PyUnicode_FSConverter`.
  - Enforces fd non-negative and `<= INT_MAX`.
- `path_cleanup` handles owned references (`bytes`, original object).
- `list_from_uint64_array` converts C arrays to Python lists.
- `btrfsutil_methods[]` registers all callable APIs plus aliases (filesystem, subvolume, deletion, etc.).
- `PyInit_btrfsutil`:
  - Sets `BtrfsUtilError_type.tp_base = PyExc_OSError`.
  - Initializes `SubvolumeInfo`, `SubvolumeIterator`, `QgroupInherit` types.
  - Adds module constants via generated `add_module_constants`.

## Dependencies
- Depends on wrappers implemented in `filesystem.c`, `subvolume.c`, `qgroup.c`, `error.c`.
- Expects generated `constants.c` function from `setup.py` build step.

## Integration Role
Acts as the extension entry point and exported API surface definition for Python users.

## Risks
- Alias-heavy API table increases maintenance cost; docs/tests must track naming parity.
- Any regression in `path_converter` affects nearly every public function.

## Study Notes
- A disabled legacy `fd_converter` block (`#if 0`) indicates migration to unified path/fd conversion with a single helper.
