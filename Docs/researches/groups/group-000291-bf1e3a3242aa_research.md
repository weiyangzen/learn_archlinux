# Group Research Trace: `group-000291-bf1e3a3242aa`

## Scope
Processed manifest contains one binary ARM zImage fixture under `mkinitcpio` test fixtures.

## Group Summary
- Target is a representative test artifact for `linux4.15/armv5/be32/ixp4xx/lzma` in the ARM zImage matrix.
- Verified locally as a big-endian ARM Linux zImage binary and captured provenance metadata (size, timestamps, digests, marker bytes).
- Context from fixture README confirms artifacts are intentionally machine-code-scrubbed (`0xDEADBEEF` pattern) while preserving structural layout for parser tests.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv5-be32-ixp4xx-lzma.zimage.bin_research.md`
