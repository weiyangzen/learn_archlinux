# Group Research Trace: group-000918-407e91db3ea1

## Scope
Processed manifest contains one source file in btrfs convert negative tests:
- `sources/base-system/btrfs-progs/tests/convert-tests/007-unsupported-block-sizes/test.sh`

## Group Summary
The group validates conversion rejection rules for small ext4 block sizes. The test script sets up ext4 filesystems with `1024` and `2048` byte blocks, prepares data, and asserts `btrfs-convert` failure, except for a config-gated experimental path where the `2048` case is intentionally skipped.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/convert-tests/007-unsupported-block-sizes/test.sh_research.md`
