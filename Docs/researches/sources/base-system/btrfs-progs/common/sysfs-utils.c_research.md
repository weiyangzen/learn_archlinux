# Research: sources/base-system/btrfs-progs/common/sysfs-utils.c

## Purpose
Provides low-level helpers to open/read/write Btrfs sysfs nodes globally (`/sys/fs/btrfs/...`) and per-filesystem (`/sys/fs/btrfs/<fsid>/...`).

## Important Symbols/Config
- `sysfs_open_fsid_file_flags`, `sysfs_open_file_flags`: core path-building + `open` wrappers returning fd or negative errno.
- `sysfs_open_fsid_file[_rw]`, `sysfs_open_file[_rw]`: typed read-only/read-write entry points.
- `sysfs_open_fsid_dir(...)`: opens directory node with `O_DIRECTORY`.
- `sysfs_read_file(...)`, `sysfs_write_file(...)`: reset file offset (`lseek(..., SEEK_SET)`) before I/O.
- `sysfs_read/write_*_u64`: convert numeric sysfs values through temporary string buffers.

## Dependencies
- `get_fsid_fd` from `common/utils.h` to discover filesystem identity.
- `path_cat_out` / `path_cat3_out` from `common/path-utils.h` to avoid path overflow.
- `uuid_unparse` from `libuuid`.

## Integration Role
Acts as the common adapter between higher-level operations (exclusive-op checks, feature toggles, tunables) and sysfs textual files.

## Risks
- `sysfs_read_file_u64`/`sysfs_read_fsid_file_u64` set `ret = -errno` after `strtoull`; success becomes `0`, parse anomalies without `errno` can pass silently.
- No retries for transient sysfs races.
- Write helpers assume formatted number fits fixed 32-byte local buffer.

## Study Notes
Negative errno convention is consistent and important; callers should never mix with positive `errno` style.
