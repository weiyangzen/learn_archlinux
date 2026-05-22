# Research: sources/base-system/btrfs-progs/tests/convert-tests/004-ext2-backup-superblock-ranges/hrhdhrh.e2image.raw.xz

## Purpose
Binary test fixture used by btrfs-progs convert test `004-ext2-backup-superblock-ranges` to exercise ext2 backup-superblock migration edge cases during `btrfs-convert` and rollback.

## File Metadata / Provenance
- Path: `sources/base-system/btrfs-progs/tests/convert-tests/004-ext2-backup-superblock-ranges/hrhdhrh.e2image.raw.xz`
- Size: `84,568 bytes`
- Mode: `-rw-r--r--`
- Type: `XZ compressed data, checksum CRC64`
- Compression listing: `1 stream`, compressed `82.6 KiB`, uncompressed `512.0 MiB`, ratio `0.000`
- SHA-256: `49bffc59ab7b444ae4ccf2cc696dfe787d4c8de432a14e907edf98d30de6e8d3`
- Magic/header bytes (first 64): starts with XZ signature `fd 37 7a 58 5a 00`

## Important Symbols / Config
- No source symbols (binary payload).
- Naming convention aligns with sibling fixtures (`drdhdhdrd`, `drdhdhrh`, `hrhdhdrd`, `hrhdhrh`) in the same test directory, implying parameterized ext2 layout variants used by shared harness logic.

## Dependencies
- Indirectly depends on test harness extraction path requiring `xzcat` (declared in the paired `test.sh`).
- Consumed through common convert-test framework (`check_all_images` from shared `common` script).

## Integration Role
- Acts as one of the concrete filesystem images fed into the overridden `check_image()` flow in `test.sh`:
  - pre-check with `e2fsck`
  - convert via `btrfs-convert`
  - validate with `btrfs check` and `dump-super`
  - mount and inspect saved ext2 image
  - rollback (`btrfs-convert -r`) and ext2 re-validation
- Validates that migration handles backup-superblock ranges without corruption/assertions/regressions.

## Risks
- Binary fixture is opaque; accidental regeneration/recompression can silently change semantics.
- Very high compression ratio and large uncompressed size (512 MiB) can increase CI runtime/storage I/O when many fixtures are processed.
- If test harness behavior changes (e.g., extraction tooling), this fixture may become unreadable/unusable without explicit failure diagnostics.

## Study Notes
- Keep hash and size tracked when auditing fixture drift.
- For debugging failures, compare behavior across all four sibling fixture variants in this directory to isolate which superblock-range pattern fails.
