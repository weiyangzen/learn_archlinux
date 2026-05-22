# Research: sources/base-system/btrfs-progs/image/common.h

## Purpose
Public declaration header for cross-file image utilities used by create/restore/CLI flows.

## Important Symbols / Config
- Forward declaration: `struct btrfs_fs_info`.
- APIs:
  - `void csum_block(u8 *buf, size_t len);`
  - `int detect_version(FILE *in);`
  - `int update_disk_super_on_device(struct btrfs_fs_info *info, const char *other_dev, u64 cur_devid);`
  - `void write_backup_supers(int fd, u8 *buf);`

## Dependencies
- `kerncompat.h` for fixed-width/kernel-compatible types.
- `stdio.h` for `FILE`.

## Integration Role
Defines common interface boundary between `common.c` and consumers (`main.c`, `image-create.c`, `image-restore.c`).

## Risks
- No contract docs for ownership/lifetime/error encoding in this header; users rely on source behavior.

## Study Notes
- Minimal interface; all complexity resides in implementation and Btrfs helpers.
