# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-le-generic-thumb2-lz4.zimage.bin

## Purpose
Binary ARM zImage fixture used by `mkinitcpio` tests to validate ARM32 zImage extraction logic in `decompress_cat`/`_arm_zimage_cat`, specifically a Linux 4.17, ARMv7 little-endian, Thumb2, LZ4-compressed variant.

## Readability / Provenance
- File is binary and not suitable for full line-by-line textual review.
- Local type (`file`): `Linux kernel ARM boot executable zImage (little-endian)`.
- Size: `209784` bytes.
- SHA-256: `9ff808f8f74f1cae83377651314321d577d228a749c14a8c652c40384b936cee`.
- Header evidence (`xxd`): contains expected ARM zImage markers used by parser:
  - `0x24`: `18 28 6f 01` (little-endian zImage header indicator)
  - `0x30`: `01 02 03 04` (little-endian CPU indicator)
  - `0x34`: `45 45 45 45` (magic table presence check)
- Embedded strings include Project Gutenberg Frankenstein text, matching fixture set design note in `test/fixtures/arm-zimage/README.adoc`.

## Important Symbols / Config Encoded by Filename
- Kernel version: `linux4.17`
- Architecture/profile: `armv7`
- Endianness: `le`
- ISA mode: `thumb2`
- Compression: `lz4`
- Container kind: `.zimage.bin`

## Dependencies
- Consumed by shell test harness in `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` (`decompress_cat ARM zImage` test loops over all `*.zimage.bin`).
- Parsed by production logic in `sources/arch-packaging/mkinitcpio/functions`:
  - `detect_compression` identifies `ARM zImage` from bytes at offset `0x24`.
  - `decompress_cat` dispatches to `_arm_zimage_cat`.
  - `_arm_zimage_cat` computes payload offset/size heuristically and then re-enters `decompress_cat` for actual compression decoding (LZ4 here via `lz4cat`).
- Fixture equivalence target: output is compared to `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/image.bin`.

## Integration Role
This file is one point in a matrix of fixtures covering kernel versions, endianness, ISA variants, and compression types. It contributes coverage for the ARM zImage heuristic path where offsets/GOT scanning must still locate `input_data_addr` correctly for an LZ4 payload on Linux 4.17 Thumb2 LE.

## Risks
- Heuristic sensitivity: `_arm_zimage_cat` relies on assumptions about GOT values (`<0x20000`) and compressed payload size; unusual kernel/linker layouts could break extraction despite this fixture passing.
- Matrix incompleteness risk: this is representative coverage, not exhaustive for all toolchains/config permutations.
- Binary provenance drift: replacing fixture without preserving encoded header/offset characteristics can silently weaken test intent.

## Study Notes
- `test/fixtures/arm-zimage/README.adoc` explains these fixtures were generated with Linux build tooling plus machine-code replacement (`0xDEADBEEF`) to avoid bundling executable kernel code while preserving file shape.
- The selected `linux4.17` cohort is explicitly included because that generation showed special GOT/value patterns distinct from other versions (except certain LZ4 cases), making it useful for parser robustness.
