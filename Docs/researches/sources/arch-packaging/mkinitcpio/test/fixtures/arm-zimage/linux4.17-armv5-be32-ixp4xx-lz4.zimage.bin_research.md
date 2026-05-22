# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv5-be32-ixp4xx-lz4.zimage.bin

## File Classification
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv5-be32-ixp4xx-lz4.zimage.bin`
- Type: Linux kernel ARM boot executable zImage (big-endian) (`file` output)
- Size: 219848 bytes
- Last modified: 2026-05-22 12:12:29 (local stat timestamp)
- Readability: Binary fixture; not suitable for line-by-line source review

## Purpose
This fixture represents a Linux 4.17 ARMv5 BE-32 IXP4xx zImage using LZ4 payload compression. It is part of mkinitcpio test data used to validate robust ARM zImage payload extraction and decompression behavior across architecture/endian/compression variants.

## Important Symbols / Config Signals
- Encoded dimensions are in filename:
- `linux4.17`: kernel version family under test.
- `armv5`: architecture target.
- `be32`: big-endian BE-32 mode.
- `ixp4xx`: platform/config family.
- `lz4`: compressed payload format expected by decompression path.
- Binary header bytes include repeated `0xDEADBEEF` patterns and zImage-like structure markers, consistent with repository fixture-generation notes.

## Dependencies
- Consumed by test harness in `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` (`decompress_cat ARM zImage` case iterates all `*.zimage.bin`).
- Semantically paired with canonical expected payload `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/image.bin` for byte-for-byte comparison after `decompress_cat`.
- Fixture provenance documented in `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc`.

## Integration Role
Within the ARM zImage matrix, this file specifically exercises the LZ4 branch for a BE-32 ARMv5 configuration on kernel 4.17. The test expects:
- `decompress_cat` succeeds.
- Output equals shared `image.bin` payload.
- No stderr noise.
This helps guard against regressions in compression detection and ARM zImage payload-offset handling for this variant.

## Risks
- High fixture coupling: if parser assumptions change (offset scanning, GOT heuristics, compression signatures), this test can fail even when behavior change is intentional.
- Opaque artifact risk: binary fixtures are hard to audit manually; provenance trust relies on README process and deterministic generation practices.
- Coverage boundary: one matrix point cannot prove all BE-32/LZ4 corner cases; it contributes to, but does not replace, broader fixture matrix confidence.

## Study Notes
- Nearby README indicates fixtures were generated via Linux build workflows and modified to avoid shipping meaningful executable code, prioritizing file-shape realism.
- This specific artifact sits in a representative subset from a much larger generation set, selected to preserve behavioral coverage while keeping repository size manageable.
