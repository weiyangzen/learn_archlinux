# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv7-be8-generic-lz4.zimage.bin

## Artifact Type
- Binary fixture (`.bin`), not directly source-readable.
- Size: `222208` bytes.
- File type (`file`): `Linux kernel ARM boot executable zImage (big-endian)`.
- Permissions: `-rw-r--r--`.
- Checksums:
  - MD5: `8c2ee574dde8226bd43df159ef90ebff`
  - SHA-256: `91ed2edb5c1b1b9d0ab9486abd0e27470784970fcc102313bb4551d170b6d020`

## Purpose
- Provides a representative ARM32 BE-8 + LZ4 kernel `zImage` fixture for mkinitcpio decompression tests.
- Used to validate `decompress_cat`/`_arm_zimage_cat` handling for modern kernel-era ARM zImage layout (v6.8 generation in fixture naming).

## Important Binary Markers / Config Signals
- Header bytes include repeated `0xDEADBEEF` filler plus zImage-identification values expected by `_arm_zimage_cat` heuristics.
- Early bytes include:
  - `01 6f 28 18` pattern at offset `0x24` (big-endian header indicator in mkinitcpio logic).
  - `04 03 02 01` at offset `0x30` (big-endian CPU indicator in mkinitcpio logic).
  - `45 45 45 45` at offset `0x34` ("have table" guard used by mkinitcpio for >= v4.15 layout).
- `strings` output shows Project Gutenberg Frankenstein text fragments, matching fixture README provenance (`image.bin` payload strategy).

## Dependencies / Coupling
- Parsed by shell logic in `sources/arch-packaging/mkinitcpio/functions`:
  - `_arm_zimage_cat()` reads endian markers and GOT-derived offsets, then pipes extracted payload to appropriate decompressor.
  - Compression mapping for this file path (`*-lz4.zimage.bin`) relies on `lz4cat` during decompression.
- Exercised by `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` test `decompress_cat ARM zImage`, which iterates over all `test/fixtures/arm-zimage/*.zimage.bin` and compares output to `test/fixtures/arm-zimage/image.bin`.

## Integration Role
- Part of a matrixed fixture set (kernel version, architecture/endianness/thumb mode, compression algorithm).
- This specific file targets the BE-8 + LZ4 branch and helps prevent regressions in ARM zImage offset heuristics and decompressor dispatch.
- Serves as a legally safe synthetic payload carrier (machine code obfuscated/replaced), per fixture README process.

## Risks / Maintenance Notes
- Binary fixture integrity is critical: even small accidental edits break checksum reproducibility and likely invalidate decompression tests.
- `_arm_zimage_cat` relies on heuristics (e.g., GOT scan and `<0x20000` threshold); future kernel layout changes may make this fixture pass while newer real-world images fail (or vice versa).
- Environment dependency: test path needs `lz4cat`; missing tool can produce false-negative test failures unrelated to fixture content.

## Study Notes
- Provenance context from sibling `README.adoc` indicates these zImage fixtures were generated with Linux build tooling and then code bytes replaced by `0xDEADBEEF` to avoid licensing issues while preserving structural layout.
- Tail bytes include structured numeric tables and zero padding patterns consistent with the described ARM zImage trailer/GOT-based parsing model.
