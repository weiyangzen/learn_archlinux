# Group Research Trace: group-001081-75ec9f7e5eb9

## Scope
Processed manifest entries for worker slot `14` in repository `learn_archlinux`.

## Group Summary
This group contains one Btrfs regression test script focused on qgroup reporting stability. The test prepares a filesystem, enables quota, creates/deletes alternating subvolumes, and verifies that `btrfs qgroup show --sort path` does not crash when stale qgroup/path state may exist.

## Per-file Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/misc-tests/059-qgroup-show-stale-qgroup-crash/test.sh_research.md`
