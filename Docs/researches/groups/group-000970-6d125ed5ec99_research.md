# Group Research Trace: group-000970-6d125ed5ec99

## Scope Summary
This worker batch covers fsck test case `032-corrupted-qgroup` in `btrfs-progs`, including one executable test script and one binary corrupted filesystem fixture.

## Group Findings
- The test enforces expected corruption detection (`btrfs check` must fail) and expected repair viability (`btrfs check --repair --force` must succeed).
- The binary image is a compact, opaque fixture with structured binary and compressed regions, designed for deterministic regression coverage rather than human editing.
- There is a comment/intent mismatch in `test.sh` (orphan-item wording vs qgroup-focused implementation) that is a maintainability risk.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/032-corrupted-qgroup/qgroup_corrupted.img_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/032-corrupted-qgroup/test.sh_research.md`
