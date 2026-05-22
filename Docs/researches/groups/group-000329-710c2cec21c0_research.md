# Group Research: `group-000329-710c2cec21c0` (Worker slot 55)

## Scope Summary
This group contains one manifest item: a binary ARM zImage fixture used by mkinitcpio tests. Because it is non-text, analysis is metadata/provenance-based plus local test-context tracing.

## Group Findings
- The artifact is a big-endian ARM kernel zImage fixture (`linux4.17-armv7-be8-generic-gzip`).
- It belongs to a curated fixture matrix documented in `test/fixtures/arm-zimage/README.adoc` and consumed in `test/cases/functions.bats`.
- Provenance and byte-pattern evidence (`DE AD BE EF`) align with repository documentation that machine code is intentionally replaced while preserving structural properties relevant to parser tests.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv7-be8-generic-gzip.zimage.bin_research.md`
