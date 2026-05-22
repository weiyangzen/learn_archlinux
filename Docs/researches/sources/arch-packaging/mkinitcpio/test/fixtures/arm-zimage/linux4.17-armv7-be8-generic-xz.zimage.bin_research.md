# Research: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-xz.zimage.bin`

## Purpose
This file is a binary ARM zImage test fixture used by mkinitcpio test coverage for `decompress_cat` on ARM `zImage` payloads. It represents a Linux `v4.17`, `armv7`, `BE-8`, `generic`, `xz`-compressed variant in the fixture matrix.

## File Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-xz.zimage.bin`
- Size: `158680` bytes
- Type (`file`): `Linux kernel ARM boot executable zImage (big-endian)`
- SHA-256: `0b426ba95fe9d1316df615214e213864a4a80d3ba4a1c4a12cf0020d42249ece`
- MTime (local): `May 22 12:12:29 2026`

Fixture generation context from sibling documentation (`test/fixtures/arm-zimage/README.adoc`):
- The zImage corpus was generated with a dedicated script/tooling (`gen-zimage`) across kernel/config/compression combinations.
- Machine code was intentionally replaced with repeated `0xDEADBEEF` patterns to avoid licensing/security concerns; tests validate file shape and decompression behavior, not executable code semantics.
- This fixture is part of a representative subset selected from a much larger generated set.

## Important Symbols / Config Signals
Binary has no source symbols, but naming convention encodes meaningful test dimensions:
- `linux4.17`: kernel family chosen to exercise parsing edge cases noted in fixture docs.
- `armv7-be8`: ARMv7 big-endian-8 mode variant.
- `generic`: generic kernel config profile in fixture taxonomy.
- `xz`: compression algorithm under test.
- `.zimage.bin`: ARM zImage wrapper containing compressed payload.

## Dependencies
Direct test dependencies:
- `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` (`decompress_cat ARM zImage` test loops over `*.zimage.bin`).
- `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/image.bin` (expected decompressed payload compared via `cmp`).
- mkinitcpio shell helpers under test (`detect_compression`/`decompress_cat` flow).

## Integration Role
In test execution, this fixture is consumed by the `for zimage in test/fixtures/arm-zimage/*.zimage.bin` loop and passed to `decompress_cat`. Successful behavior for this file means:
- decompression succeeds with no stderr,
- decoded output exactly matches canonical `image.bin`.

This specific artifact contributes endianness + compression + kernel-version coverage inside the ARM zImage compatibility matrix.

## Risks
- Fixture drift risk: replacing this file without coordinated regeneration/verification can silently reduce representativeness for BE-8 + xz parsing.
- Coupling to filename taxonomy: renaming breaks implicit matrix semantics and can hinder debugging of failed subtests.
- Binary opacity: content cannot be code-reviewed like text sources; integrity should be checked using hash/size and expected test behavior.

## Study Notes
- For debugging, compare this file against nearby variants (`...be8...gzip/lz4/lzma/lzo...` and `...v4.15...` / `...v6.8...`) to isolate failures by dimension.
- If decompression failures occur, start with `functions.bats` ARM zImage test stderr outputs and validate fixture integrity using the SHA-256 above.
