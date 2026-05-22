# Research: sources/arch-packaging/archinstall/archinstall/lib/disk/utils.py

## Purpose
Low-level disk utility helpers: `lsblk` parsing, mountpoint/device lookup, udev synchronization, mount/umount/swap command wrappers.

## Important Symbols / Config
- `LsblkOutput(BaseModel)` with `blockdevices: list[LsblkInfo]`.
- Core readers:
  - `_fetch_lsblk_info()` builds `lsblk --json --bytes --output ...`
  - `get_lsblk_info()`, `get_all_lsblk_info()`, `get_lsblk_output()`
  - `find_lsblk_info()`, `get_lsblk_by_mountpoint()`
- Device identity helper: `get_unique_path_for_device()` prefers `wwn-` / `nvme-eui.*` symlinks.
- Runtime ops: `udev_sync()`, `mount()`, `umount()`, `swapon()`.

## Dependencies
- Uses `SysCommand` command wrapper and `LsblkInfo` model field schema.
- Error/logging types: `DiskError`, `SysCallError`, `debug/info/warn`.
- Filesystem path utilities from `pathlib`.

## Integration Role
- Shared infrastructure module consumed by `device_handler`, `luks`, and `lvm` paths.
- Provides a typed view of block topology used for safety checks (already mounted, children, parents, UUID context).
- Centralizes shell command error translation for mount-related operations.

## Risks
- Correctness depends on `lsblk` JSON schema compatibility with `LsblkInfo.fields()`.
- Mutable default argument `options: list[str] = []` in `mount()` is a latent pattern risk.
- `umount()` calls `get_lsblk_info(mountpoint)` for either device path or mount path; behavior is command-dependent and may vary.

## Study Notes
- `_fetch_lsblk_info()` preserves raw output (`remove_cr=False`) to support parser expectations.
- `disk_layouts()` is a convenience JSON dump used for diagnostics.
- Command construction supports reverse lookup (`--inverse`) and full path mode (`--paths`) for richer topology queries.
