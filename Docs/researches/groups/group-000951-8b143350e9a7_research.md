# Group Research Trace: group-000951-8b143350e9a7

## Scope
Processed manifest entries for worker slot 14 in this group. The group contains one source file focused on btrfs fsck extent-tree rebuild behavior.

## Per-file Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/013-extent-tree-rebuild/test.sh_research.md`

## Group Summary
- The analyzed script is a targeted corruption-and-repair regression test.
- It validates that extent tree corruption is detected by `btrfs check`, then recovered using `--init-extent-tree`, and finally fully consistent on re-check.
- Main technical fragility is text parsing of `dump-tree` output to locate the extent root bytenr.
