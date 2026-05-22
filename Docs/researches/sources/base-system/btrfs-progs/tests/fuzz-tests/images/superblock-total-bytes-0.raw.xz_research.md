# Research: sources/base-system/btrfs-progs/tests/fuzz-tests/images/superblock-total-bytes-0.raw.xz

## Purpose
Compressed raw fuzz artifact used by Btrfs fuzz-tests to validate handling of a filesystem image associated with `superblock total_bytes == 0` corruption.

## Important symbols/config
- File type: `XZ compressed data, checksum CRC64`
- Compressed size: `41424` bytes
- Uncompressed size (from `xz -lv`): `268435456` bytes (`256 MiB`)
- SHA-256: `976a407e897a47a8c875c46a363e81c0a0aaae834267063f4c97ddc1b96aa615`
- Sibling provenance text: `superblock-total-bytes-0.raw.txt`

## Dependencies
- Exercised indirectly by fuzz test scripts:
  - `tests/fuzz-tests/001-simple-check-unmounted/test.sh`
  - `tests/fuzz-tests/002-simple-image/test.sh`
  - `tests/fuzz-tests/003-multi-check-unmounted/test.sh`
  - `tests/fuzz-tests/004-simple-dump-tree/test.sh`
  - `tests/fuzz-tests/005-simple-dump-super/test.sh`
  - `tests/fuzz-tests/006-simple-tree-stats/test.sh`
  - `tests/fuzz-tests/007-simple-super-recover/test.sh`
  - `tests/fuzz-tests/008-simple-chunk-recover/test.sh`
  - `tests/fuzz-tests/009-simple-zero-log/test.sh`
- Requires `xz` decompression and Btrfs test tooling/runtime.

## Integration role
Binary corpus member in `tests/fuzz-tests/images`. `check_all_images` scans this directory and routes each image through multiple `btrfs` command surfaces, guarding against crashes/regressions in parsing, checking, and rescue code paths.

## Risks
- Large uncompressed footprint (256 MiB) can impact CI I/O if expanded repeatedly.
- Binary-only semantics are opaque without matching `.txt`; provenance loss risk if detached.
- Corrupt-on-purpose image can trigger high-cost code paths or hangs if protective checks regress.

## Study notes
- Compression ratio is extremely high, consistent with sparse/raw test images.
- The `.txt` companion indicates this specimen historically hit an assert in kernel Btrfs inode/writeback logic.
- Treat as immutable regression asset; modifications should be accompanied by updated provenance text.
