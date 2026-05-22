# Group Research: group-000959-758aea7c10c6

## Scope Summary
This group covers one fsck regression test case directory in `btrfs-progs` with:
- one binary fixture image (`dropped-snapshot.img`), and
- one shell driver (`test.sh`) that asserts absence of a specific `btrfs check` allocation/chunk error message.

Together they represent an image-driven regression scenario for partially dropped snapshot handling.

## Cross-File Integration
- `test.sh` relies on shared harness helpers from `tests/common` and delegates image discovery to `check_all_images`.
- `dropped-snapshot.img` is the only local fixture consumed by the case and is the core provenance artifact for behavior reproduction.
- The case is wired into the broader fsck suite via directory conventions used by `fsck-tests.sh`.

## Risks Across Group
- Strong coupling to exact checker output wording.
- Binary fixture is opaque and hard to regenerate/audit semantically.
- Minor script bug (`$img` vs `$image`) degrades diagnostic quality on failure.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/021-partially-dropped-snapshot-case/dropped-snapshot.img_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/021-partially-dropped-snapshot-case/test.sh_research.md`
- `Docs/researches/groups/group-000959-758aea7c10c6_research.md`
