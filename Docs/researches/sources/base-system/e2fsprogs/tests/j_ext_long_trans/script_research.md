# Research: sources/base-system/e2fsprogs/tests/j_ext_long_trans/script

Source group: `group-001844-11f74d90e1e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/j_ext_long_trans/expect`
- **Purpose**: Golden output for the `j_ext_long_trans` regression test; defines exact expected console transcript for pass/fail comparison.
- **Important symbols/configuration reflected**
  - External journal UUID: `1db3f677-6832-4adb-bafc-8e4059c30a34`.
  - Superblock journal linkage set via `debugfs` (`has_journal`, `journal_dev 0x9999`, `journal_uuid ...`).
  - Journal dump check expects many descriptor blocks and a commit block at block `4135`, then journal end.
  - Final fsck phase expects filesystem corruption/recovery behavior and `Exit status is 1`.
- **Dependencies implied**: Output format of `mke2fs`, `debugfs`, and `e2fsck`/`fsck` (including wording/prompts and block accounting lines).
- **Integration role**: Acts as oracle for `cmp`/`diff` in test harness; validates long external-journal transaction replay plus destructive free-space overwrite scenario.
- **Risks**
  - Highly brittle to message formatting/version drift in e2fsprogs tools.
  - Locale or platform output variance could cause false failures.
- **Study notes**
  - This test intentionally transitions from a clean fsck (`status 0`) to a damaged/recovered fsck (`status 1` + “FILE SYSTEM WAS MODIFIED”).
  - The long sequence of `descriptor block` lines is the core signal that large journal transaction layout is being exercised.

### `sources/base-system/e2fsprogs/tests/j_ext_long_trans/name`
- **Purpose**: Human-readable test description: “transaction nuking free space w/ ext. journal”.
- **Integration role**: Display label in harness status lines (`ok`/`failed`), helps categorize regression intent quickly.
- **Study notes**: Confirms scenario focus is external journal plus deliberate free-space destruction.

### `sources/base-system/e2fsprogs/tests/j_ext_long_trans/script`
- **Purpose**: End-to-end test driver that creates an ext4 fs with external journal, injects journal metadata, runs fsck, corrupts blocks via journal write commands, and verifies recovery behavior against `expect`.
- **Important symbols/configuration**
  - Environment/tool vars: `DEBUGFS_EXE`, `MKE2FS`, `DEBUGFS`, `FSCK`, `TMPFILE`, `test_name`, `test_description`, `cmd_dir`, `DIFF_OPTS`.
  - Filesystem/journal setup:
    - Journal device file: `JNLFILE=$TMPFILE.jnl`.
    - Journal FS: `mke2fs ... -O journal_dev ... -U <uuid>`.
    - Main FS: `mke2fs ... -O ^has_journal`.
    - Manual superblock edits via `debugfs` `feature/ssv`.
  - Corruption step:
    - `debugfs` commands `jo -f`, `jw -b 259-4356 /dev/zero`, `jc` to overwrite a large block range.
  - Validation:
    - First fsck expected clean exit.
    - `debugfs logdump -c -f` output captured.
    - Second fsck expected repair/modification exit.
    - `sed` filtering normalizes logdump command line before `cmp`.
- **Dependencies**
  - Runtime tools: `debugfs`, `mke2fs`, `fsck/e2fsck`, `gunzip`, `sed`, `cmp`, `diff`.
  - Optional artifact capture via `JOURNAL_DUMP_DIR`.
  - Shared harness conventions for `.ok` / `.failed` markers.
- **Integration role**: Regression test in e2fsprogs suite ensuring fsck/journal handling remains stable under long external journal transactions and free-space destruction.
- **Risks**
  - Possible typo/fragility: `gunzip ... > $EXP1` while `EXP=$test_name.tmp` (depends on whether `EXP1` is defined externally).
  - `FSCK_OPT=-fy` is set but not used directly (may be legacy/harness artifact).
  - Output-based matching is sensitive to upstream wording changes.
- **Study notes**
  - The test is not just “fsck succeeds”; it checks specific repair prompts/accounting deltas after induced damage.
  - Preserving deterministic UUID and block ranges is critical to keep expected transcript stable.

