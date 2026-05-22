# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-le-generic-lzma.zimage.bin

## Purpose
Binary ARM zImage fixture used by mkinitcpio tests to validate `decompress_cat` and ARM zImage parsing paths (specifically ARMv7 little-endian + LZMA compressed payload handling).

## Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-le-generic-lzma.zimage.bin`
- Size: 151,704 bytes
- File type (`file`): `Linux kernel ARM boot executable zImage (little-endian)`
- SHA-256: `01daa5e881a22932174cddef5fb694434cb0d78b81619ca706e1369566a7c359`
- Mtime: `2026-05-22 12:12:29 +0800`

## Binary Characteristics Observed
- Header region includes ARM zImage indicators used by parser logic:
  - `0x18286f01` (little-endian header marker at expected offset)
  - `0x01020304` (CPU endian marker)
  - `0x45454545` (table indicator for supported/modern format)
- Large repeated `0xDEADBEEF` byte patterns are present in code regions, consistent with fixture-generation sanitization notes.
- Tail region contains structured non-zero values and zero padding consistent with zImage trailer/GOT/piggy-size heuristics consumed by `_arm_zimage_cat()`.

## Important Symbols / Config / Data Contracts
- Naming encodes test matrix dimensions:
  - Kernel series: `linux4.17`
  - Arch/ISA profile: `armv7`
  - Endianness: `le`
  - Config profile: `generic`
  - Compression: `lzma`
- Behavioral contract: decompressing this fixture should recover `test/fixtures/arm-zimage/image.bin` in the Bats test loop.

## Dependencies
- Consumed by mkinitcpio shell logic in `sources/arch-packaging/mkinitcpio/functions` via:
  - `decompress_cat()`
  - `_arm_zimage_cat()`
  - `detect_compression()`
- Verified by test harness in `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` (`@test "decompress_cat ARM zImage"`).
- Fixture-set context documented in `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc`.

## Integration Role
Represents one point in the fixture matrix used to regression-test ARM zImage extraction heuristics across kernel versions, endianness variants, instruction-set variants (thumb/non-thumb in other files), and compression methods. This file specifically exercises the LZMA path for Linux 4.17 ARMv7 LE generic layout.

## Risks
- Binary fixture is opaque; accidental corruption may only surface at runtime test failure.
- Heuristic extraction (`input_data_addr < 0x20000`) is version/layout-sensitive; this fixture helps detect drift, but cannot guarantee coverage for all future kernel link layouts.
- Because contents are synthetic/sanitized, real-world edge cases beyond represented matrix dimensions may still be missed.

## Study Notes
- Fixture README states binaries were generated from Linux builds with code replaced by garbage (`0xDEADBEEF`) to reduce licensing/security concerns while preserving file shape.
- The matrix intentionally includes `v4.17` because it has distinctive early GOT value behavior relevant to parser robustness.
