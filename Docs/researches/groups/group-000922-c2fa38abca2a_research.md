# Group Research Trace: group-000922-c2fa38abca2a

## Scope
Manifest contains one source file from the Btrfs convert test suite focused on ReiserFS conversion rollback after deleting post-conversion files.

## Summary
- Reviewed `011-reiserfs-delete-all-rollback/test.sh` thoroughly.
- Confirmed it is a Bash integration test that:
  - creates/populates ReiserFS,
  - converts to Btrfs,
  - deletes almost all mounted files except rollback image,
  - rolls back to ReiserFS,
  - verifies checksums across multiple remounts.
- Coverage spans two feature modes (`default`, `block-group-tree`) and three Btrfs nodesize settings.

## Per-File Research Docs Written
1. `Docs/researches/sources/base-system/btrfs-progs/tests/convert-tests/011-reiserfs-delete-all-rollback/test.sh_research.md`
