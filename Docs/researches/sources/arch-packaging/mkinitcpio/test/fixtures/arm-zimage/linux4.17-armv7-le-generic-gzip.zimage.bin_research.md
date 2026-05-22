# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-le-generic-gzip.zimage.bin

## File type and provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-le-generic-gzip.zimage.bin`
- Size: `186800` bytes
- Detected type: `Linux kernel ARM boot executable zImage (little-endian)`
- SHA-256: `473c8420b25080bea8ac95fbd5d103cfdf7639165d0a0c8a2669698980da5128`
- Filesystem mtime: `2026-05-22 12:12:29` (local)

## Purpose
- Binary fixture used by mkinitcpio tests to validate ARM zImage payload extraction logic through `decompress_cat`.
- Represents the `linux4.17` + `armv7` + `little-endian` + `gzip` matrix point in the fixture set.

## Important symbols/config context
- No readable source symbols inside this binary; behavior is inferred from nearby test and function code.
- Naming encodes test dimensions:
  - Kernel line: `4.17`
  - ISA/profile: `armv7`
  - Endianness: `le`
  - Compression flavor: `gzip`
- Related logic and assumptions live in:
  - `sources/arch-packaging/mkinitcpio/functions` (`_arm_zimage_cat` heuristics, endianness markers, magic table requirements)
  - `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` (iterates all `*.zimage.bin`, extracts, compares to canonical `image.bin`)
  - `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc` (generation rationale and licensing-safe payload replacement)

## Dependencies
- Test-time consumers depend on shell tooling used by decompression flow (`decompress_cat`, compression readers such as `zcat` for gzip path).
- Fixture interoperability depends on expected ARM zImage structure recognized by `_arm_zimage_cat` in mkinitcpio functions.

## Integration role
- Participates in the batch fixture loop in `decompress_cat ARM zImage` test case.
- Expected outcome: extracted payload must byte-match `test/fixtures/arm-zimage/image.bin` and produce empty stderr.
- Serves as a regression sentinel for one specific compression/architecture/endianness combination among many fixture variants.

## Risks
- Binary fixtures are opaque; accidental corruption is hard to review without checksums.
- Heuristic parsing in `_arm_zimage_cat` (notably GOT/address threshold assumptions) may fail for novel kernel layouts not represented by fixture matrix.
- Large fixture corpus can drift from upstream generator behavior; missing regeneration metadata in-repo can complicate updates.

## Study notes
- Fixture README states binaries were generated via an external `gen-zimage` workflow and machine code was replaced with repeating garbage to avoid license issues while preserving file shape.
- This file is one of a representative subset, not the full generated population; test confidence depends on matrix coverage quality.
- For future maintenance, checksum pinning and documented regeneration command/versioning are key for reproducibility audits.
