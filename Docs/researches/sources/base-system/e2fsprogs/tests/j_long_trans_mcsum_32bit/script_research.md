# Research: sources/base-system/e2fsprogs/tests/j_long_trans_mcsum_32bit/script

Source group: `group-001849-f7615e1f2588`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/j_long_trans_mcsum_32bit/expect`

- **Purpose**: Golden output for a journal-corruption/recovery regression test on an ext4 image created with `metadata_csum` but without `64bit`. It captures both a clean initial `fsck` pass (`Exit status is 0`) and a post-corruption repair run (`Exit status is 1`, filesystem modified).
- **Important signals**:
  - Early warning about missing `64bit` and reduced checksum strength.
  - Journal feature transition from `(none)` to `journal_checksum_v3` after debugfs journal operations.
  - `debugfs logdump -c` expects a long sequence of descriptor blocks and a commit block, then journal end.
  - Second `fsck` shows invalid journal, root inode damage, bitmap/count inconsistencies, journal recreation, and final “FILE SYSTEM WAS MODIFIED”.
- **Dependencies implied by output**: `mke2fs`, `e2fsck`, `dumpe2fs`, `debugfs` behavior and message text stability.
- **Integration role**: Acts as strict oracle for `script` output comparison (`cmp`/`diff`) in e2fsprogs test harness.
- **Risks**:
  - Highly brittle to wording/order changes in e2fsprogs tool output.
  - Large deterministic block listings make benign format changes look like regressions.
- **Study notes**:
  - This test validates that journal nuking in a “long transaction” scenario triggers recoverable corruption handling.
  - Status-code split is intentional: first pass clean, second pass requires fixes.

## FILE: `sources/base-system/e2fsprogs/tests/j_long_trans_mcsum_32bit/name`

- **Purpose**: Human-readable test descriptor: “trans nuking free space 32bit,meta_csum”.
- **Important symbols/config**: Encodes scenario tags (`32bit`, `meta_csum`, transaction/journal free-space nuking).
- **Dependencies**: Consumed by harness variables like `$test_description`.
- **Integration role**: Appears in pass/fail/skipped status lines for this test case.
- **Risks**: Minimal functional risk; misleading wording would mainly hurt diagnosability.
- **Study notes**: Name aligns with script options `-O ^64bit,...,metadata_csum` and journal overwrite behavior.

## FILE: `sources/base-system/e2fsprogs/tests/j_long_trans_mcsum_32bit/script`

- **Purpose**: End-to-end test driver that creates a filesystem, verifies baseline fsck, corrupts journal space via debugfs, inspects journal layout, reruns fsck, normalizes output, and compares to expected output.
- **Important symbols/configuration**:
  - `-O ^64bit,has_journal,metadata_csum` with 1KiB blocks and 524288 blocks total.
  - `FSCK_OPT=-fy`; explicit `-N test_filesys` labeling.
  - Debugfs command file:
    - `jo -c`
    - `jw -b 260-4356 /dev/zero` (journal overwrite range)
    - `jc`
  - Output normalization via `filter.sed` and temp path substitution.
- **Dependencies**:
  - Executables/env: `$DEBUGFS_EXE`, `$MKE2FS`, `$FSCK`, `$DUMPE2FS`, `$DEBUGFS`, `gunzip`, `sed`, `cmp`, `diff`.
  - Harness vars/files: `$test_name`, `$test_description`, `$test_dir`, `$cmd_dir/filter.sed`, `$TMPFILE`, optional `$JOURNAL_DUMP_DIR`.
- **Integration role**: Canonical regression test under e2fsprogs test suite; emits `.ok` or `.failed` artifacts for harness consumption.
- **Risks**:
  - Potential variable bug: `gunzip ... > $EXP1` while `EXP` is set; if `$EXP1` is unset, compressed-expect path handling may fail.
  - Output-text coupling makes test fragile across upstream message changes.
  - Assumes debugfs command semantics and block-range behavior remain stable.
- **Study notes**:
  - Two-phase fsck status expectation is core to intent.
  - Journal dump copy hook (`$JOURNAL_DUMP_DIR`) is useful for forensic triage when failures occur.

