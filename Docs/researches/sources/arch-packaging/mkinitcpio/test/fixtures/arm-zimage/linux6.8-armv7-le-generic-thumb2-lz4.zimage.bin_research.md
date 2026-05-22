# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv7-le-generic-thumb2-lz4.zimage.bin

## Purpose
Binary test fixture representing an ARM32 Linux `zImage` variant (`linux6.8`, `armv7`, little-endian, `thumb2`, `lz4`). It is consumed by mkinitcpio tests to validate `_arm_zimage_cat()`/`decompress_cat` extraction logic across ARM zImage header/GOT heuristics.

## File Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv7-le-generic-thumb2-lz4.zimage.bin`
- Size: `214832` bytes
- Type (`file`): `Linux kernel ARM boot executable zImage (little-endian)`
- Mode/mtime: `-rw-r--r--`, mtime `2026-05-22 12:12:29 +0800`
- SHA-256: `6ca187cc68b4ca1ed07a8d42839db3a092b5bf8286c94eb2563397dc68dc3174`
- MD5: `1e21a4636d56f16b9c39e0d022add0a8`

## Important Binary Signals
- Header bytes include ARM zImage indicators expected by `_arm_zimage_cat()`:
  - `0x24`: `18 28 6f 01` (little-endian header marker)
  - `0x30`: `01 02 03 04` (little-endian CPU marker)
  - `0x34`: `45 45 45 45` (table-present marker used by mkinitcpio check)
- Early file content includes repeated `DE AD BE EF`, consistent with fixture-generation notes that code sections are replaced with sentinel garbage.
- `strings` reveals embedded Project Gutenberg Frankenstein text payload, matching fixture design documented in `test/fixtures/arm-zimage/README.adoc`.

## Dependencies
- Runtime test tooling: `decompress_cat` -> `_arm_zimage_cat` in `sources/arch-packaging/mkinitcpio/functions`.
- Test harness: Bats case `decompress_cat ARM zImage` in `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` loops over `*.zimage.bin` fixtures and compares extracted payload with `test/fixtures/arm-zimage/image.bin`.
- External decompression utility chain is indirectly relevant (`lz4cat` etc.) once payload boundaries are found.

## Integration Role
- Part of a representative ARM zImage fixture matrix under `test/fixtures/arm-zimage/`.
- Specifically exercises little-endian + thumb2 + lz4 branch characteristics in mkinitcpio’s ARM zImage extraction heuristic.
- Guards against regressions in header parsing, GOT scanning, and payload slicing used to feed downstream decompression.

## Risks
- Heuristic sensitivity: `_arm_zimage_cat()` assumes `input_data_addr < 0x20000`; future kernel layout drift could break extraction for edge builds.
- Fixture realism tradeoff: intentional machine-code replacement (`DEADBEEF`) preserves structure but may miss behavior tied to real instruction streams.
- Toolchain variance: if generated fixture format changes (or if `README` assumptions age), tests may fail despite valid kernels.

## Study Notes
- Companion context: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc` explains why public-domain text payloads are used (size/licensing) and why only a subset of generated zImages is committed.
- The fixture appears intentionally non-sensitive and provenance-conscious (public text payload + obfuscated code areas).
