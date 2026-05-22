# Research: sources/base-system/btrfs-progs/image/common.c

## Purpose
Shared low-level helpers for metadump version detection, block checksum updates, backup super writes, and multi-device superblock patching during restore.

## Important Symbols / Config
- `dump_versions[]`: supported image formats.
  - v0: metadata/free-space oriented, `max_pending_size=256K`, sets extra super flags.
  - v1 (guarded by `#if EXPERIMENTAL`): larger pending size (`256M`) for data-dump support.
- `current_version`: selected runtime format after `detect_version()`.
- `detect_version(FILE *in)`: reads first cluster header and selects format by magic.
- `csum_block(u8 *buf, size_t len)`: computes CRC32C into Btrfs checksum field.
- `write_backup_supers(int fd, u8 *buf)`: writes mirrored superblocks at standard mirror offsets.
- `update_disk_super_on_device(...)`: copies/patches super for other device paths in multi-device restore mode.

## Dependencies
- Btrfs internals (`ctree`, `disk-io`, accessors, tree search APIs).
- Device utilities (`device_get_partition_size_fd_stat`).
- CRC32C implementation (`crypto/crc32c.h`).
- Logging/error helpers (`common/messages.h`).
- Image metadata structures (`image/metadump.h`).

## Integration Role
Central utility layer consumed by both CLI/control flow (`main.c`) and restore/create paths. It provides format negotiation and correctness-critical superblock updates.

## Risks
- `update_disk_super_on_device()` opens target with `O_CREAT|O_RDWR` and can create/overwrite files if wrong paths are supplied.
- Several error paths convert/handle negative errno values inconsistently; caller interpretation must remain careful.
- Version detection trusts first block shape; corrupted headers abort early with generic format errors.

## Study Notes
- `detect_version()` rewinds file pointer before returning, so callers can continue from start.
- Backup super writing is bounded by actual device/file size to avoid out-of-range writes.
