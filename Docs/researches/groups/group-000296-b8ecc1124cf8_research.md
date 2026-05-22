# Group Research: group-000296-b8ecc1124cf8

## Scope Summary
This group contains one binary fixture from `mkinitcpio` ARM zImage test assets. The file is a synthetic, matrix-selected kernel image used to validate `decompress_cat` behavior for big-endian ARMv7 BE-8 with LZMA compression in Linux 4.15-format zImages.

## Files Reviewed
- `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-be8-generic-lzma.zimage.bin` (binary, 151608 bytes, ARM zImage big-endian)

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-be8-generic-lzma.zimage.bin_research.md`

## Group-Level Notes
- Integration point: Bats test `decompress_cat ARM zImage` iterates all `*.zimage.bin` fixtures and compares decompressed output to `image.bin`.
- Provenance context indicates fixture binaries are intentionally sanitized (repeated `0xDEADBEEF` code regions) and generated from controlled tooling/matrix selection.
