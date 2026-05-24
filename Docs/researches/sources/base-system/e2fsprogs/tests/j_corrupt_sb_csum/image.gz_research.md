# Research: sources/base-system/e2fsprogs/tests/j_corrupt_sb_csum/image.gz

Source group: `group-001840-e3a46fcd681a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/j_corrupt_sb_csum/expect`
- **Purpose**: Golden output for the test case `"corrupt sb csum (csum v3)"`; defines exact expected behavior/logs.
- **Important checks encoded**:
  - First `fsck` run reports `Journal superblock is corrupt.`, applies fix, marks filesystem modified, and exits with status `1`.
  - Second `fsck` run is clean and exits `0`.
  - `debugfs: cat /a` returns a long `a...` payload, confirming file data survives repair.
- **Integration role**: Final `cmp` in `script` compares produced log to this file after filtering path noise.
- **Risks**:
  - Very brittle to wording/order changes in `e2fsck` or `debugfs` output.
  - Any formatting drift in pass messages or prompts causes false failures.
- **Study notes**: This file documents the intended repair lifecycle: detect corruption -> repair once -> verify idempotent clean check -> verify data readability.

### `sources/base-system/e2fsprogs/tests/j_corrupt_sb_csum/image.gz`
- **Purpose**: Compressed filesystem test image containing a crafted corruption scenario (journal superblock checksum issue, csum v3 path).
- **Important configuration/data role**:
  - Decompressed into `$TMPFILE` and passed to `fsck`/`debugfs`.
  - Acts as fixed binary fixture for deterministic regression testing.
- **Dependencies**: `gzip -d` in script; `fsck` and `debugfs` operate on decompressed image.
- **Integration role**: Core input artifact that triggers the specific corruption/repair path validated by `expect`.
- **Risks**:
  - Binary fixture is opaque in review; corruption intent is not self-describing.
  - If fixture format assumptions change across tool versions, test may fail non-obviously.
- **Study notes**: Treat as immutable test vector; behavior is interpreted through `expect` + script flow, not by reading blob contents directly.

### `sources/base-system/e2fsprogs/tests/j_corrupt_sb_csum/name`
- **Purpose**: Human-readable test label: `corrupt sb csum (csum v3)`.
- **Integration role**: Used by harness/logging to identify the case in output and status files.
- **Study notes**: Confirms target scope is journal superblock checksum corruption under checksum v3 format.

### `sources/base-system/e2fsprogs/tests/j_corrupt_sb_csum/script`
- **Purpose**: Executes the regression test end-to-end: prepare image, run `fsck` twice, verify content with `debugfs`, normalize output, compare to golden file.
- **Important symbols/configuration**:
  - Inputs/tools: `$DEBUGFS_EXE`, `$FSCK`, `$DEBUGFS`, `$cmd_dir/filter.sed`, `$TMPFILE`, `$test_dir`.
  - `IMAGE=$test_dir/image.gz`, `OUT=$test_name.log`.
  - `FSCK` invocations: `-fy -N test_filesys`.
  - Explicitly appends `Exit status is $status` after each `fsck` run.
- **Dependencies**:
  - Requires executable `debugfs` or test is skipped.
  - Requires gzip/gunzip, sed, cmp, diff, and harness-provided env vars.
- **Integration role**:
  - Produces normalized log via `filter.sed` and path substitution (`$TMPFILE` -> `test.img`).
  - Determines pass/fail via `cmp -s $OUT $EXP`.
- **Risks / notable issues**:
  - In `expect.gz` path, output is redirected to `$EXP1` but variable set is `EXP`; this looks like a likely typo/bug and can break compressed-expect handling.
  - Unquoted shell vars (`$TMPFILE`, `$test_dir`, etc.) can misbehave with spaces/special chars.
  - Output-coupled assertions are fragile to benign message changes.
- **Study notes**:
  - The two-pass `fsck` pattern validates both repair action and post-repair cleanliness (idempotence).
  - `debugfs cat /a` is a lightweight data-integrity check after metadata repair.

