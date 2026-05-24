# Research: sources/base-system/e2fsprogs/tests/j_ext_long_revoke_trans/script

Source group: `group-001843-bd2a9f9d3d8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/j_ext_long_revoke_trans/expect`

- **Purpose**: Golden output for a journal/recovery regression test that stresses a **long revoke transaction** using an external journal.
- **Important symbols/config evidence**:
  - Filesystem and journal created with 1K block size, ext4 profile, explicit journal UUID.
  - `debugfs` sets `has_journal`, `journal_dev=0x9999`, and `journal_uuid=1db3f677-6832-4adb-bafc-8e4059c30a34`.
  - `logdump -c` expects:
    - Sequence 1: many descriptor blocks, then commit.
    - Sequence 2: many revoke-table blocks (type 5), then commit.
- **Dependencies implied**: stable output format from `mke2fs`, `debugfs`, `e2fsck/fsck` passes, and journal logdump decoding.
- **Integration role**: authoritative comparison target for `script` via `cmp`; it proves both pre-recovery and post-recovery fsck exit status `0`.
- **Risks**:
  - Highly output-format-sensitive (tool wording/progress output changes can break test).
  - Assumes deterministic block placement/pattern for this setup.
- **Study notes**:
  - This test verifies that large revoke records in external journal do not corrupt recovery logic.
  - The second fsck run showing “recovering journal” then clean passes is the key success condition.

---

### `sources/base-system/e2fsprogs/tests/j_ext_long_revoke_trans/name`

- **Purpose**: Human-readable test label: “revoke trans nuking free space w/ ext. journal”.
- **Integration role**: consumed by harness for reporting (`$test_description`), especially pass/fail lines.
- **Study notes**: description aligns with script behavior: write/overwrite journal ranges to create heavy revoke activity.

---

### `sources/base-system/e2fsprogs/tests/j_ext_long_revoke_trans/script`

- **Purpose**: End-to-end test driver that constructs an ext4 fs + external journal, injects journal activity, verifies log structure, then verifies recovery.
- **Important symbols/configuration**:
  - Gate: skips if `debugfs` executable missing.
  - `FSCK_OPT=-fy`; output logs in `$test_name.log`.
  - External journal file: `JNLFILE=$TMPFILE.jnl`.
  - `mke2fs`:
    - journal device: `-O journal_dev -b 1024 -T ext4 -U <uuid>`.
    - data fs: `-O ^has_journal -b 1024 -T ext4`.
  - `debugfs` mutates superblock:
    - `feature has_journal`
    - `ssv journal_dev 0x9999`
    - `ssv journal_uuid <uuid>`
  - Journal writes via generated debugfs command file:
    - `jo`, `jw -b 259-4356 /dev/zero`, commit; then `jw -r 259-4356 /dev/zero`, commit.
  - Validation:
    - `debugfs logdump -c -f $JNLFILE`
    - fsck before/after journal manipulations
    - final `cmp` against expected transcript.
- **Dependencies**:
  - `debugfs`, `mke2fs`, `fsck/e2fsck`, `sed`, `cmp`, `diff`, `gunzip`.
  - Harness vars: `$TMPFILE`, `$test_name`, `$test_dir`, `$cmd_dir/filter.sed`, `$DIFF_OPTS`, `$JOURNAL_DUMP_DIR`.
- **Integration role**: regression test in e2fsprogs suite for journal revoke/recovery correctness with external journals.
- **Risks / sharp edges**:
  - Possible typo/bug: `gunzip ... > $EXP1` while `EXP=$test_name.tmp`; if `expect.gz` path is used, compare may reference wrong/uncreated file.
  - Sensitive to tool output normalization; relies on `filter.sed` plus one inline `sed` replacement.
  - Hard-coded UUID/device id/ranges assume specific debugfs semantics.
- **Study notes**:
  - The core scenario is “free-space nuking” by zero writes in journal ranges, then replay/recovery validation.
  - Keeping first fsck clean, then forcing journal contents, then second fsck recovery is the logical progression being asserted.

