# Research: sources/base-system/e2fsprogs/tests/f_bigalloc_badinode/expect.1

Source group: `group-001628-6b3a2dfc479b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_bigalloc_badinode/expect.1`
- **Purpose:** Golden output for the first `e2fsck` run where corruption is present and repaired interactively.
- **Important behavior captured:** In Pass 2, `Symlink /testfile (inode #12) is invalid.` then `Clear? yes`; filesystem is modified; exit status `1` (errors found/fixed).
- **Integration role:** Verifies this test case triggers invalid-symlink inode detection specifically on a bigalloc ext4 image and that repair path is taken.
- **Risks/fragility:** Highly text-sensitive; wording/order changes in `e2fsck` output can fail test even if semantics are unchanged.
- **Study notes:** Exit code distinction is central: `1` here means “fixed issues,” not clean pass.

### `sources/base-system/e2fsprogs/tests/f_bigalloc_badinode/expect.2`
- **Purpose:** Golden output for a follow-up clean `e2fsck` run after repair.
- **Important behavior captured:** All 5 passes complete with no error prompt; exit status `0`.
- **Integration role:** Confirms repair from the first run persists and filesystem metadata is now consistent.
- **Risks/fragility:** Also output-format sensitive; relies on stable summary line and pass order.
- **Study notes:** Pairing with `expect.1` forms a two-phase validation: detect/fix, then verify clean state.

### `sources/base-system/e2fsprogs/tests/f_bigalloc_badinode/name`
- **Purpose:** Human-readable test description: `delete bad inode handling for bigalloc filesystems`.
- **Integration role:** Used by harness/reporting to label test intent.
- **Study notes:** Signals regression target is inode-deletion/cleanup logic under bigalloc, not generic fsck behavior.

### `sources/base-system/e2fsprogs/tests/f_bigalloc_badinode/script`
- **Purpose:** Builds a minimal bigalloc ext4 image, injects a crafted bad inode/symlink scenario, then runs shared `e2fsck` test driver.
- **Important symbols/configuration:**
- `DEBUGFS_EXE` gate: skips test if `debugfs` unavailable.
- `SKIP_GUNZIP="true"`: indicates raw test bits handling (no decompression step).
- `TEST_DATA="$test_name.tmp"`: temporary payload derived from `$TEST_BITS` via `dd`.
- `mke2fs` options: `-t ext4 -O bigalloc -C 16384` on a `1M` image (`$TMPFILE`).
- `debugfs` commands: `write ... testfile`, then `set_inode_field testfile i_mode 0120000` to force symlink mode and create invalid inode state.
- Sources `. $cmd_dir/run_e2fsck` for standardized execution/expect comparison.
- Cleanup: removes temp file and unsets `E2FSCK_TIME`/`TEST_DATA`.
- **Dependencies:** `dd`, `touch`, `mke2fs` (`$MKE2FS`), `debugfs` (`$DEBUGFS`), test harness vars (`$TEST_BITS`, `$TMPFILE`, `$cmd_dir`, `$test_name`, `$test_description`).
- **Integration role:** Scenario generator for the expectations in `expect.1`/`expect.2`; ties into common fsck harness via `run_e2fsck`.
- **Risks/fragility:** Depends on inode numbering/behavior from tiny FS layout; shell unquoted vars may break with spaces (likely controlled in harness); tool availability controls skip behavior.
- **Study notes:** Core trick is mode-forcing an object to symlink type after writing data, provoking directory-structure validation in Pass 2.

