# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv4-le-sa1100-zbootrom-lz4.zimage.bin

## Purpose
Binary ARM Linux zImage fixture used by `mkinitcpio` tests to validate zImage detection/decompression paths, specifically an LZ4-compressed `zbootrom` variant for ARMv4 little-endian SA1100.

## File Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv4-le-sa1100-zbootrom-lz4.zimage.bin`
- Size: `216696` bytes
- Type (`file`): `Linux kernel ARM boot executable zImage (little-endian)`
- Mode: `-rw-r--r--`
- Mtime: `May 22 12:12:29 2026`
- SHA-256: `055a24d50935146cc13b740507f4a67710a2e07190b7115c349b6daad23343c6`
- MD5: `5c8226f376aeb1070cfa1d6f38b60e7c`

## Binary Characteristics (Observed)
- Initial bytes include repeated `DE AD BE EF` patterns, consistent with the fixture-set generation approach that replaces machine code payload with deterministic garbage for licensing/safety reasons.
- Header-adjacent bytes differ from the filler, indicating retained boot image structure required for parser behavior testing.
- Printable strings include Project Gutenberg Frankenstein text fragments, matching fixture design where a public-domain payload (`image.bin`) is wrapped in kernel zImage containers.

## Important Symbols / Config Signals (Filename-Encoded)
- `linux6.8`: kernel version family represented by fixture.
- `armv4`: architecture generation target.
- `le`: little-endian encoding.
- `sa1100`: StrongARM platform family.
- `zbootrom`: non-zero ROM text style boot configuration variant.
- `lz4`: compression algorithm variant under test.

## Dependencies
- Consumed by shell/Bats tests in `sources/arch-packaging/mkinitcpio/test/cases/functions.bats`.
- Processed through `decompress_cat` / `_zboot_cat` paths in mkinitcpio test scope.
- Compared against canonical payload fixture `test/fixtures/arm-zimage/image.bin`.

## Integration Role
- Participates in matrix-driven fixture loop (`for zimage in test/fixtures/arm-zimage/*.zimage.bin`) in the `decompress_cat ARM zImage` test.
- Confirms LZ4 zImage handling works for one edge platform/configuration slice in a broader architecture/compression compatibility set.
- Contributes to regression coverage for extraction correctness and stderr cleanliness (expected empty stderr on success).

## Risks
- Binary fixture drift or accidental regeneration can silently alter parsing behavior unless hash/provenance is checked.
- Filename encodes semantic test intent; renaming or relocation can reduce matrix clarity and discoverability.
- Broad loop-based test means one corrupted fixture can fail grouped runs and obscure root cause without per-fixture diagnostics.

## Study Notes
- Fixture-set README explains this corpus is a representative subset from a much larger generated matrix; this file is one LZ4/ARMv4/zbootrom sample.
- Presence of public-domain payload text plus `DEADBEEF` filler supports intent: preserve structural realism while avoiding shipping executable kernel code.
