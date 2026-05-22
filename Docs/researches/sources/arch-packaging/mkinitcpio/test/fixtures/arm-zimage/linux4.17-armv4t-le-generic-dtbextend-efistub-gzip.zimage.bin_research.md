# Research: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4t-le-generic-dtbextend-efistub-gzip.zimage.bin`

## File Identity
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4t-le-generic-dtbextend-efistub-gzip.zimage.bin`
- Type: `Linux kernel ARM boot executable zImage (little-endian)` (from `file`)
- Size: `225792` bytes
- SHA-256: `1b3d7a6eb440a1578e9791b663d600de5b1a51a8cce91e1cc8741a2f20a2992a`
- Modified time: `May 22 12:12:29 2026` (local stat output)
- Readability: Binary fixture (not human-readable source code)

## Purpose
- Serves as one ARM32 zImage test fixture in mkinitcpio’s decompression test matrix.
- Specifically validates `decompress_cat` handling of ARM zImage layout for a Linux `4.17`, `armv4t`, little-endian, `dtbextend` + `efistub`, `gzip` variant.

## Important Structure / Signals
- Header bytes include ARM zImage markers consumed by `_arm_zimage_cat`:
  - Endian marker at `0x24`: `18 28 6f 01` (little-endian ARM zImage detection path).
  - CPU endian indicator at `0x30`: `01 02 03 04` (little-endian CPU marker).
  - Table indicator at `0x34`: `45 45 45 45` (`have_table_indicator`, expected for supported kernels >=4.15 in project logic).
- Leading regions contain repeated `0xDEADBEEF` patterns, consistent with fixture generation notes that machine code was intentionally replaced.
- Tail section is zero-padded, consistent with `_arm_zimage_cat` algorithm assumptions (padding then GOT scanning).

## Dependencies and Integration Role
- Consumed indirectly by:
  - `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` (`decompress_cat ARM zImage` test loops over all `*.zimage.bin` fixtures).
  - `sources/arch-packaging/mkinitcpio/functions` via `decompress_cat` -> `_arm_zimage_cat` -> `detect_compression`.
- Expected behavior in tests:
  - Decompressed payload must match `test/fixtures/arm-zimage/image.bin` exactly.
  - stderr should be empty (no parser/decompression errors).

## Provenance and Context
- Fixture set rationale is documented in `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc`:
  - Generated via a dedicated build script across kernel/config matrices.
  - Includes a representative subset rather than all generated files.
  - Uses code-scrubbing (`0xDEADBEEF`) to avoid shipping real executable machine code and reduce licensing/security concerns.
- This file is part of a broad ARM zImage coverage matrix (kernel versions, compression formats, endianness, boot modes).

## Risks
- Tight coupling to `_arm_zimage_cat` heuristics (notably the `<0x20000` GOT-derived `input_data_addr` assumption). Changes in kernel layout could reduce fixture representativeness.
- Binary fixture cannot be meaningfully peer-reviewed line-by-line; trust is mostly in documented generation process and reproducible hashes.
- If fixture corruption occurs, tests may fail non-obviously without hash checks in CI.

## Study Notes
- For debugging failures with this file, inspect `_arm_zimage_cat` offsets and magic checks first (`0x24`, `0x30`, `0x34`, `magic_table_addr`/`piggy_size_addr` path).
- Compare with sibling fixtures of same kernel/config but different compression to isolate decompressor vs parser failures.
- Keeping fixture hashes in research docs helps detect accidental drift in large binary sets.
