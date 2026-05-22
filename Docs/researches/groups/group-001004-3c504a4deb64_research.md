# Group Research Trace: group-001004-3c504a4deb64

## Scope Summary
This group covers the fsck test case directory `sources/base-system/btrfs-progs/tests/fsck-tests/068-orphan-dev-extent/` with two artifacts:
- `.lowmem_repairable` (empty lowmem-repair beacon)
- `default.img.xz` (compressed binary corruption fixture)

## Group Findings
- The case is an image-only fsck test directory (no local `test.sh`), so execution relies on shared harness flow in `tests/fsck-tests.sh` + `tests/common`.
- `.lowmem_repairable` is a control-plane marker that affects lowmem repair argument override behavior.
- `default.img.xz` is a small XZ container (1784 B, CRC64) with 3072 B uncompressed payload used as deterministic fsck input.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/068-orphan-dev-extent/.lowmem_repairable_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/068-orphan-dev-extent/default.img.xz_research.md`

## Manifest Coverage Check
Manifest entries: 2
Per-file docs produced: 2
Coverage status: complete.
