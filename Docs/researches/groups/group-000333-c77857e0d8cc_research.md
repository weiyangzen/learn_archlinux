# Group Research Trace: group-000333-c77857e0d8cc

## Scope summary
Processed manifest with 1 source file, a binary ARM zImage fixture under `mkinitcpio` tests. Since the source is binary, the research focused on file metadata, cryptographic fingerprints, binary signature hints, and integration context from local callers/docs.

## Group-level observations
- The fixture participates in `decompress_cat ARM zImage` test coverage and targets BE-8 + thumb2 + gzip behavior for Linux 4.17-formatted zImage layout.
- Local test/docs confirm these fixtures are intentionally synthetic, license-safe artifacts designed to preserve structural properties needed by `_arm_zimage_cat` heuristics.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-thumb2-gzip.zimage.bin_research.md`
