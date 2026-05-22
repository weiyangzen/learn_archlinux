# Group Research Trace: group-000991-b871e1b6cb10

## Scope Summary
This group covers one Btrfs fsck test case directory focused on orphan-directory handling:
- One compressed binary filesystem fixture (`default.img.xz`).
- One shell test driver (`test.sh`) that runs `btrfs check` through shared harness helpers.

Primary behavioral expectation: `btrfs check` should not flag/repair this orphan-directory state incorrectly; normal orphan cleanup path is expected to handle it.

## Per-File Research Docs Written
1. `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/054-orphan-directory/default.img.xz_research.md`
2. `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/054-orphan-directory/test.sh_research.md`

## Notes
- All manifest-listed files were read from local workspace.
- Binary fixture was documented via metadata/provenance and surrounding script context.
