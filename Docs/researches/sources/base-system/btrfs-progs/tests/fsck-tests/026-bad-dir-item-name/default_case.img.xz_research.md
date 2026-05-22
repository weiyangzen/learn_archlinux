# Research: sources/base-system/btrfs-progs/tests/fsck-tests/026-bad-dir-item-name/default_case.img.xz

## Purpose
`default_case.img.xz` is the crafted fsck test image payload for case `026-bad-dir-item-name`. It is used to verify that `btrfs check` detects and repairs directory-item name hash corruption.

## File Metadata / Provenance
- Source path: `sources/base-system/btrfs-progs/tests/fsck-tests/026-bad-dir-item-name/default_case.img.xz`
- Size: 1924 bytes (compressed)
- Type: XZ compressed data (CRC64)
- XZ listing: 1 stream, compressed 1924 B, uncompressed 3072 B, ratio 0.626
- SHA-256: `a8a8b0d4fb8551df2dd584df2f1d1f15e6fdec514bdea5bd4297727a5ba4bfec`
- Binary status: non-text filesystem image container; content is not human-readable source.

## Important Symbols / Config Coupling
- Consumed by test harness `extract_image()` in `tests/common` for `*.img.xz`.
- Restored via `btrfs-image -r` to `<image>.restored` if needed.
- Validated by generic `check_image()` flow:
  - expected initial failure: `btrfs check <image>`
  - repair pass: `btrfs check --repair --force <image>`
  - post-repair verification: `btrfs check <image>`
- Runs with `BTRFS_PROGS_DEBUG_STRICT_CHUNK_ALIGNMENT=y` in check phase.

## Dependencies
- Runtime tools: `btrfs`, `btrfs-image`, `xz` (from `extract_image()` path for `.img.xz`).
- Harness scripts: `tests/fsck-tests.sh` (Type-1 image-only case), `tests/common`.

## Integration Role
This image is the core artifact under the case directory without a local `test.sh`, so `fsck-tests.sh` treats the directory as a generic image test and processes this file through the shared corruption-detection-and-repair pipeline.

## Risks
- Behavior sensitivity to `btrfs check` diagnostics/repair logic changes across versions.
- Small handcrafted image may not represent broader real-world corruption patterns.
- If decompression/restore toolchain behavior changes, test can fail for harness reasons rather than fsck correctness.

## Study Notes
`description.txt` documents the intended corruption: a directory item key hash mismatch for name `foor.WvG1c1Td`. This image should therefore produce a deterministic pre-repair fsck failure and successful post-repair check.
