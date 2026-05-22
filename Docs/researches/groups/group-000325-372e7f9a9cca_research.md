# Group Research: group-000325-372e7f9a9cca

## Scope Summary
This group contains one manifest item: a binary ARM zImage fixture under mkinitcpio tests. Because the file is binary, analysis focuses on metadata, naming semantics, fixture provenance, and test integration context rather than source-level code reading.

## Group Findings
- The artifact is a 219848-byte ARM big-endian zImage fixture (`linux4.17`, `armv5`, `be32`, `ixp4xx`, `lz4`).
- It participates in the `decompress_cat ARM zImage` matrix test that iterates all zImage fixtures and compares extracted payloads against a shared canonical `image.bin`.
- Repository fixture documentation states these binaries were intentionally generated/processed to preserve structural realism while reducing licensing and executable-code concerns.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv5-be32-ixp4xx-lz4.zimage.bin_research.md`
