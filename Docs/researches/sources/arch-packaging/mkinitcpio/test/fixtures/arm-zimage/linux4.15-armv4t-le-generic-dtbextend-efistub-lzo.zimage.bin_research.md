# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4t-le-generic-dtbextend-efistub-lzo.zimage.bin

## Purpose
This file is a binary ARM Linux `zImage` fixture used by mkinitcpio tests to validate `decompress_cat` behavior on real-world ARM zImage layouts and LZO-compressed payload handling.

## File Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4t-le-generic-dtbextend-efistub-lzo.zimage.bin`
- Size: `238080` bytes
- File type (`file`): `Linux kernel ARM boot executable zImage (little-endian)`
- SHA-256: `e090aa34ad94a80d348f939231c4f24cedd68db0e8f3e7c8574f3e1e4595a554`
- Location context: one of many fixtures in `test/fixtures/arm-zimage/` spanning kernel versions, endianness, ARM sub-architectures, and compression formats.

## Important Symbols / Configuration Signals
- Encoded traits from filename:
- `linux4.15`: kernel baseline variant (fixture matrix includes 4.15/4.17/6.8).
- `armv4t` + `le`: ARMv4T little-endian profile.
- `generic-dtbextend-efistub`: fixture variant targeting ARM zImage shapes with DTB/EFI-stub related behavior.
- `lzo`: payload compression method expected to be handled by decompression logic.

## Dependencies
- Consumed by Bats test logic in `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` (`decompress_cat ARM zImage` test loop over `*.zimage.bin`).
- Behavioral contract documented in `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc`:
- Fixtures generated from Linux build system outputs.
- Machine code content intentionally replaced (repeated `0xDEADBEEF`) to avoid licensing concerns and keep only structural properties relevant to parsing/decompression tests.
- Decompressed output is compared against shared baseline fixture `image.bin`.

## Integration Role
- Participates in matrix-style regression coverage for ARM zImage parsing and decompression.
- Specifically contributes LZO + ARMv4T + LE + EFI/DTB-extended shape coverage, helping guard against parser assumptions tied to architecture, GOT layout, or compression-specific offsets.

## Risks / Maintenance Concerns
- Binary fixture drift risk: accidental replacement/regeneration could silently alter shape assumptions; hash tracking is useful.
- Opaque-by-design binary: reviewability is low without metadata checks and documented generation provenance.
- Test fragility if fixture naming conventions change (test loop is glob-based and downstream logic may rely on filename semantics for debugging).

## Study Notes
- This fixture is not standalone runtime code; it is a deterministic test artifact.
- The surrounding README indicates only a representative subset of much larger generated fixture space is committed, so this file should be interpreted as one targeted coverage point in a broader validated matrix.
