# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv5-be32-ixp4xx-lzo.zimage.bin

## File identity
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv5-be32-ixp4xx-lzo.zimage.bin`
- Type: Linux kernel ARM boot executable zImage (big-endian) (`file` output)
- Size: 201296 bytes
- Permissions: `-rw-r--r--`
- SHA-256: `8904909e478b690a874064bb460df649050edbcd23bee76adbb36b6986d75b83`
- First bytes (hex): repeated `de ad be ef` pattern with ARM zImage markers around offsets `0x24`, `0x30`, `0x34`

## Purpose
This is a fixture artifact used by mkinitcpio tests to validate ARM zImage payload extraction for an older supported kernel line (4.15), big-endian 32-bit ARM (`be32`), IXP4xx target, and `lzo` compressed kernel payload layout.

## Important symbols/config inferred from filename and structure
- `linux4.15`: test coverage for minimum supported ARM zImage generation era referenced by parser logic.
- `armv5-be32-ixp4xx`: exercises big-endian ARM32 parsing path in `_arm_zimage_cat()`.
- `lzo`: validates `detect_compression` -> `decompress_cat` -> `lzop -d` flow for embedded payload extraction.
- Header markers seen in code/comments and byte dump:
- `0x016f2818` endian marker (big-endian zImage header interpretation)
- `0x04030201` CPU endian indicator pattern appears in this family of fixtures
- `0x45454545` “have table” indicator required by mkinitcpio for v4.15+ support

## Dependencies and consumers
- Primary consumer: `sources/arch-packaging/mkinitcpio/functions` (`decompress_cat`, `_arm_zimage_cat`, `detect_compression`).
- Test harness usage: `sources/arch-packaging/mkinitcpio/test/cases/functions.bats`, test `"decompress_cat ARM zImage"` iterates all `*.zimage.bin` fixtures and compares decompressed output with `test/fixtures/arm-zimage/image.bin`.
- Fixture provenance context: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc` documents generated/artificial nature of these binaries.

## Integration role
This file is one matrix point in the ARM zImage regression suite. It helps ensure the heuristic extraction logic in `_arm_zimage_cat()` continues working for:
- big-endian header decoding,
- GOT scanning and `input_data_addr` inference under `< 0x20000` assumption,
- LZO compressed payload recovery.

## Risks
- Heuristic coupling risk: `_arm_zimage_cat()` assumes maximum useful GOT-derived address below `0x20000`; kernel/toolchain layout shifts could break extraction for future/new configs.
- Fixture realism tradeoff: machine code is intentionally replaced with `0xDEADBEEF`; excellent for licensing/safety, but may miss edge behavior tied to real code layout.
- External tool dependency in tests: successful decompression of this fixture requires `lzop` availability in runtime environment.

## Study notes
- The directory contains a broad version/endianness/compression matrix; this file specifically anchors `v4.15 + be32 + lzo` coverage.
- README states fixtures were generated via a dedicated script and reduced from a much larger generated corpus to a representative subset.
- Byte pattern and `file` classification align with mkinitcpio’s ARM zImage detection branch rather than generic compressed-file detection.
