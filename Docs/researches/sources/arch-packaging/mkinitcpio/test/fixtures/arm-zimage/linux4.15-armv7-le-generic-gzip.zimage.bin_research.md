# Research: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-le-generic-gzip.zimage.bin`

## Purpose
Binary ARM zImage fixture used by mkinitcpio tests to validate ARM32 zImage payload extraction (`decompress_cat` -> `_arm_zimage_cat`) for a Linux 4.15, ARMv7, little-endian, generic, gzip-compressed shape.

## Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-le-generic-gzip.zimage.bin`
- Type: `Linux kernel ARM boot executable zImage (little-endian)` (`file` output)
- Size: `186672` bytes
- SHA-256: `b3c9ed868ab5ed371259260d34d89fc1b9a27634458ff475d03534c996a0d7a3`
- Header bytes (first 64 bytes sampled): repeated `0xDEADBEEF` padding plus ARM zImage-identifying values beginning at offset `0x24`.
- Byte-level context from fixture README: these zImage files are intentionally machine-code-scrubbed with repeated `0xDEADBEEF` and generated from Linux build outputs using a helper script, with payload taken from `image.bin` (public-domain Frankenstein text), to reduce licensing and supply-chain risk in test fixtures.

## Important Symbols / Config Signals
This file is binary; no source symbols are defined in-file. Operationally relevant encoded signals are inferred from filename and header structure:
- `linux4.15`: kernel baseline variant represented in test matrix.
- `armv7` + `le`: ARMv7 little-endian path.
- `generic`: non-zbootrom generic config branch.
- `gzip`: compressed payload branch.
- zImage header markers at offsets used by `_arm_zimage_cat`:
  - `0x24`: header endianness indicator (`0x18286f01` -> little)
  - `0x30`: CPU endianness indicator (`0x01020304` -> little)
  - `0x34`: magic-table indicator (`0x45454545`), required by mkinitcpio logic for v4.15+ support.

## Dependencies
- Consumed by mkinitcpio shell logic in `sources/arch-packaging/mkinitcpio/functions`:
  - `decompress_cat()` dispatches `ARM zImage` to `_arm_zimage_cat`.
  - `_arm_zimage_cat()` parses fixed header offsets, GOT-derived `input_data_addr`, and decompresses extracted payload.
- Exercised by test harness in `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` (`@test "decompress_cat ARM zImage"`), which iterates all `*.zimage.bin` fixtures including this one.
- Expected output is compared byte-for-byte against `test/fixtures/arm-zimage/image.bin`.

## Integration Role
This fixture is one point in the ARM zImage compatibility matrix. Its role is to ensure that the ARM little-endian gzip variant for kernel 4.15 remains parseable by mkinitcpio’s heuristic extractor. It helps guard against regressions in:
- zImage detection routing,
- endianness handling,
- GOT scanning heuristics for `input_data_addr`,
- gzip payload boundary handling near `piggy_size`.

## Risks
- Heuristic coupling risk: `_arm_zimage_cat` relies on GOT-value heuristics (`<0x20000`) and expected header layout; fixture drift may cause false negatives if kernel format conventions change.
- Matrix representativeness risk: this file is one representative sample; passing here does not alone guarantee all historical/edge ARM32 zImage shapes.
- Toolchain reproducibility risk: regeneration requires external generation flow; if regenerated with different toolchains, byte layout may shift while still semantically valid.

## Study Notes
- This fixture is intentionally non-human-readable binary content; full-byte read was validated via cryptographic hash computation.
- Nearby README and tests indicate the fixture set was curated to cover compression methods, endianness variants, thumb2/non-thumb2, zbootrom, and selected kernel versions.
- For future debugging, pair this file with stderr from `decompress_cat` subtests and compare extracted payload to `image.bin` first before inspecting `_arm_zimage_cat` heuristics.
