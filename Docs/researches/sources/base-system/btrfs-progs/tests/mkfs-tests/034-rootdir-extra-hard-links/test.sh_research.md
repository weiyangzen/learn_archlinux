# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/034-rootdir-extra-hard-links/test.sh

Source group: `group-001127-6cacf8292bb9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/btrfs-progs/tests/mkfs-tests/034-rootdir-extra-hard-links/test.sh`

**Purpose**
- Regression test for `mkfs.btrfs --rootdir` hard-link handling when a link set spans **inside** and **outside** the supplied rootdir.
- Verifies filesystem consistency post-image creation by running `btrfs check` on the test device.

**Important symbols / configuration**
- `source "$TEST_TOP/common"`: imports shared test harness helpers and environment.
- `prepare_test_dev`: allocates/prepares `$TEST_DEV` block device for mkfs tests.
- `tmpdir=$(_mktemp_dir mkfs-rootdir-hardlinks)`: isolated temp workspace.
- `run_check ...`: wrapper for command execution with failure handling/logging.
- `run_check_mkfs_test_dev --rootdir "$tmpdir/rootdir"`: invokes mkfs under test against prepared device.
- `$SUDO_HELPER "$TOP/btrfs" check "$TEST_DEV"`: privileged consistency validation.

**Dependencies**
- Bash test framework variables/functions from `common` (`run_check`, `prepare_test_dev`, `_mktemp_dir`, etc.).
- Built `btrfs` userspace tool at `$TOP/btrfs`.
- Privilege escalation helper via `$SUDO_HELPER`.
- A usable test block device bound to `$TEST_DEV`.

**Integration role in suite**
- Lives under `mkfs-tests`, so it targets mkfs population logic rather than runtime FS ops.
- Specifically guards behavior change described in comments: hard links should be split into separate inodes when links outside `--rootdir` would otherwise corrupt in-root link counts.
- Final `btrfs check` makes this a correctness gate, not just warning/output check.

**Risks / edge cases**
- Uses brace expansion `{1..10}`; assumes Bash (satisfied by shebang).
- Test relies on historical behavior assumptions in comments; if mkfs semantics evolve again, expected pass/fail rationale may drift.
- Does not assert warning text/count; only asserts end-state validity.
- If harness cleanup is external, temp artifact lifecycle depends on shared framework behavior.

**Study notes**
- Core reproduction pattern:
  1. Create inode with one link inside rootdir and another outside.
  2. Add many in-root hard links (`link0`..`link10`) to increase chance of warning paths.
  3. Build FS from rootdir.
  4. Run `btrfs check` to catch bad `nlink` accounting.
- Good reference when studying mkfs rootdir inode mapping and hard-link dedup/splitting policy.

