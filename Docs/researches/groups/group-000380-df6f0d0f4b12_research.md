# Group Research Trace: group-000380-df6f0d0f4b12

## Scope
Group `group-000380-df6f0d0f4b12` contains one manifest item: an ARM zImage binary fixture used by mkinitcpio tests.

## Group Summary
- The artifact is a valid little-endian ARM zImage fixture (`linux6.8`, `armv7`, `thumb2`, `lzo`) under mkinitcpio test fixtures.
- It is integrated through `decompress_cat` ARM zImage test coverage, where extracted payload bytes are compared against canonical fixture payload `image.bin`.
- Binary structure includes expected `_arm_zimage_cat` markers and intentional synthetic-code filling (`0xDEADBEEF`), consistent with local fixture provenance notes.

## Per-file Research Docs Written
- `Docs/researches/sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv7-le-generic-thumb2-lzo.zimage.bin_research.md`
