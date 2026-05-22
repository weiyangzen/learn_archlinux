# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv5-be32-ixp4xx-lzma.zimage.bin

## Purpose
Binary fixture for mkinitcpio ARM zImage regression tests. This sample covers Linux 6.8 + ARMv5 + BE-32 + `ixp4xx` with an LZMA-compressed payload path, ensuring `_arm_zimage_cat()` and `decompress_cat()` can locate and extract `input_data` correctly.

## File Type and Provenance Metadata
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv5-be32-ixp4xx-lzma.zimage.bin`
- Size: `164656` bytes
- Permissions: `-rw-r--r--`
- Modified: `May 22 12:12:29 2026`
- `file(1)`: `Linux kernel ARM boot executable zImage (big-endian)`
- SHA-256: `52e4de053768c5d2d10664745a5406b3cc6c6321032c11732b4ee2ded5eb3582`
- MD5: `ef99ad2c918a7f7bb2816ba7467aad69`
- Header pattern: starts with repeated `0xDEADBEEF` filler, matching fixture-generation notes that code bytes were intentionally replaced.

## Important Symbols / Config Signals
- Filename semantics:
- `linux6.8`: kernel-version cohort used for fixture generation.
- `armv5`: ARMv5 target.
- `be32`: big-endian 32-bit word mode.
- `ixp4xx`: platform/config variant.
- `lzma`: compressed payload type represented by this fixture.
- ARM zImage header indicators observed in bytes:
- `hdr_endian_indicator` at `0x24`: `01 6f 28 18` (big-endian header marker expected by `_arm_zimage_cat`).
- `cpu_endian_indicator` at `0x30`: `04 03 02 01` (big-endian CPU marker).
- `have_table_indicator` at `0x34`: `45 45 45 45` (post-v4.15 magic table support marker).
- `magic_table_addr` bytes at `0x38`: `00 00 53 6c` (`0x536c`), with `ZSLK` magic visible at that table location.
- Likely `input_data_addr` point (`0x5554`) begins with LZMA-aligned bytes `5d 00 00 00 ...`.

## Dependencies and Relationships
- Consumed by test loop in `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` (`decompress_cat ARM zImage`), which processes every `test/fixtures/arm-zimage/*.zimage.bin`.
- Parsed by `_arm_zimage_cat()` in `sources/arch-packaging/mkinitcpio/functions`, including header endianness checks and GOT-based `input_data_addr` heuristic.
- Decompressed output is compared against `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/image.bin` via `cmp`.
- Fixture generation rationale and synthetic-byte policy are documented in `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc`.

## Integration Role
Represents the LZMA branch for a Linux 6.8 ARMv5 BE-32 `ixp4xx` shape. It contributes to matrix coverage that prevents regressions in ARM zImage extraction heuristics (endianness markers, magic-table offsets, and compressed segment location).

## Risks and Maintenance Notes
- Opaque binary artifact: semantic review depends on metadata, hashes, and execution tests rather than source readability.
- Byte-level fragility: any small edit can break deterministic `cmp` assertions in BATS.
- Heuristic-coupling risk: fixture effectiveness depends on `_arm_zimage_cat()` assumptions (notably `<0x20000` GOT threshold); parser changes may require fixture-matrix revalidation.
- Provenance reproducibility matters: README references external generator workflow (`gen-zimage`); regeneration capability should be preserved for long-term trust.

## Study Notes
- This fixture sits in a large curated subset of ARM zImage variants (version, compression, endian, thumb, and boot-style axes).
- The synthetic `0xDEADBEEF` machine-code replacement strategy intentionally minimizes licensing and payload-trust concerns while preserving container layout for parser tests.
- No user-facing runtime integration; impact is on test confidence for mkinitcpio kernel-image handling.
