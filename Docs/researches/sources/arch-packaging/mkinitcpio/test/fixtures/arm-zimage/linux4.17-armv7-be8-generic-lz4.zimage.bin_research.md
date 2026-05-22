# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-lz4.zimage.bin

## Purpose
Binary ARM zImage fixture used by mkinitcpio tests to validate `decompress_cat` / `_arm_zimage_cat` handling for ARM32 self-decompressing kernels. This specific sample represents a Linux 4.17, ARMv7, BE-8, generic build with LZ4 payload encoding.

## File Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-lz4.zimage.bin`
- Size: `214424` bytes
- Type (`file`): `Linux kernel ARM boot executable zImage (big-endian)`
- SHA-256: `db4c35a8ad6b099e63028830c35f6cdf300c0e17a460023e3ef0999c182ed413`
- SHA-1: `01835d94372ae6d87c628a60bd2fcfab9698bfe1`
- Fixture family context: one item in `test/fixtures/arm-zimage/*.zimage.bin` matrix spanning kernel versions, endianness, ARM variants, thumb2, and compression methods.

## Important Symbols / Structural Signals
- ARM zImage magic marker present at header offset `0x24`: bytes correspond to big-endian indicator (`0x016f2818`).
- Endianness signal at offset `0x30`: `0x01020304` (CPU endian indicator consumed by parser logic).
- Table-availability marker at offset `0x34`: `0x45454545` (required by `_arm_zimage_cat` for supported-generation images).
- Offset word at `0x38` observed as `0x00004360` (used by parser as magic table address input).
- Non-code regions include repeated `0xDEADBEEF` patterns and embedded text strings from Project Gutenberg Frankenstein content, aligning with fixture-generation notes that executable code was replaced to avoid licensing/supply-chain concerns while preserving file shape.

## Dependencies and Integration Role
- Consumed by test loop in `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` (`decompress_cat ARM zImage` test).
- Parser path in `sources/arch-packaging/mkinitcpio/functions`:
  - `detect_compression` identifies `ARM zImage` via header bytes.
  - `decompress_cat` dispatches to `_arm_zimage_cat`.
  - `_arm_zimage_cat` derives payload boundaries heuristically from header + GOT values, then recursively calls `decompress_cat` for final extraction.
- Expected behavior in tests: decompressed output must match `test/fixtures/arm-zimage/image.bin` exactly; stderr expected empty.

## Risks / Fragility
- Heuristic dependence: `_arm_zimage_cat` relies on GOT scanning and `<0x20000` threshold assumptions; unusual future kernels/toolchains could move boundaries and break detection.
- Tooling portability: parser implementation depends on GNU-style coreutils behavior (`od`, `tail`, etc.); non-GNU environments may not match test/runtime assumptions.
- Binary fixture opacity: accidental corruption is hard to review by diff; checksum tracking is important for integrity.

## Study Notes
- `README.adoc` in the same fixture directory documents why these files exist, how they were generated, and why this Linux 4.17 subset is retained (notably for distinctive low-address GOT behavior in many 4.17 variants).
- This file is one of the BE-8 + LZ4 coverage points used to keep ARM zImage decompression logic tested across endianness/compression combinations.
