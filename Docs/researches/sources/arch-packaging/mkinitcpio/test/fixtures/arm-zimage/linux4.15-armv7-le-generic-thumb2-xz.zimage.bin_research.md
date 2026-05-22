# Research: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-le-generic-thumb2-xz.zimage.bin`

## Purpose
Binary fixture for `mkinitcpio` test coverage of ARM `zImage` extraction/parsing in the `linux4.15 + armv7 + little-endian + thumb2 + xz` variant.

## File Facts (Metadata / Provenance)
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-le-generic-thumb2-xz.zimage.bin`
- Size: `154256` bytes
- Type (`file`): `Linux kernel ARM boot executable zImage (little-endian)`
- File kind (`stat`): `Regular File`
- Modified: `2026-05-22 12:12:29 +0800`
- SHA-256: `371990e8ec3aeb3f77852ee7355b3bfc0effaca56470e8ff83228f87df68156e`

## Important Symbols / Config Signals
- Filename encodes matrix dimensions used by fixture selection:
  - `linux4.15`: oldest supported kernel line in this fixture matrix.
  - `armv7`: architecture generation under test.
  - `le`: little-endian variant.
  - `generic-thumb2`: thumb2-enabled generic config path.
  - `xz`: payload compression mode under test.
- Fixture README explains `linux-*.zimage.bin` artifacts were machine-code-scrubbed (repeating `0xDEADBEEF`) while preserving zImage structure, so tests verify parser behavior rather than executable kernel correctness.

## Dependencies
- Consumed by `mkinitcpio` test suite in `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` (`decompress_cat ARM zImage` test loop over `test/fixtures/arm-zimage/*.zimage.bin`).
- Verified against the canonical payload `test/fixtures/arm-zimage/image.bin` via `cmp`, so decompression/extraction must reconstruct identical bytes.
- Fixture set documentation in `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc` provides generation method and rationale.

## Integration Role
- Acts as one matrix point in broad ARM zImage regression coverage (kernel versions, endian modes, thumb2 toggle, compression algorithms).
- Specifically exercises little-endian ARMv7 thumb2 parsing offsets and xz handling in `decompress_cat` logic.
- Helps catch regressions where parser heuristics depend on compression-specific or layout-specific header placement.

## Risks
- Binary fixture drift (content change without intent) can invalidate expected behavior while remaining syntactically valid; digest tracking is important during reviews.
- Any rename or relocation can silently reduce matrix coverage because test discovery is glob-based over `*.zimage.bin`.
- Structural fixture validates extraction shape, not boot/runtime correctness of a real kernel.

## Study Notes
- When debugging failures, compare this artifact against sibling `linux4.15-armv7-le-generic-thumb2-*.zimage.bin` variants to isolate compression-only effects.
- The test block in `functions.bats` asserts both payload equality and empty stderr, so regressions can manifest as either data mismatch or warning output.
