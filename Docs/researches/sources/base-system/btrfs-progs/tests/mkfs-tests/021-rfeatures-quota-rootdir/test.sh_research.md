# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/021-rfeatures-quota-rootdir/test.sh

Source group: `group-001114-5d5e39a486bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/btrfs-progs/tests/mkfs-tests/021-rfeatures-quota-rootdir/test.sh`

**Purpose**
- Validates that `mkfs.btrfs` can create a filesystem with the `quota` feature enabled (`-O quota`) while populating initial content from `--rootdir`.
- Confirms resulting on-disk structures pass `btrfs check`, including qgroup/quota reporting.

**Important symbols / configuration**
- `source "$TEST_TOP/common"`: pulls shared test harness functions/vars.
- Prereq gates:
  - `check_prereq mkfs.btrfs`, `check_prereq btrfs`
  - `check_global_prereq mknod`, `check_global_prereq dd`
- Environment/setup:
  - `setup_root_helper`, `prepare_test_dev`
  - Uses `$SUDO_HELPER`, `$TOP`, `$TEST_DEV`, `$TEST_TOP` from harness.
- Test data construction:
  - Deep/large directory fanout: `seq -w 0 8192` creates 8k+ dirs to stress metadata population.
  - Multiple file sizes (`1K`..`8K`, `1M`..`8M`) via `dd` for varied data extents.
- Core operation under test:
  - `mkfs.btrfs -f --rootdir "$tmp" -O quota "$TEST_DEV"`
- Validation:
  - `btrfs check "$TEST_DEV"`
  - `btrfs check --qgroup-report "$TEST_DEV"`

**Dependencies**
- External binaries: `mkfs.btrfs`, `btrfs`, `dd`, `mknod` (global).
- Privilege path through `$SUDO_HELPER`.
- Shared test framework functions from `common`.

**Integration role**
- Part of mkfs feature regression coverage (`mkfs-tests`), specifically quota-rootdir interaction.
- Acts as a functional + structural integrity test: content import at mkfs time plus quota metadata sanity in post-check.

**Risks / limitations**
- Explicitly does not cover socket inode import in rootdir (comment notes no easy socket creation tool in this test).
- Heavy dir creation (8193 dirs) may increase runtime on slow CI/storage.
- Relies on `btrfs check` behavior as oracle; does not assert finer-grained expected qgroup values, only consistency/reportability.

**Study notes**
- Good example of “stress metadata + mixed file sizes” pattern for mkfs/rootdir tests.
- Shows expected cleanup pattern: remove source temp tree after mkfs, then verify only target device state.
- If extending coverage, likely additions are special file types (socket) and explicit qgroup accounting assertions.

