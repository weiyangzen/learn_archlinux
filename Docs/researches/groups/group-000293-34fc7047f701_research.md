# Group Research: group-000293-34fc7047f701

## Summary
This group contains one binary ARM zImage fixture from mkinitcpio tests. The artifact is documented as a provenance-oriented report (metadata, role in tests, and risk notes) because it is not source-readable text.

## Files Covered
1. `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv5-be32-ixp4xx-xz.zimage.bin`

## Per-File Research Docs Written
1. `Docs/researches/sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv5-be32-ixp4xx-xz.zimage.bin_research.md`

## Integration Notes
- Consumed by `decompress_cat ARM zImage` test loop in `sources/arch-packaging/mkinitcpio/test/cases/functions.bats`.
- Expected output is byte-equal to `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/image.bin` after `decompress_cat` extraction.
