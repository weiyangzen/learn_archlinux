# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv5-be32-ixp4xx-lzma.zimage.bin

## File Identity
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv5-be32-ixp4xx-lzma.zimage.bin`
- Size: `151808` bytes
- Type: `Linux kernel ARM boot executable zImage (big-endian)` (`file`)
- SHA-256: `55ef498dd161e9605853895f63b4825828e853c89566f2528adcc35a1e4f0db7`
- Readability: binary fixture (not source text); analyzed via metadata, header bytes, printable-string scan, and repository references.

## Purpose
This fixture is a test input for mkinitcpio ARM zImage handling. It represents a Linux `v4.17` ARMv5 BE-32 zImage using LZMA-compressed payload format, used to verify `decompress_cat`/`_arm_zimage_cat` can locate and extract embedded `input_data` correctly.

## Important Binary Signals
- Header/endian marker at offset `0x24` appears as `01 6f 28 18`, matching mkinitcpio’s big-endian zImage header check.
- CPU endian indicator at offset `0x30` appears as `04 03 02 01` (big-endian CPU marker expected by parser).
- Table-presence indicator at offset `0x34` is `45 45 45 45`, matching the “supported (>= v4.15)” gate in `_arm_zimage_cat`.
- Large regions of repeated `DE AD BE EF` align with fixture-generation notes that executable code is replaced with deterministic garbage for licensing/safety reasons while preserving file shape.

## Dependencies And Parsing Contract
- Consumed by `sources/arch-packaging/mkinitcpio/functions`:
  - `decompress_cat()` routes `ARM zImage` files to `_arm_zimage_cat()`.
  - `_arm_zimage_cat()` depends on precise header offsets/endian markers and GOT-scanning heuristics (`<0x20000` candidate addresses).
- Exercised by `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` test `decompress_cat ARM zImage`, which iterates all `*.zimage.bin` fixtures and compares extracted payload against `test/fixtures/arm-zimage/image.bin`.
- Fixture provenance is documented in `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc` (generated with Linux build system tooling, then machine code replaced).

## Integration Role In Repository
- Acts as regression coverage for a specific architecture/compression/endianness point in the ARM zImage matrix.
- Protects against breakage in binary-format heuristics introduced by kernel-version/layout variations (especially nontrivial GOT patterns called out for v4.17).
- Keeps tests lightweight compared with shipping full kernel binaries while still validating parser behavior on realistic file structure.

## Risks
- Heuristic coupling: `_arm_zimage_cat` relies on assumptions about GOT value ranges and placement; future kernel layout shifts could cause false negatives despite fixture passing.
- Fixture representativeness: this single file covers one matrix point; broad behavior still depends on companion fixtures for other compression/endian variants.
- Binary opacity: accidental corruption is hard to review visually; checksum tracking is important for change control.

## Study Notes
- The file is intentionally binary and largely non-human-readable; meaningful review comes from format markers, test harness usage, and documented generation method.
- Because tests compare decompressed output to a canonical payload, this fixture validates both detection and byte-accurate extraction path.
- For future maintenance, treat checksum + fixture README provenance + bats expectations as the minimal triad for trustworthy updates.
