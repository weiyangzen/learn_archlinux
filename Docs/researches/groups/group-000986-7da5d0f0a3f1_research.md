# Group Research: group-000986-7da5d0f0a3f1

## Scope Summary
This group covers one fsck regression test case in `btrfs-progs` for directory hard-link corruption detection:
- One binary compressed fixture image (`default.img.xz`).
- One shell test driver (`test.sh`) that asserts `btrfs check` must fail on the fixture.

Together they enforce a regression expectation: invalid directory link topology must be detected by `btrfs check`.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/049-dir-hard-link/default.img.xz_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/049-dir-hard-link/test.sh_research.md`

## Integration Notes
- Test harness integration is via `source "$TEST_TOP/common"`, `check_prereq btrfs`, and `check_all_images`.
- The binary fixture is minimal (`1712 B` compressed, `3072 B` uncompressed) and intentionally opaque; correctness depends on preserving its crafted corruption properties.
