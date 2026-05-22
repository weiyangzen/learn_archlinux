# Group Research: group-000337-27a9e379d627

## Scope Summary
This group covers one binary ARM zImage fixture in mkinitcpio test data. The file is part of the `arm-zimage` compatibility matrix used by BATS to verify `decompress_cat` can unpack ARM zImage wrappers and recover the canonical payload without stderr noise.

## Sources Processed
1. `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-thumb2-xz.zimage.bin`

## Per-File Research Docs Written
1. `Docs/researches/sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-thumb2-xz.zimage.bin_research.md`

## Group-Level Notes
- Artifact type: binary fixture (`Linux kernel ARM boot executable zImage (big-endian)`), 154384 bytes.
- Test integration: included by glob in `test/cases/functions.bats` `decompress_cat ARM zImage` coverage.
- Provenance context: fixture family and generation rationale documented in `test/fixtures/arm-zimage/README.adoc`.
