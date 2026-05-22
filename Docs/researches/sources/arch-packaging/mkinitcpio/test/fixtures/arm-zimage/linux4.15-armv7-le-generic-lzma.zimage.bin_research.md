# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-le-generic-lzma.zimage.bin

## Purpose
This file is a binary test fixture for `mkinitcpio` ARM zImage parsing/decompression logic. It represents a Linux 4.15, ARMv7, little-endian, generic build with an LZMA-compressed payload, used by tests to validate `decompress_cat`/`_arm_zimage_cat` behavior.

## File Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-le-generic-lzma.zimage.bin`
- Type: `Linux kernel ARM boot executable zImage (little-endian)` (from `file`)
- Size: `151608` bytes
- Mode: `-rw-r--r--`
- SHA-256: `43c3b43fe6b5545d12a145e73aa4070e5ed4394dc4551250619a65d020eb2295`
- Fixture-set provenance: `test/fixtures/arm-zimage/README.adoc` states these `linux-*.zimage.bin` fixtures were generated via a separate `gen-zimage` workflow and have executable machine code replaced with repeating `0xDEADBEEF` to avoid licensing concerns while preserving file structure for parser tests.

## Important Symbols / Config Signals Observed
- Header bytes include ARM zImage markers consumed by `_arm_zimage_cat()`:
  - `0x18286f01` (little-endian header indicator at expected offset)
  - `0x01020304` (CPU endian indicator)
  - `0x45454545` ("have table" indicator used to enforce v4.15+ support)
- Early bytes are mostly `DE AD BE EF`, consistent with documented fixture sanitization strategy.
- Naming encodes test dimensions: `linux4.15` + `armv7` + `le` + `generic` + `lzma`.

## Dependencies
- Runtime/parser dependency: `sources/arch-packaging/mkinitcpio/functions` (`_arm_zimage_cat`, `detect_compression`, `decompress_cat`).
- Test harness dependency: `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` (`@test "decompress_cat ARM zImage"`).
- Fixture baseline dependency: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/image.bin` (expected decompressed output compared via `cmp`).

## Integration Role
- This fixture is one member of a matrix of ARM zImage variants (kernel versions, endianness, compression, thumb2/EFI/zbootrom variants).
- In tests, every `*.zimage.bin` is decompressed and must reproduce the common `image.bin` payload with no stderr output.
- Specifically exercises the LZMA branch for ARM zImage extraction in legacy-supported kernel generation range (v4.15 baseline).

## Risks
- Binary fixtures are opaque to code review; accidental corruption is easy and may silently change coverage intent.
- Renaming or altering naming conventions can break implicit matrix coverage expectations in test loops.
- If parser heuristics in `_arm_zimage_cat()` change (e.g., GOT scanning assumptions), this fixture may stop representing intended edge conditions without obvious source-level cues.

## Study Notes
- `README.adoc` explains that compressed fixture payloads were intentionally kept >=128 KiB compressed to satisfy parser heuristics used in `_arm_zimage_cat()`.
- This file should be treated as immutable test data; updates should be accompanied by checksum updates and explicit rationale tied to parser/test behavior.
