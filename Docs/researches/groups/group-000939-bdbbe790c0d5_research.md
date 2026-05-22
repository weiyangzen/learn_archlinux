# Group Research: group-000939-bdbbe790c0d5

## Scope Summary
This group covers one `btrfs-progs` conversion test script that validates block-group-tree feature enablement after `btrfs-convert`.

## Files Covered
1. `sources/base-system/btrfs-progs/tests/convert-tests/028-block-group-tree/test.sh`

## Per-file Research Docs Written
1. `Docs/researches/sources/base-system/btrfs-progs/tests/convert-tests/028-block-group-tree/test.sh_research.md`

## Group-level Notes
- Test setup and conversion flow are delegated to shared harness files (`common`, `common.convert`).
- Core assertion inspects superblock output for `BLOCK_GROUP_TREE`.
- Main failure modes are environment/tool prerequisites and output-format coupling.
