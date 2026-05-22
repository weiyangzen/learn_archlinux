# Research: sources/base-system/btrfs-progs/common/sysfs-utils.h

## Purpose
Defines the exported sysfs helper API used by common and command code.

## Important Symbols/Config
- Open helpers: `sysfs_open_file`, `sysfs_open_file_rw`, `sysfs_open_fsid_file`, `sysfs_open_fsid_file_rw`, `sysfs_open_fsid_dir`.
- Raw I/O helpers: `sysfs_read_file`, `sysfs_write_file`.
- Numeric helpers: `sysfs_read_file_u64`, `sysfs_write_file_u64`, plus FSID-scoped variants.

## Dependencies
- `kerncompat.h` for integer aliases.
- `<stddef.h>` for `size_t`.

## Integration Role
Single header for code that must interact with Btrfs sysfs without duplicating fsid path logic.

## Risks
- API surface assumes caller-managed lifetime for returned fds and negative-errno semantics.
- No explicit thread-safety notes; fd usage is per-call and safe, but shared fd call patterns are caller responsibility.

## Study Notes
This header is intentionally thin; behavior details (offset reset, parse behavior) live in `.c` and should be reviewed before using read/write helpers in performance-sensitive loops.
