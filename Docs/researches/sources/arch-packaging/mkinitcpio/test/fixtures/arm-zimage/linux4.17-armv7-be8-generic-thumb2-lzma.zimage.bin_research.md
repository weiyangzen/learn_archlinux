# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-thumb2-lzma.zimage.bin

## Purpose
Binary ARM zImage fixture used by mkinitcpio tests to validate ARM-specific payload location heuristics and decompression flow in `decompress_cat`. This sample covers a Linux 4.17, ARMv7, BE-8, Thumb2, LZMA-compressed kernel container path.

## File Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-thumb2-lzma.zimage.bin`
- Size: `149784` bytes
- Mode: `-rw-r--r--`
- Workspace mtime: `May 22 12:12:29 2026`
- Detected type (`file`): `Linux kernel ARM boot executable zImage (big-endian)`
- SHA-256: `7ab8d4217eac56c1db1f219b66ee0f97e7a417f9324a0ca06f575ceb0225b220`
- Header bytes show expected ARM zImage markers and intentional synthetic-code pattern (`DE AD BE EF`) described by fixture docs.

## Important Symbols / Config Signals
- Encoded in filename:
  - `linux4.17`: kernel generation selected because this series exercises tricky early-GOT values in parser tests.
  - `armv7`: ARM32 architecture variant.
  - `be8`: BE-8 CPU endianness case (distinct from BE-32 and LE fixtures).
  - `generic-thumb2`: generic config with Thumb2 enabled.
  - `lzma`: compressed payload algorithm under test.
- ARM zImage parsing expectations tied to `_arm_zimage_cat` in `sources/arch-packaging/mkinitcpio/functions`:
  - Header endian indicator at `0x24`.
  - CPU endian indicator at `0x30`.
  - table presence marker (`0x45454545`) at `0x34`.
  - GOT scan heuristic for `input_data_addr < 0x20000`.

## Dependencies
- Test harness: `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` iterates all `test/fixtures/arm-zimage/*.zimage.bin` files and runs `decompress_cat` against each.
- Expected payload comparator: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/image.bin`.
- Fixture provenance and generation constraints: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc`.

## Integration Role
- Participates in matrix-based regression coverage for ARM zImage support added in mkinitcpio.
- Specifically validates combined behavior for BE-8 + Thumb2 + LZMA in the 4.17 lineage, which the fixture README calls out as useful for stressing non-trivial GOT patterns.
- Ensures `decompress_cat` extracts exactly the canonical payload (`image.bin`) with no stderr noise under this architecture/compression combination.

## Risks
- Binary fixture is opaque; subtle corruption may not be obvious outside checksum/type checks.
- Test coupling to filename glob means accidental rename/removal reduces matrix coverage silently at review time.
- `_arm_zimage_cat` relies on heuristics (not full ELF-like metadata parsing); future kernel layout shifts could invalidate representativeness of older fixtures.

## Study Notes
- Fixture README states generated zImages had machine code replaced with repeated garbage bytes to avoid licensing issues while preserving structural layout; this file’s leading bytes match that model.
- Size (~146 KiB) is consistent with README guidance that compressed payload should remain above 128 KiB to exercise parser assumptions.
- This file should be treated as immutable test data; if regeneration is needed, keep checksum/provenance metadata alongside updates for auditability.
