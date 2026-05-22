# Group Research: group-000301-cf80cd1b8bf8

## Scope Summary
This group contains one manifest item: a binary ARM zImage fixture under mkinitcpio test fixtures. Research focused on binary provenance metadata, fixture-matrix context, and how the artifact is integrated into `decompress_cat` regression tests.

## Group Observations
- The target file is a non-text executable zImage fixture (200,528 bytes, big-endian ARM zImage classification).
- It participates in a broad fixture matrix used to validate ARM zImage extraction behavior across kernel versions, endianness modes, Thumb variants, and compression families.
- The primary integration path is a Bats test loop that decompresses each fixture and verifies payload identity against `image.bin`.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-be8-generic-thumb2-lzo.zimage.bin_research.md`
