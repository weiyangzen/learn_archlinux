# Group Research: group-000282-5cff85a8558f

## Scope Summary
This group contains one binary ARM zImage fixture from mkinitcpio test data. The analysis was performed as a metadata/provenance study (type, size, hash, naming semantics, and documented generation context) because the file is non-text.

## Files Covered
1. `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4-le-sa1100-zbootrom-lzo.zimage.bin`

## Per-File Research Docs Written
1. `Docs/researches/sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4-le-sa1100-zbootrom-lzo.zimage.bin_research.md`

## Group Integration Notes
- The fixture belongs to a broader ARM zImage matrix used to validate mkinitcpio parser behavior across kernel versions, compression methods, endianness modes, and boot styles.
- Generation provenance (from local README) indicates structure-preserving but code-scrubbed binaries, reducing licensing/security concerns while retaining parser-relevant layout.
