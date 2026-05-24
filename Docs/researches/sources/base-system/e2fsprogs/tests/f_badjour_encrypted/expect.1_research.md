# Research: sources/base-system/e2fsprogs/tests/f_badjour_encrypted/expect.1

Source group: `group-001615-cac7ffc753b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/f_badjour_encrypted/expect.1`
- **Purpose:** Golden output for the first `e2fsck` pass on a deliberately corrupted ext4 image where journal metadata is invalid.
- **Important behavior captured:**
  - Detects invalid journal at inode 8 and deletes it.
  - Clears stale journal inode data.
  - Repairs block bitmap/free-block counters.
  - Recreates a fresh journal (`1024 blocks`).
  - Filesystem is modified; expected `Exit status is 1` (errors fixed).
- **Integration role:** Verifies interactive repair flow and that `e2fsck` performs the full recovery sequence for this corruption pattern.
- **Risks:** Output is highly text-fragile (prompt wording/counts/layout changes in `e2fsck` can break test without semantic regression).
- **Study notes:** Use this with `script` + harness logic to confirm which prompts are auto-answered and why first pass must be “modified”.

## FILE: `sources/base-system/e2fsprogs/tests/f_badjour_encrypted/expect.2`
- **Purpose:** Golden output for a second `e2fsck` run after repairs from pass 1.
- **Important behavior captured:**
  - Clean 5-pass check with no fixes requested.
  - Expected `Exit status is 0` (clean filesystem).
- **Integration role:** Confirms idempotence/stability: after one repair run, subsequent check should be clean.
- **Risks:** Also text-fragile; summary stats can shift if filesystem creation defaults change.
- **Study notes:** Pair with `expect.1` to validate “repair then clean” two-phase invariant.

## FILE: `sources/base-system/e2fsprogs/tests/f_badjour_encrypted/name`
- **Purpose:** Human-readable test description: “journal inode has encrypt flag”.
- **Important symbol/configuration:** Names the corruption model under test (journal inode flag mutation involving encryption bit).
- **Integration role:** Used by test harness/reporting to label this case.
- **Risks:** Minimal; ambiguity only if flag semantics evolve.
- **Study notes:** Treat as the intent anchor when reconciling `script` mutation and expected `e2fsck` behavior.

## FILE: `sources/base-system/e2fsprogs/tests/f_badjour_encrypted/script`
- **Purpose:** Constructs the test image, injects journal-inode flag corruption, then runs shared `e2fsck` test driver.
- **Important symbols/configuration:**
  - `DEBUGFS_EXE` gate: skips test if `debugfs` unavailable.
  - `LOG=$test_name.log`: captures command logs.
  - `mke2fs`: creates `ext4`, `1K` block size, `2M` image.
  - `debugfs -w -R 'set_inode_field <8> flags 0x80800'`: mutates inode 8 flags (journal inode).
  - `SKIP_GUNZIP="true"` before sourcing `run_e2fsck`.
- **Dependencies:** `mke2fs`, `debugfs`, environment vars (`TMPFILE`, `cmd_dir`, tool paths), and shared harness script `run_e2fsck`.
- **Integration role:** Reproducible setup + execution wrapper for this regression case in the e2fsprogs test suite.
- **Risks:**
  - Hardcoded inode/flag value assumes ext4 journal inode conventions.
  - Tool/version differences may alter expected textual output/statistics.
- **Study notes:** Review `run_e2fsck` to see expected-answer automation and how `expect.1`/`expect.2` are matched.

