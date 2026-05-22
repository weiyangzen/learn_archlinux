# Research: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv5-be32-ixp4xx-lzma.zimage.bin`

## Purpose
Binary fixture used by `mkinitcpio` ARM zImage tests to validate parser/extractor behavior against a real-shaped ARM kernel `zImage` in the `v4.15 + ARMv5 + BE-32 + ixp4xx + lzma` variant.

## File Facts
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv5-be32-ixp4xx-lzma.zimage.bin`
- Size: `151696` bytes
- Type (`file`): `Linux kernel ARM boot executable zImage (big-endian)`
- Permissions: `-rw-r--r--`
- Modified: `May 22 12:12:29 2026`
- SHA-256: `9e5f8b3ffd9c299cc011ea693d677b69a787cc51983a535c47e56093be0c3161`
- SHA-1: `c20da4fd5a9c360812c74187b29309f6ffb71095`

## Important Binary Markers / Config Signals
- Filename encodes the key fixture dimensions:
  - `linux4.15` (minimum supported kernel generation in this fixture set)
  - `armv5`
  - `be32` (big-endian BE-32 mode)
  - `ixp4xx` (target family/config flavor)
  - `lzma` (compression algorithm under test)
- First bytes include repeated `0xDEADBEEF`, matching fixture-generation notes that machine code was replaced with marker garbage to avoid bundling executable kernel code while preserving file shape.
- Nearby header-like bytes are present after the marker region, consistent with a structurally valid zImage container for parser tests.

## Dependencies and Provenance
- Fixture family context: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/` contains a matrix over kernel versions, endianness modes, ISA variants, and compression methods.
- Directory README (`README.adoc`) states these zImages were generated via Linux build tooling plus a custom `objcopy` replacement pass, and selected from a much larger generated corpus as a representative subset.
- Test logic dependency (documented in README): ARM zImage test helpers require compressed input at least `128 KiB`; this artifact satisfies that constraint.

## Integration Role
- Acts as a regression anchor for BE-32/LZMA parsing paths in `mkinitcpio` ARM zImage tests.
- Complements sibling fixtures (gzip/lz4/lzo/xz and other arch/endianness modes) to ensure algorithm- and layout-specific offsets/headers are handled correctly.

## Risks
- Binary fixture updates can silently change parser expectations if not pinned by digest checks in tests/review.
- Filename semantics are critical; renaming/misclassification would break matrix coverage assumptions.
- Because payload code is intentionally replaced, this fixture validates structural parsing, not runtime boot correctness.

## Study Notes
- For parser debugging, compare this file against sibling `linux4.15-armv5-be32-ixp4xx-*.zimage.bin` fixtures to isolate compression-specific differences.
- If extraction heuristics fail near lower offsets, inspect early header fields immediately after the `DE AD BE EF` padding region.
