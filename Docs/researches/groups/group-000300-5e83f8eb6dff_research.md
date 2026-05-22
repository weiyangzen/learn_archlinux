# Group Research Trace: group-000300-5e83f8eb6dff

## Scope
- Worker slot: 15
- Manifest entries processed: 1
- Source domain: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/`
- File class: binary ARM zImage fixture

## Group summary
- This group contains a single binary test fixture representing an ARMv7 BE-8 Thumb-2 LZMA-compressed Linux 4.15 zImage.
- Repository integration is through `mkinitcpio` test coverage for ARM zImage decompression/extraction heuristics (`decompress_cat` / `_arm_zimage_cat`) with byte-level comparison to canonical payload fixture.
- Main risk surface is fixture/heuristic coupling: parser assumptions are validated by this matrix point but remain sensitive to future kernel layout evolution.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv7-be8-generic-thumb2-lzma.zimage.bin_research.md`
