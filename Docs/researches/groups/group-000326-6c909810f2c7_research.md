# Group Research Trace: group-000326-6c909810f2c7

## Scope
This group contains one manifest item, a binary ARM zImage fixture under mkinitcpio tests.

## Summary
- Reviewed the binary fixture via local metadata (`stat`/`file`), signature (`sha256`), byte-header inspection (`xxd`), and repository integration references (`rg`, fixture README, parser/test call sites).
- Confirmed the file’s role as a BE-32 ARM v4.17 LZMA zImage testcase for `_arm_zimage_cat` extraction logic.

## Per-File Research Docs
- `Docs/researches/sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv5-be32-ixp4xx-lzma.zimage.bin_research.md`

## Notes
- Output tree shape is preserved using full source-relative path under `Docs/researches/sources/...`.
- Only required research outputs for this group were created/updated.
