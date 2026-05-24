# Research: sources/base-system/e2fsprogs/tests/u_compound_bad_rollback/script

Source group: `group-001963-a96b2cd8a344`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/u_compound_bad_rollback/script`

**Purpose**
- Exercises `e2undo` rollback behavior across a compound sequence of filesystem-mutating tools: `mke2fs`, `tune2fs`, `resize2fs`, and `e2fsck`, each run with `-z` undo logging.
- Validates rollback outcomes using whole-file checksums at key checkpoints.

**Important symbols / configuration**
- `test_description`: declares scenario intent (`e2undo with mke2fs/tune2fs/resize2fs/e2fsck -z`).
- Guard: runs only if `$RESIZE2FS_EXE` and `$E2UNDO_EXE` are executable.
- `TDB_FILE`: undo file prefix in `${TMPDIR:-/tmp}` with per-step suffixes `.0`–`.3`.
- `OUT=$test_name.log`: central log sink for command traces and checksum snapshots.
- Test image: `dd ... bs=1k count=512` creates a 512 KiB backing file.
- Filesystem ops:
  - `mke2fs` with ext4 profile and options `^metadata_csum,64bit`, `lazy_itable_init=1`, block size `1024`, size `256`.
  - `tune2fs -O metadata_csum`
  - `resize2fs ... 512`
  - `e2fsck -f -y -D`
- Integrity probes: `$CRCSUM` values `crc0..crc4` and post-undo `crc0_2..crc3_2`.

**Dependencies**
- External binaries/vars: `$MKE2FS`, `$TUNE2FS`, `$RESIZE2FS`, `$FSCK`, `$E2UNDO`, `$CRCSUM`, plus `dd`, `rm`, `ln`, `touch`, shell test utilities.
- Relies on harness-provided vars: `$TMPFILE`, `$test_name`, optional `$TMPDIR`.

**Integration role**
- Part of `e2fsprogs` test suite coverage for undo-log correctness when multiple tools mutate the same image.
- Produces pass/fail sentinel files (`$test_name.ok` or `$test_name.failed`) expected by higher-level test runners.
- Captures reproducible forensic data in `$test_name.log`.

**Risks / caveats**
- Equality checks are asymmetric by design: first three undos are expected to restore `crc4` (final post-`e2fsck` state), while undo of `.3` is expected to restore `crc3` (pre-`e2fsck` state). This can be misread as “rollback to original.”
- Heavy dependence on environment variables and tool availability; missing/misbound executables silently skip entire test due to outer guard.
- Uses raw full-file checksum comparisons only; no structural filesystem validation beyond what command exit/logs imply.
- `lazy_itable_init=1` may introduce behavior sensitive to tool/version timing, though checksum snapshots help detect drift.

**Study notes**
- This script is a good reference for understanding **undo file chaining semantics**: each `-z` log captures pre-change blocks for that specific operation, not a global transaction history.
- The naming (`compound_bad_rollback`) suggests intentional exploration of rollback order/expectation edge cases rather than simple “return to baseline” behavior.
- Reviewing generated log lines around each `crc*` checkpoint is the fastest way to reason about intended state transitions.

