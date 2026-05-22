# Research: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv7-le-generic-gzip.zimage.bin`

## Purpose
Binary ARM `zImage` fixture used by mkinitcpio test coverage for `decompress_cat` handling of real-world zImage container layouts (Linux 6.8, ARMv7 little-endian, gzip payload variant).

## File Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv7-le-generic-gzip.zimage.bin`
- Size: `197600` bytes
- Type (`file`): `Linux kernel ARM boot executable zImage (little-endian)`
- SHA-256: `8746abb62e6c3bd5bac2283933c405437fb54932674ab5f376964597ce2b4480`
- MTime in workspace snapshot: `2026-05-22 12:12:29` (local)

Fixture directory README (`test/fixtures/arm-zimage/README.adoc`) states these `linux-*.zimage.bin` files were generated with Linux build tooling, then machine code was replaced with repeated `0xDEADBEEF` patterns to avoid shipping executable code while preserving file structure required for parsing tests.

## Important Symbols / Structural Markers
- Leading bytes show repeated `DE AD BE EF` sentinel data, consistent with fixture generation notes.
- Early header bytes include ARM zImage magic `0x016f2818` (observed at offset `0x28`, LE encoding).
- `od` of first 64 bytes includes words: `efbeadde ... 016f2818 00000000 000303e0 04030201 45454545 00006338`.

## Dependencies
- Consumed by test harness in `sources/arch-packaging/mkinitcpio/test/cases/functions.bats`.
- The `@test "decompress_cat ARM zImage"` loop processes all `test/fixtures/arm-zimage/*.zimage.bin` and compares decompressed output with `test/fixtures/arm-zimage/image.bin`.
- Expected behavior: successful decompression and empty stderr output.

## Integration Role
- Represents one point in the fixture matrix (kernel version, architecture/endianness, compression mode).
- Specifically exercises gzip-coded ARMv7 LE generic zImage path among sibling 6.8 variants (`lz4`, `lzma`, `lzo`, `xz`, plus `thumb2` variants).
- Helps verify parser/decompress logic against realistic zImage envelope metadata instead of synthetic minimal stubs.

## Risks
- Binary fixture brittleness: accidental byte-level modification can invalidate parser assumptions or checksum-based provenance.
- Coverage coupling: test currently expects exact decompressed payload equality with shared `image.bin`; if generator process changes format details, fixture and expectations can drift.
- README/test comment mismatch risk: test comment references `README.md` while fixture file is `README.adoc`.

## Study Notes
- Treat as immutable fixture artifact; do not hand-edit.
- If regeneration is required, keep matrix intent from `README.adoc` (compression families, endianness, thumb2/efistub/zbootrom cases).
- For debugging parser behavior, inspect this file alongside sibling 6.8 ARMv7 LE variants to isolate compression-specific differences.
