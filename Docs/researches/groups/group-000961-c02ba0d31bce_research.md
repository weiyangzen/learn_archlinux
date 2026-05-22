# Group Research Trace: `group-000961-c02ba0d31bce`

## Group Scope
Focused on fsck test case `023-qgroup-stack-overflow` under `btrfs-progs`, covering one binary image fixture and one Bash harness script.

## Summary
- The binary `.raw.xz` file is a crafted regression fixture (256 MiB uncompressed) designed to trigger historical qgroup/tree-reloc stack-overflow behavior.
- `test.sh` integrates that fixture with shared `btrfs-progs` test infrastructure and executes `btrfs check` against all case images.
- Combined, they provide regression protection for a previously fixed stack-overflow defect in qgroup verification path handling relocation trees.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/023-qgroup-stack-overflow/quota_balance_loop_backref.raw.xz_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/023-qgroup-stack-overflow/test.sh_research.md`

## Notes
All required manifest files were read from local workspace and documented. Only `Docs/researches` outputs for this group were created.
