# Research: sources/base-system/btrfs-progs/tests/convert-tests/015-no-rollback-after-balance/test.sh

## Purpose
This test validates a safety invariant of `btrfs-convert`: once a converted filesystem has been balanced, rollback (`btrfs-convert -r`) must be refused, and metadata needed for integrity checks remains intact.

## Important symbols and config
- `source "$TEST_TOP/common"` and `source "$TEST_TOP/common.convert"`: pulls in the btrfs-progs test harness helpers.
- `check_prereq btrfs-convert` and `check_global_prereq mke2fs`: enforces required binaries before execution.
- `setup_root_helper`, `prepare_test_dev`: prepares privileged execution and scratch block device/file.
- `convert_test_prep_fs ext4 mke2fs -t ext4 -b 4096`: creates an ext4 source fs with 4 KiB block size and enough data to make rollback constraints meaningful.
- `convert_test_do_convert "" 4096`: converts ext4 to btrfs using 4096 metadata assumptions in test harness.
- `"$TOP/btrfs" balance start --full-balance "$TEST_MNT"`: intentionally mutates chunk layout so rollback preconditions are violated.
- `run_mustfail ... "$TOP/btrfs-convert" -r "$TEST_DEV"`: core assertion that rollback is rejected.
- `"$TOP/btrfs" check "$TEST_DEV"`: validates btrfs consistency after failed rollback attempt.
- `e2fsck -fn "$TEST_MNT/ext2_saved/image"`: read-only check of preserved original ext image (`ext2_saved/image`) created by convert.

## Dependencies
- Runtime tools: `btrfs-convert`, `btrfs`, `mke2fs`, `e2fsck`, mount/umount support, and sudo/root helper wiring.
- Test framework: helper functions and env vars from `common` + `common.convert` (`run_check`, `run_mustfail`, `TEST_DEV`, `TEST_MNT`, `TOP`, `SUDO_HELPER`).

## Integration role
- Belongs to convert test suite case `015-no-rollback-after-balance`.
- Acts as a regression guard for rollback eligibility logic in `btrfs-convert` after post-conversion balancing.
- Cross-validates both sides of conversion artifacts:
  - btrfs side remains checkable (`btrfs check`).
  - saved ext image remains fsck-clean (`e2fsck -fn`).

## Risks and edge cases
- Assumes `--full-balance` reliably places filesystem in a non-rollbackable state; behavior drift in balance semantics could weaken coverage.
- The test depends on harness-created data volume being "large enough"; if fixture generation changes, rollback-failure trigger may become flaky.
- Uses `btrfs check` without extra flags; severe corruption classes might not be fully exercised.
- Root-helper and mount lifecycle are critical; environment issues can produce false negatives unrelated to convert logic.

## Study notes
- The scenario checks refusal behavior plus non-destructive failure handling (no damage to either current btrfs or saved legacy image).
- Useful to pair with neighboring convert tests that cover successful rollback paths to understand precise rollback eligibility boundaries.
- The ext image path name remains `ext2_saved/image` even when source fs is ext4; this is historical naming from convert internals, not a test bug.
