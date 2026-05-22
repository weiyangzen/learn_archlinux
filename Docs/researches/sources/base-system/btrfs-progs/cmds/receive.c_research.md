# receive.c Research

## Purpose
Implements `btrfs receive`: applies send streams to a destination mount (or dumps stream metadata), handling subvolume/snapshot creation, inode operations, encoded writes, and final subvolume receive metadata.

## Important Symbols / Config
- Runtime context: `struct btrfs_receive` (fds, root/dest paths, current subvol state, decompression streams, flags).
- Stream operation handlers:
  - subvol/snapshot lifecycle: `process_subvol`, `process_snapshot`, `finish_subvol`
  - inode/path ops: mk*, rename/link/unlink, xattr/chmod/chown/utimes, clone
  - data ops: `process_write`, `process_encoded_write`, `process_fallocate`
- Encoded I/O fallback:
  - direct ioctl `BTRFS_IOC_ENCODED_WRITE`
  - decompression fallback helpers: `decompress_zlib`, optional `decompress_lzo`/`decompress_zstd`
- fs-verity integration (conditional): `process_enable_verity` using `FS_IOC_ENABLE_VERITY`.
- Dispatch table: `static struct btrfs_send_ops send_ops`.
- Entry flow:
  - `do_receive(...)` performs mount/root resolution, stream loop, error threshold handling.
  - `cmd_receive(...)` parses CLI options including `--dump`, `--force-decompress`, `--max-errors`, `--chroot`.

## Dependencies
- send-stream parser/driver: `btrfs_read_and_process_send_stream`
- many ioctls: subvol create/snapshot, clone range, encoded write, received-subvol metadata.
- compression libs: zlib (+ optional lzo/zstd)
- optional fsverity header support (`HAVE_LINUX_FSVERITY_H`).

## Integration Role
- Core receive engine for replication workflows (`btrfs send | btrfs receive`).
- Couples userspace stream decoding to concrete filesystem mutations and read-only finalization semantics.
- Reuses `receive-dump` ops for non-mutating inspection mode.

## Risks
- Very high surface area: path handling, clone parent lookup, compression fallback, and feature-gated behavior.
- Partial-progress failure windows: stream may create objects before later op errors.
- Security/containment concerns if chroot mode is not used when expected.
- Kernel capability mismatches (`encoded_write`, fsverity) trigger fallback or hard failures.

## Study Notes
- Suggested read order: `cmd_receive` -> `do_receive` -> send op callbacks.
- For data corruption/compat issues, focus on `process_encoded_write` and decompression helpers.
- For snapshot parent failures, inspect `search_source_subvol` and root-path adjustment logic.
