# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv5-be32-ixp4xx-lzo.zimage.bin

## File Classification
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv5-be32-ixp4xx-lzo.zimage.bin`
- Type: Linux kernel ARM boot executable zImage (big-endian) (`file`)
- Size: 201408 bytes
- Last modified: May 22 12:12:29 2026 (workspace local timestamp)
- SHA-256: `7b80fd5118b042b3b70593c418acbae19c1618e32620590f55a0e0e8679bd8d7`
- Readability: Binary fixture; analyzed via metadata, header bytes, and repository test context

## Purpose
This fixture is a representative ARM zImage test artifact for mkinitcpio’s decompression logic. Its filename encodes Linux `4.17`, `armv5`, `be32`, `ixp4xx`, and `lzo`, so it validates a big-endian ARMv5 variant where the embedded payload is LZO-compressed.

## Important Symbols / Config Signals
- Header signals at fixed offsets match `_arm_zimage_cat` expectations in `sources/arch-packaging/mkinitcpio/functions`:
- `0x24 = 016f2818` (big-endian ARM zImage marker)
- `0x30 = 04030201` (big-endian CPU indicator)
- `0x34 = 45454545` (has magic table; supported age)
- `0x38 = 000016c0` (magic table address)
- Derived from fixture bytes using parser logic:
- `piggy_size_addr = 0x31281`
- `input_data_addr = 0x189a` (largest plausible GOT-derived value below `0x20000`)
- Start of embedded payload at `input_data_addr` begins `89 4c 5a 4f ...` (`LZO` signature)
- Binary intentionally contains repeated `0xDEADBEEF` regions, consistent with fixture provenance notes (non-functional code replacement).

## Dependencies
- Functional consumer: `decompress_cat` and `_arm_zimage_cat` in `sources/arch-packaging/mkinitcpio/functions`.
- Test harness consumer: `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` test `decompress_cat ARM zImage`, which iterates all `test/fixtures/arm-zimage/*.zimage.bin` files.
- Reference payload: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/image.bin` (expected decompressed output for the matrix fixtures).
- Fixture provenance and generation rationale: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc`.

## Integration Role
This file provides one matrix point in the ARM zImage corpus: Linux 4.17 + ARMv5 BE-32 + IXP4xx + LZO. It specifically exercises the branch where `_arm_zimage_cat` must:
- recognize zImage endianness markers,
- find `input_data_addr` via GOT heuristics,
- detect inner compression as LZO,
- and produce the canonical payload with empty stderr.

## Risks
- Parser-heuristic sensitivity: `_arm_zimage_cat` uses GOT scanning and `<0x20000` heuristics; future kernel layout shifts can break extraction for valid images.
- Tooling dependency risk: successful decompression of this variant relies on LZO reader availability in runtime/test environments.
- Binary auditability: as opaque fixture data, regressions or corruption are harder to inspect without metadata/hash checks.

## Study Notes
- `README.adoc` documents that fixtures were generated from real kernel build flows and then machine code was replaced to reduce licensing/security concerns while preserving file shape.
- The same README explains why 4.17 fixtures are retained: they cover edge behavior where multiple early sub-`0x20000` GOT values appear.
- Strings extracted from this artifact include Project Gutenberg Frankenstein text, matching the documented shared payload strategy (`image.bin`).
