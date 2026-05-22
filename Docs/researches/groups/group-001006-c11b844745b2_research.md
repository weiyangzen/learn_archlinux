# Group Research: group-001006-c11b844745b2

## Scope Summary
This group covers one fsck test-case directory in btrfs-progs tests:
`sources/base-system/btrfs-progs/tests/fsck-tests/070-missing-inode-ref`.

The pair of files implements a standard image-based fsck regression case:
- `default.img.xz`: compressed fixture image consumed by generic fsck test flow.
- `.lowmem_repairable`: sentinel enabling lowmem repair-mode execution for this case.

## Integration Notes
- Execution path uses `fsck-tests.sh` Type-1 flow (no local `test.sh`): find image -> extract/restore -> `btrfs check` -> `btrfs check --repair --force` -> verify.
- Lowmem behavior is driven by test overrides and guarded by `.lowmem_repairable` via `common.local::_skip_spec()`.

## Risks Across Group
- Coverage is highly convention-based (file names/locations drive behavior).
- Binary fixture is opaque and sensitive to accidental replacement.
- Missing sentinel reduces lowmem repair validation without obvious per-test failure messaging.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/070-missing-inode-ref/.lowmem_repairable_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/070-missing-inode-ref/default.img.xz_research.md`
