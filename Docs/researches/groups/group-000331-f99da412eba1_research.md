# Group Research Trace: `group-000331-f99da412eba1`

## Scope Summary
This group contains one manifest item: a binary ARM zImage fixture under mkinitcpio test fixtures. Because the file is binary/non-source, analysis is metadata/provenance-focused, then tied to the local test harness and decompression logic that consume it.

## Group Findings
- The fixture is a big-endian ARM Linux zImage (`151704` bytes) for the `linux4.17-armv7-be8-generic-lzma` matrix case.
- Local fixture documentation states these zImages are intentionally machine-code-scrubbed (repeated `0xDEADBEEF`) while preserving structural layout required for parser/decompressor tests.
- The fixture is exercised indirectly by `decompress_cat ARM zImage` Bats coverage, where all `*.zimage.bin` files must decompress to a shared canonical payload (`image.bin`) with no stderr output.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-lzma.zimage.bin_research.md`
