# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4-le-sa1100-zbootrom-lz4.zimage.bin

## Purpose
Binary ARM zImage fixture used by `mkinitcpio` tests to validate ARM self-decompressing kernel handling, specifically the `v4.17 + ARMv4 + little-endian + sa1100 zbootrom + lz4` variant.

## File Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4-le-sa1100-zbootrom-lz4.zimage.bin`
- Size: `221488 bytes`
- Type (`file`): `Linux kernel ARM boot executable zImage (little-endian)`
- SHA-256: `c4f9ed9a5a00e6ef37a9e1449b0d3d33f329d35ac946aea558051f9502e3f834`
- Header sample (`xxd`): starts with repeated `DE AD BE EF`; at offset `0x24` includes `18 28 6f 01` (ARM zImage little-endian indicator), plus `01 02 03 04` and `45 45 45 45` values expected by parser heuristics.
- Embedded payload indicators (`strings`): includes Project Gutenberg Frankenstein text fragments, matching fixture-generation notes.

## Important Symbols / Config Coupling
- Naming encodes scenario dimensions: `linux4.17`, `armv4`, `le`, `sa1100`, `zbootrom`, `lz4`.
- Consumed through `decompress_cat` -> `_arm_zimage_cat` in `sources/arch-packaging/mkinitcpio/functions`.
- Relevant parser constants and checks in `_arm_zimage_cat`:
  - Header endian marker at `0x24` (`18286f01` / `016f2818`)
  - CPU endian marker at `0x30`
  - Table indicator at `0x34` must be `45454545`
  - GOT scan heuristic for `input_data_addr < 0x20000`
- Compression detection path uses `detect_compression`; for this fixture path should resolve to ARM zImage then inner `lz4` payload.

## Dependencies
- Runtime tools used by code paths under test: `od`, `tail`, `head`, `xargs`, `lz4cat`.
- Test harness: Bats tests in `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` iterate all `*.zimage.bin` fixtures and compare decompressed output to `test/fixtures/arm-zimage/image.bin`.
- Fixture family documentation: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc`.

## Integration Role
- This file is one matrix member in the ARM zImage fixture set (kernel versions, endianness, architecture variants, and compression methods).
- It contributes coverage for a known-important `v4.17` case called out in README due to GOT/layout differences versus `v4.15` and `v6.8`.
- Validates that `mkinitcpio` ARM zImage extraction logic can recover the canonical `image.bin` payload with no stderr output.

## Risks
- Heuristic sensitivity: `_arm_zimage_cat` relies on GOT scanning and `<0x20000` threshold; parser regressions could silently break only subset fixtures like this one.
- Tooling dependency risk: missing/changed `lz4cat` behavior can fail decompression tests unrelated to parser logic.
- Binary fixture drift risk: replacing binary without preserving structural markers (endianness/table/GOT layout) may reduce intended coverage while tests still appear broad.

## Study Notes
- Fixture README states generator replaced machine code with repeated `0xDEADBEEF` to avoid license issues and keep structure-focused test data.
- README also documents that only a representative subset of a much larger generated corpus is committed; this file is part of that curated subset.
