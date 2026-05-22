# Group Research: group-000327-89a85259f55e

## Scope Summary
This group contains one binary fixture: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv5-be32-ixp4xx-lzo.zimage.bin`.

## Group Findings
- The artifact is a 201408-byte Linux ARM zImage (big-endian) fixture used by mkinitcpio test coverage for ARM zImage extraction.
- Header and derived metadata align with `_arm_zimage_cat` expectations (`016f2818` marker, BE CPU indicator, magic-table pointer, GOT-based payload offset derivation).
- Embedded payload detection indicates LZO-compressed data and fixture content consistent with documented Frankenstein-based payload and DEADBEEF code replacement process.
- Integration is through `decompress_cat ARM zImage` matrix testing in `test/cases/functions.bats`, where output is compared to canonical `test/fixtures/arm-zimage/image.bin`.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv5-be32-ixp4xx-lzo.zimage.bin_research.md`
