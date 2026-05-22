# Group Research: group-000298-0d1909cededa

## Scope
Manifest contains one binary fixture:
- `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-be8-generic-thumb2-gzip.zimage.bin`

## Group Summary
This group covers a single ARM zImage binary fixture used by mkinitcpio’s decompression test matrix. The artifact represents Linux 4.15 + ARMv7 + BE-8 + Thumb2 + gzip and is part of a larger fixture family designed to stress `_arm_zimage_cat()` parsing heuristics across kernel versions, endianness modes, and compression algorithms.

The fixture is synthetic/sanitized (machine code replaced with repeating `0xDEADBEEF`) and is validated in tests by comparing decompressed payload output against a shared golden file (`image.bin`). Primary integration is through `decompress_cat()` test coverage in `test/cases/functions.bats`.

## Per-file Research Docs Written
- `Docs/researches/sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-be8-generic-thumb2-gzip.zimage.bin_research.md`
