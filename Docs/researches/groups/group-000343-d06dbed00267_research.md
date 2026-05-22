# Group Research: group-000343-d06dbed00267

## Scope Summary
This group contains one binary fixture under mkinitcpio ARM zImage tests. The file is a Linux 4.17 ARMv7 little-endian thumb2 gzip `zImage` sample used to validate `decompress_cat`/`_arm_zimage_cat` extraction behavior against known payload output.

## Cross-File Integration Trace
- Test harness: `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` iterates all `*.zimage.bin` fixtures and asserts byte-for-byte match with `test/fixtures/arm-zimage/image.bin`.
- Runtime parser: `sources/arch-packaging/mkinitcpio/functions` (`_arm_zimage_cat`) parses zImage metadata fields and derives payload location via GOT scanning heuristic plus compression-specific handling.
- Fixture provenance/matrix rationale: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc` documents generation strategy and representative subset choice.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-le-generic-thumb2-gzip.zimage.bin_research.md`
