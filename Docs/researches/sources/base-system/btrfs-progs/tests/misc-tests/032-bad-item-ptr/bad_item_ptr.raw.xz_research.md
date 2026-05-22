# Research: sources/base-system/btrfs-progs/tests/misc-tests/032-bad-item-ptr/bad_item_ptr.raw.xz

## Purpose
Binary test fixture used by btrfs-progs misc test `032-bad-item-ptr` to validate behavior on a heavily corrupted Btrfs tree leaf. The goal is regression coverage for issue `#128` (segfault prevention during tree dump and corruption detection).

## File Metadata / Provenance
- Path: `sources/base-system/btrfs-progs/tests/misc-tests/032-bad-item-ptr/bad_item_ptr.raw.xz`
- Size: `21964` bytes
- Type: `XZ compressed data, checksum CRC64`
- Stream stats (`xz -l`): `1` stream, compressed `21.4 KiB`, uncompressed `128.0 MiB`, ratio `0.000`
- SHA-256: `b357f6af419b0d48c1d209ce53c4e947313da41ce0e35bea025a4a32f037270c`
- Last modified (local checkout): `2026-05-22 12:21:01 +0800`

## Dependencies
- Consumed by `check_all_images` from test harness (`tests/common`), which recognizes `*.raw.xz`.
- Requires `xz` at runtime for decompression via `extract_image`.
- Requires btrfs-progs test binaries (`$TOP/btrfs`) for subsequent validation commands.

## Integration Role
- `extract_image` in `tests/common` decompresses `.raw.xz`, renames output to `.raw.restored`, then feeds the restored image into this test's `check_image` function.
- In this specific test, the restored image is checked with:
  - `btrfs inspect-internal dump-tree` (must complete without crash)
  - `btrfs check` (must fail to indicate corruption was detected)

## Risks / Caveats
- Fixture is opaque binary content; semantic corruption details are not self-documenting in file alone.
- Strong dependence on harness behavior (`extract_image`, `check_all_images`) and `xz` availability.
- If fixture is altered or recompressed differently, regression intent may change without obvious script-level diffs.

## Study Notes
- The extremely small compressed size relative to uncompressed (`~128 MiB`) suggests sparse/low-entropy raw image characteristics common in crafted filesystem reproducers.
- Hash should be treated as integrity anchor for future reproducibility checks.
