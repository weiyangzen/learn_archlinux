# Research: `sources/base-system/btrfs-progs/tests/fsck-tests/027-bad-extent-inline-ref-type/bad-extent-inline-ref-type.raw.xz`

## Purpose
Binary fsck fixture for btrfs-progs test case `027-bad-extent-inline-ref-type`. It is crafted input data used to validate `btrfs check` corruption detection and repair behavior, not executable source.

## Metadata / Provenance
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/027-bad-extent-inline-ref-type/bad-extent-inline-ref-type.raw.xz`
- Size: `17144` bytes
- Type (`file`): `XZ compressed data, checksum CRC64`
- XZ container (`xz -lv`): 1 stream, 1 block, compressed `17144 B`, uncompressed `104857600 B` (100 MiB)
- SHA-256: `ee97e39a6959b807ecb0b0f53e65af8cd0aff96a20129932fc95247cb3e4b506`
- Byte probe (decompressed stream): zeros at offset `0x0`; Btrfs magic `_BHRfS_M` visible at superblock region (`64 KiB` offset), consistent with a raw Btrfs image.
- Directory context: this fixture is the only file in its test-case directory (no local `test.sh`).

## Important Symbols / Config
Behavior is defined by shared harness code rather than symbols inside this binary:
- `tests/fsck-tests.sh`:
  - Discovers each `fsck-tests/*` directory.
  - Runs `check_all_images` when no `test.sh` exists.
- `tests/common`:
  - `extract_image`: for `*.raw.xz`, runs `xz --decompress --keep --force`, then renames decompressed file to `*.raw.restored`.
  - `check_image`: expects initial `btrfs check` failure, then runs `btrfs check --repair --force`, then final clean `btrfs check`.
  - Sets `BTRFS_PROGS_DEBUG_STRICT_CHUNK_ALIGNMENT=y` for initial corruption-detection pass.

## Dependencies
- `xz` for fixture decompression.
- `btrfs` binary under test (`$TOP/btrfs`) for `check` and `check --repair --force`.
- Harness scripts: `tests/fsck-tests.sh`, `tests/common`.
- Harness prereqs also include `btrfs-image`, `btrfs-corrupt-block`, `btrfstune`.

## Integration Role
- Acts as canonical regression corpus input for fsck case 027.
- Participates in default Type-1 fsck test flow (`check_all_images -> extract_image -> check_image`) because the case has no override script.
- Validates that corruption in extent inline-ref typing is both detected and repairable without regressing follow-up consistency checks.

## Risks
- Opaque binary corpus: corruption intent details are not self-documented in this directory.
- Very high compression ratio can hide real runtime/storage footprint (100 MiB working image).
- If XZ extraction or shared harness semantics change, failures may occur before the intended fsck logic is exercised.

## Study Notes
- Treat fixture as immutable unless regenerated from known upstream process.
- For failure triage, inspect `tests/common` helpers (`extract_image`, `check_image`, `check_all_images`) first, then examine `fsck-tests-results.txt`.
- Re-verify file integrity with size + SHA-256 before deeper debugging.
