# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-le-generic-lzo.zimage.bin

## File identity
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-le-generic-lzo.zimage.bin`
- Type: Linux kernel ARM boot executable zImage (little-endian) (`file` output)
- Size: 201808 bytes
- Permissions: `-rw-r--r--`
- Modified: `May 22 12:12:29 2026`
- SHA-256: `f8ac5d16bce6d96e3b7e45f4388e78f51e3310cc2b80de81f5a0e007c44e8383`
- CRC/cksum: `147873255`

## Purpose
- Binary test fixture used by mkinitcpio tests to validate ARM zImage decompression and payload extraction behavior for an LZO-compressed Linux 4.17 ARMv7 little-endian generic build variant.
- Participates in matrix coverage across kernel versions, compression methods, architecture modes, and endianness in `test/fixtures/arm-zimage`.

## Important symbols/config and structure signals
- Filename encodes scenario dimensions: `linux4.17` + `armv7` + `le` + `generic` + `lzo` + `zimage`.
- `xxd` header shows repeated `DE AD BE EF` pattern near start, consistent with fixture-generation notes that machine code was replaced with deterministic garbage for licensing/safety reasons.
- `strings` output includes Project Gutenberg Frankenstein text fragments, matching `README.adoc` documentation that `image.bin` payload content is Frankenstein text reused across zImage fixtures.

## Dependencies and provenance context
- Fixture family documentation: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc`.
- Consumed by test loop in `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` (`decompress_cat ARM zImage`), which iterates over all `*.zimage.bin` and compares extracted output against `test/fixtures/arm-zimage/image.bin`.
- Behavioral dependency: mkinitcpio shell functions (`decompress_cat` and compression detection path) must correctly parse/decompress ARM zImage format wrappers.

## Integration role in repository
- Acts as one concrete sample in a representative, curated fixture subset (not exhaustive corpus) to prevent regressions in initramfs tooling when handling ARM zImage-wrapped compressed data.
- Supports deterministic CI assertions: output must match canonical `image.bin`, and stderr must remain empty.

## Risks
- Binary fixture opacity: meaningful semantic changes can slip in unless checksum/provenance is tracked.
- Test brittleness risk if decompressor behavior or zImage parsing heuristics change and fixture matrix no longer covers new edge patterns.
- Repository weight risk: large fixture collections increase checkout and CI I/O cost.

## Study notes
- This file should be treated as immutable fixture data; if regeneration is required, align with documented generation approach in `README.adoc` and re-verify against `decompress_cat` tests.
- For future forensic/debug work, keep hash-based verification and include companion checks against `image.bin` equality and empty stderr assertions.
