# Research: sources/base-system/e2fsprogs/tests/j_long_trans/script

Source group: `group-001848-2d5fdd10fa1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/j_long_trans/expect`

- **Purpose:** Golden output for the `j_long_trans` regression test. It records the full expected lifecycle: clean mkfs/fsck, forced journal corruption, `debugfs logdump` evidence, and subsequent fsck recovery/modification.
- **Important symbols/configuration reflected:** 1KiB blocksize FS (`262144` blocks), journal size (`8192` blocks), `test_filesys` fsck run labels, `debugfs` commands (`jw`, `jc`, `logdump -c`), expected descriptor/commit block sequence, and final fsck exit codes (`0` then `1` after repair-required run).
- **Dependencies implied:** `mke2fs`, `e2fsck`/`fsck.ext*`, `debugfs`, and stable test harness filtering/output normalization.
- **Integration role:** Acts as strict oracle for `cmp` in the script; validates that long transaction corruption is detected and repaired in a specific way (including journal deletion/regeneration and bitmap/count fixes).
- **Risks:** Highly brittle to message wording/ordering, fsck heuristic changes, platform differences, or formatting artifacts (progress backspaces/control chars). Any upstream output drift can fail test without functional regression.
- **Study notes:** The `logdump` pattern shows many descriptor blocks with one commit block, then invalid journal handling and large metadata reconciliation, consistent with “transaction nuking free space”.

## FILE: `sources/base-system/e2fsprogs/tests/j_long_trans/name`

- **Purpose:** Human-readable test description string: “transaction nuking free space”.
- **Important symbols/configuration:** Single-line label consumed by harness status output.
- **Dependencies:** Test runner conventions that read `name` for reporting.
- **Integration role:** Improves failure triage by summarizing scenario intent in pass/fail lines.
- **Risks:** Minimal; only reporting clarity impact.
- **Study notes:** Confirms scenario focus is free-space/metadata damage caused by journal transaction behavior.

## FILE: `sources/base-system/e2fsprogs/tests/j_long_trans/script`

- **Purpose:** End-to-end test driver that creates an ext4 image, verifies clean fsck, corrupts journal via `debugfs`, captures `logdump`, reruns fsck repair, normalizes output, and compares against `expect`.
- **Important symbols/configuration:**
  - `DEBUGFS_EXE` gate skips test if `debugfs` unavailable.
  - `FSCK_OPT=-fy` (auto-yes repairs), `OUT=$test_name.log`, `EXP` expected file handling.
  - `mke2fs` flags: `-F -o Linux -b 1024 -O has_journal -T ext4`.
  - Corruption payload: command file with `jo`, `jw -b 259-4356 /dev/zero`, `jc`.
  - Optional artifact capture via `JOURNAL_DUMP_DIR`.
  - Output normalization via `filter.sed` and temp-path substitution.
- **Dependencies:** Environment vars (`MKE2FS`, `FSCK`, `DEBUGFS`, `TMPFILE`, `cmd_dir`, etc.), shell utilities (`gunzip`, `sed`, `cmp`, `diff`, `cp`, `rm`), and harness conventions (`$test_name.ok`, `$test_name.failed`).
- **Integration role:** Regression guard for journal replay/repair behavior under long-transaction corruption; enforces deterministic textual output against oracle.
- **Risks:**
  - Likely bug: `gunzip < ... > $EXP1` writes to `EXP1`, but `EXP` is set to `$test_name.tmp`; `EXP1` is undefined in this snippet.
  - Output-based assertions are fragile across tool version/localization changes.
  - Hard-coded block range (`259-4356`) assumes specific journal/layout characteristics from this mkfs profile.
- **Study notes:** This test intentionally expects second fsck to modify filesystem (`Exit status is 1`), so “repair happened” is success, not failure.

