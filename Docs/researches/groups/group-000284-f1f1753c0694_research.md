# Group Research: group-000284-f1f1753c0694

## Scope Summary
This group contains one binary source fixture from mkinitcpio ARM zImage tests. The research output focuses on provenance metadata, detectable zImage header signals, and how the fixture participates in `decompress_cat`/`_arm_zimage_cat` validation.

## Source Files Covered
- `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4t-le-generic-dtbextend-efistub-gzip.zimage.bin` (binary; metadata/provenance report created)

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.15-armv4t-le-generic-dtbextend-efistub-gzip.zimage.bin_research.md`

## Group-Level Notes
- Fixture belongs to a curated ARM zImage matrix described in `test/fixtures/arm-zimage/README.adoc`.
- Direct integration point is the BATS test `decompress_cat ARM zImage` in `test/cases/functions.bats`, which iterates all `*.zimage.bin` fixtures and compares extracted payloads against canonical `image.bin`.
