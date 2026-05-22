# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv5-be32-ixp4xx-gzip.zimage.bin

## File Type and Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv5-be32-ixp4xx-gzip.zimage.bin`
- Size: `186888` bytes
- Local type (`file`): `Linux kernel ARM boot executable zImage (big-endian)`
- SHA-256: `c2f4447a53fbae833c7df160ed2f652fdb008bb3984d05c0ea4e5e86b5e7e6c8`
- Readability: binary fixture (non-text source); meaningful analysis is by metadata/signature and nearby test harness.

## Purpose
- Provides one ARM32 zImage fixture variant for mkinitcpio decompression tests: Linux `v4.15`, ARM `v5`, `BE-32`, IXP4xx profile, gzip-compressed payload.
- Used to validate that `_arm_zimage_cat` heuristics can locate and decompress `input_data` correctly for big-endian ARM zImage layout.

## Important Symbols / Config Signals (inferred from filename + format)
- `linux4.15`: lowest supported kernel line in fixture matrix.
- `armv5-be32-ixp4xx`: architecture/endianness/platform case that exercises non-LE zImage handling.
- `gzip`: payload compression edge case where `_arm_zimage_cat` adds 4 bytes because gzip stores an uncompressed-size suffix.
- Header bytes sampled from this fixture align with code expectations in `functions`:
  - big-endian header indicator (`016f2818`)
  - CPU endian marker (`04030201`)
  - magic-table presence marker (`45454545`)

## Dependencies and Consumers
- Primary consumer logic: `sources/arch-packaging/mkinitcpio/functions` via `decompress_cat -> _arm_zimage_cat -> detect_compression`.
- Primary test coverage path: `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` test `decompress_cat ARM zImage`, which loops over `test/fixtures/arm-zimage/*.zimage.bin` and compares extracted output to `test/fixtures/arm-zimage/image.bin`.
- Fixture set context: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc` documents generation strategy and rationale.

## Integration Role
- Acts as one matrix datapoint among many zImage fixtures (kernel versions, compression formats, endianness modes, and ARM boot styles).
- Specifically guards against regressions in BE-32 parsing and the gzip-specific size handling branch in `_arm_zimage_cat`.
- Ensures fixture-driven behavior remains independent of real kernel machine code by using sanitized/garbled executable regions.

## Risks
- Binary fixture opacity: content is not human-reviewable as source; trust depends on checksum tracking and documented generation process.
- Heuristic coupling risk: `_arm_zimage_cat` relies on assumptions (e.g., GOT scanning and `<0x20000` threshold). Future kernel layout drift could break extraction despite current fixture pass.
- Matrix sampling risk: fixture subset is representative, not exhaustive; rare layout combinations may still be uncovered.

## Study Notes
- This file starts with repeated `DE AD BE EF` bytes, consistent with the documented objcopy-based code-sanitization strategy in `README.adoc`.
- The fixture is intentionally licensing-safe and structure-focused: test value is file shape and metadata layout, not executable kernel behavior.
- If this fixture changes, update checksum/provenance in research and re-run zImage decompression tests to confirm no behavioral regression.
