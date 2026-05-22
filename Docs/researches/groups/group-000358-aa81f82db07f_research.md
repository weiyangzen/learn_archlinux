# Group Research: group-000358-aa81f82db07f

## Scope Summary
This group contains one binary fixture from `mkinitcpio` ARM zImage test assets. The work produced a provenance-style report (instead of source-code analysis) because the artifact is binary and not human-readable.

## Group Findings
- The artifact is a Linux ARM big-endian zImage fixture (`linux6.8`, `armv5`, `be32`, `ixp4xx`, `gzip`) used in automated decompression regression tests.
- It is integrated through a fixture glob in `test/cases/functions.bats` and validated against `test/fixtures/arm-zimage/image.bin` via byte-for-byte comparison.
- Fixture context and generation rationale are documented in `test/fixtures/arm-zimage/README.adoc`, including intentional machine-code replacement patterns and representative matrix selection.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux6.8-armv5-be32-ixp4xx-gzip.zimage.bin_research.md`
