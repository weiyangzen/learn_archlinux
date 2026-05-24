# Research: sources/base-system/e2fsprogs/tests/j_long_trans_mcsum_64bit/expect

Source group: `group-001850-9b6feae57d7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/j_long_trans_mcsum_64bit/expect`
- **Purpose:** Golden output for a journal-corruption/recovery regression test on an ext4 image using `64bit` + `metadata_csum`; validates both normal fsck pass and destructive-repair pass.
- **Important signals:**  
  - Initial clean check ends with `Exit status is 0`.  
  - Journal feature transition is asserted: first `(none)`, later `journal_64bit journal_checksum_v3`.  
  - `debugfs logdump -c` is expected to find a long run of descriptor blocks and one commit block, then journal end marker.  
  - Second fsck run must detect invalid journal/root issues, repair bitmaps/counters, recreate journal, and end with `FILE SYSTEM WAS MODIFIED` plus `Exit status is 1`.
- **Dependencies implied:** Output format and wording from `mke2fs`, `e2fsck`, `dumpe2fs`, and `debugfs`; small textual changes in any tool can break this match.
- **Integration role:** Acts as strict oracle for `script` output after `filter.sed` normalization; test pass/fail is pure `cmp` against this file.
- **Risks:** Highly brittle to upstream message wording/order; long block-by-block logdump expectations make failures noisy and can hide the key semantic mismatch.
- **Study notes:** The scenario is “nuke free-space/journal area, then verify fsck recovery path.” Distinguish expected status semantics: `0` for clean, `1` for repaired.

## `sources/base-system/e2fsprogs/tests/j_long_trans_mcsum_64bit/name`
- **Purpose:** Human-readable test description string shown by harness.
- **Important symbols/configuration:** `trans nuking free space 64bit,meta_csum` encodes intent and feature set under test.
- **Dependencies:** Consumed by surrounding test framework variables (`$test_description`).
- **Integration role:** Appears in final `ok/failed` status line to identify this case in batch runs.
- **Risks:** Minimal technical risk; ambiguity risk is naming drift (`meta_csum` shorthand vs `metadata_csum` flag in script).
- **Study notes:** Name aligns with corruption pattern and ext4 feature matrix being exercised.

## `sources/base-system/e2fsprogs/tests/j_long_trans_mcsum_64bit/script`
- **Purpose:** End-to-end test driver: create fs, verify clean state, corrupt journal/free-space transaction via `debugfs`, inspect journal, run fsck repair, normalize output, compare to expected.
- **Important symbols/configuration:**  
  - Tool gates/vars: `$DEBUGFS_EXE`, `$MKE2FS`, `$FSCK`, `$DUMPE2FS`, `$DEBUGFS`, `$TMPFILE`.  
  - FS creation flags: `-b 1024 -O 64bit,has_journal,metadata_csum -T ext4 ... 524288`.  
  - Fsck mode: `-fy -N test_filesys` (force yes + named fs label in output).  
  - Debugfs journal commands file: `jo -c`, `jw -b 262-4358 /dev/zero`, `jc`, then `logdump -c`.  
  - Output pipeline: write to `$OUT.new`, sanitize with `filter.sed`, compare with `cmp`, store diff in `$test_name.failed`.
- **Dependencies:** Shell utilities (`gunzip`, `grep`, `sed`, `cmp`, `diff`, `cp`), e2fsprogs binaries, harness-provided dirs/vars (`$test_dir`, `$cmd_dir`, `$JOURNAL_DUMP_DIR`, `$DIFF_OPTS`).
- **Integration role:** Core executable artifact for this test case within e2fsprogs’ test harness; produces `.ok`/`.failed` markers for aggregate reporting.
- **Risks:**  
  - `gunzip < ... > $EXP1` appears inconsistent with `EXP=$test_name.tmp` and likely should target `$EXP`; as written, compressed-expect path may misbehave.  
  - `FSCK_OPT=-fy` is set but not used directly in this script (possible harness convention, or dead assignment).  
  - Strict textual comparison is fragile across tool output changes/locales.
- **Study notes:** The script intentionally validates journal feature mutation and recovery behavior, not just final fs consistency; keeping deterministic output filtering is critical for stability.

