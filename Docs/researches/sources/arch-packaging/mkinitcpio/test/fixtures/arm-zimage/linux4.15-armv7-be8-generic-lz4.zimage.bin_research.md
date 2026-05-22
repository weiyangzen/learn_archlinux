# Research: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-be8-generic-lz4.zimage.bin`

## Purpose
Binary ARM zImage test fixture used by mkinitcpio test suite to validate ARM32 zImage extraction behavior in `decompress_cat`/`_arm_zimage_cat` for a big-endian ARMv7 (`be8`) kernel variant tagged as `lz4` in its filename.

## File Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-be8-generic-lz4.zimage.bin`
- Size: `214432` bytes
- Type (`file`): `Linux kernel ARM boot executable zImage (big-endian)`
- SHA-256: `65e88dc0a3b27a498a9ee516563258556be53f137d45714ab1fa87fd7fef1140`
- Directory context: part of a curated ARM zImage matrix in `test/fixtures/arm-zimage/` spanning kernel versions (`4.15`, `4.17`, `6.8`), endianness, thumb2 modes, and compression families.
- Fixture provenance (`test/fixtures/arm-zimage/README.adoc`): generated from Linux build outputs and then machine code replaced (repeated `0xDEADBEEF`) to avoid licensing concerns while preserving file-shape characteristics relevant to parser tests.

## Structural Observations (Local Inspection)
- Leading bytes contain repeated `de ad be ef`, consistent with README’s code-stripping description.
- Header bytes at parser-critical offsets:
  - `0x24`: `18 28 6f 01` (`hdr_endian_indicator` -> little-endian header marker in current parser mapping)
  - `0x30`: `04 03 02 01` (`cpu_endian_indicator` -> big-endian CPU marker)
  - `0x34`: `45 45 45 45` (`have_table_indicator`, required by parser)
- `strings` output reveals embedded text payload fragments (Project Gutenberg Frankenstein), matching fixture README narrative that test payload content is public-domain text.

## Important Symbols / Config Relevance
No code symbols are defined in this binary, but filename and bytes are intentionally aligned with mkinitcpio parser assumptions:
- Version/config signal in name: `linux4.15-armv7-be8-generic-lz4`
- Parser checks exercised indirectly via this fixture:
  - endianness indicators (`hdr_endian_indicator`, `cpu_endian_indicator`)
  - table presence indicator (`have_table_indicator == 0x45454545`)
  - downstream `input_data` discovery heuristic in `_arm_zimage_cat`

## Dependencies
- Consumed by Bats test loop in `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` (`decompress_cat ARM zImage` test), alongside all `*.zimage.bin` fixtures.
- Runtime dependencies are the decompress utilities chosen by `decompress_cat`/`_arm_zimage_cat` path (e.g., `lz4cat`, `zcat`, `xzcat`, `lzop`, `zstdcat`) and core tools (`od`, `tail`, `head`).
- Validation dependency: extracted output is compared against `test/fixtures/arm-zimage/image.bin` using `cmp`.

## Integration Role
This fixture is one node in a regression matrix ensuring ARM zImage extraction works across historical kernel/header patterns and architecture modes. In test execution, it must decompress/extract to the canonical `image.bin` with no stderr output, proving parser compatibility and stable heuristics.

## Risks
- Binary fixture drift (regeneration or accidental replacement) can silently alter parser coverage profile if checksum changes are not reviewed.
- Name-to-structure mismatch risk: filename includes `lz4`, but content details should always be validated by parser behavior rather than name alone.
- Heuristic coupling risk: `_arm_zimage_cat` relies on assumptions around GOT/offset ranges; fixture set must remain representative as kernel build/link behavior evolves.

## Study Notes
- For debugging failures, inspect test `decompress_cat ARM zImage` in `test/cases/functions.bats` and parser internals in `functions:_arm_zimage_cat` first.
- Keep this fixture interpreted as a shape test artifact (header/trailer/offset behavior), not executable kernel code.
- If updating fixture corpus, maintain cross-version/endianness/compression coverage symmetry in `arm-zimage/` and re-check against canonical `image.bin` behavior.
