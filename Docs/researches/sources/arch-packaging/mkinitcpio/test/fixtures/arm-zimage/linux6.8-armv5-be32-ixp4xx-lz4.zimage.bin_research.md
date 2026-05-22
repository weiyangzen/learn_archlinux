# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv5-be32-ixp4xx-lz4.zimage.bin

## File identity
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv5-be32-ixp4xx-lz4.zimage.bin`
- Type: Linux kernel ARM boot executable zImage (big-endian) (`file` output)
- Size: 228272 bytes
- Mode: `-rw-r--r--`
- Last modified: 2026-05-22 12:12:29 (local stat timestamp)
- Readability: binary fixture (not human-readable source)

## Purpose
This fixture is a test artifact for mkinitcpio ARM zImage extraction. It represents a Linux 6.8 ARMv5 BE-32 IXP4xx zImage with LZ4-compressed payload and is used to validate extraction behavior in test runs.

## Important symbols/config signals
- Filename encodes the test dimensions:
  - `linux6.8` (kernel series)
  - `armv5` (CPU generation)
  - `be32` (big-endian 32-bit ARM mode)
  - `ixp4xx` (platform profile)
  - `lz4` (payload compression)
- Header bytes sampled from the file include values that match `_arm_zimage_cat` checks:
  - Header endian marker `016f2818` (big-endian table)
  - CPU endian marker `04030201` (big-endian CPU byte order)
  - Table-present marker `45454545`
- Large `0xDEADBEEF` regions are present, consistent with sanitized fixture generation in the local fixture README.

## Dependencies and consumers
- Consumed by `decompress_cat` logic in `sources/arch-packaging/mkinitcpio/functions`, specifically `_arm_zimage_cat`.
- Exercised by `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` test: `decompress_cat ARM zImage`, which iterates over all `*.zimage.bin` fixtures.
- Output from decompression is compared to `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/image.bin` via `cmp`, and stderr is expected to be empty.

## Integration role
This fixture contributes one compatibility point in the ARM zImage matrix (kernel version, endianness, platform, compression). It ensures BE-32 + LZ4 behavior remains stable under mkinitcpio’s heuristic parsing of ARM zImage layout.

## Risks
- Heuristic parsing risk: `_arm_zimage_cat` relies on assumptions such as GOT value thresholds (`< 0x20000`); future kernel layout shifts could break detection.
- Coverage drift risk: if support boundaries or parser assumptions change, this artifact may stop representing the most failure-prone edge.
- Binary review limitation: correctness depends on provenance and tests because content is not line-reviewable like source code.

## Study notes
- Fixture provenance and design rationale are documented in `test/fixtures/arm-zimage/README.adoc`.
- The same directory contains many variant zImage fixtures; this file specifically covers a modern-kernel BE-32 + LZ4 path.
- For regression triage, run the ARM zImage BATS case and inspect per-subtest stderr/output artifacts.
