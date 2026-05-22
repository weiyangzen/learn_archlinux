# Research: sources/base-system/btrfs-progs/cmds/filesystem-usage.h

## Purpose
Public header for filesystem/device usage accounting helpers and shared data structures.

## Important Symbols / Config
- `struct device_info`:
  - `devid`, `path`, `device_size` (block device size), `size` (filesystem-visible size).
- `struct chunk_info`:
  - grouped by `(type, devid, num_stripes)` with aggregated `size`.
- API:
  - `load_chunk_and_device_info(...)`
  - `print_device_chunks(...)`
  - `print_device_sizes(...)`
  - `dev_to_fsid(...)`.

## Dependencies
- `kernel-shared/uapi/btrfs.h` for constants (`BTRFS_DEVICE_PATH_NAME_MAX` etc.)
- `common/array.h` for dynamic array container contract.

## Integration Role
Shared interface between `filesystem-usage.c` and command modules like `filesystem.c` / `device.c`.

## Risks / Edge Cases
- `path` is fixed-size using kernel UAPI limit; truncation handling must happen before assignment.
- `size` vs `device_size` semantics are easy to confuse in downstream calculations.

## Study Notes
- The tuple-grouping semantics for `chunk_info` are explicitly documented and drive per-device allocation reporting.
