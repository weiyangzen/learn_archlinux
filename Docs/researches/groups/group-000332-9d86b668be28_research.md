# Group Research: group-000332-9d86b668be28

## Scope Summary
This group contains one manifest item: a binary ARM zImage fixture under mkinitcpio tests. Research focused on binary provenance, metadata integrity, and test integration with ARM zImage extraction/decompression paths.

## Group-Level Findings
- The fixture is a valid big-endian ARM zImage test artifact (`201808` bytes).
- It is consumed by `decompress_cat ARM zImage` test loops and validated against `image.bin` golden output.
- Filename dimensions encode kernel version/architecture/endianness/compression and map directly to matrix-style parser coverage.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-lzo.zimage.bin_research.md`
