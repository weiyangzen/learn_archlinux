# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4t-le-generic-dtbextend-efistub-gzip.zimage.bin

## Purpose
Binary test fixture used by mkinitcpio tests to validate ARM32 `zImage` payload extraction in `decompress_cat`/`_arm_zimage_cat`, specifically for a gzip-compressed kernel payload with an ARMv4t little-endian generic config that includes dtb-extended efistub behavior.

## File Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4t-le-generic-dtbextend-efistub-gzip.zimage.bin`
- Size: `221696` bytes
- Type (`file`): `Linux kernel ARM boot executable zImage (little-endian)`
- Mode: `-rw-r--r--`
- SHA-256: `5ced870615589afdeb788bfe4ef624396f34aada73c8b370f88af6f8ecce6eb1`
- MD5: `cd53a25e818e6a7a6855aec8e2b98612`

## Important Binary Signals
- ARM zImage magic/endian marker appears at `0x24`: `18 28 6f 01` (little-endian zImage header signature used by detection logic).
- CPU endian indicator at `0x30`: `01 02 03 04` (little-endian CPU marker expected by `_arm_zimage_cat`).
- Table-availability indicator at `0x34`: `45 45 45 45` (required by mkinitcpio’s "supported modern ARM zImage" path).
- Header/GOT areas are intentionally filled with repeating `0xDEADBEEF` blocks in many regions; this matches fixture-generation strategy to remove real executable code while preserving file shape.

## Dependencies and Integration Role
- Consumed by test loop in `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` test: `decompress_cat ARM zImage`.
- Fixture cohort semantics are documented in `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc`.
- Runtime integration path under test:
  - `detect_compression()` identifies `ARM zImage` via header signature.
  - `decompress_cat()` dispatches to `_arm_zimage_cat()`.
  - `_arm_zimage_cat()` parses offsets/GOT heuristically to locate `input_data`, then recursively calls `decompress_cat` for actual decompression.
- Test asserts decompressed output exactly matches `test/fixtures/arm-zimage/image.bin` and that stderr remains empty.

## Risks / Maintenance Notes
- Heuristic sensitivity: `_arm_zimage_cat` relies on GOT scanning and a `<0x20000` threshold for `input_data_addr`; fixture updates that alter structural assumptions can break extraction.
- Compatibility boundary: function explicitly rejects too-old ARM zImage variants (pre-v4.15 table behavior), so this fixture is part of "supported format" coverage, not legacy coverage.
- Fixture integrity risk: accidental binary drift would silently change test meaning; hash pinning/checking is useful in reviews.

## Study Notes
- `README.adoc` states fixtures were generated from real kernel builds, then machine code was replaced with garbage (`0xDEADBEEF`) to avoid licensing/distribution issues while preserving binary layout characteristics.
- This particular file name encodes a meaningful axis in the test matrix:
  - kernel version `4.15` (minimum supported line in the documented matrix),
  - arch profile `armv4t-le-generic`,
  - scenario `dtbextend-efistub`,
  - compression `gzip`.
- The fixture is one member of a broad matrix (versions/compressions/endianness/thumb/zbootrom/efistub variants) used to stress the robustness of ARM zImage extraction logic.
