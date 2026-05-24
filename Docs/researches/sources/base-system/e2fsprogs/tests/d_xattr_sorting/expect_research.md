# Research: sources/base-system/e2fsprogs/tests/d_xattr_sorting/expect

Source group: `group-001592-c4183fb4e895`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/d_xattr_sorting/expect`

- **Purpose**: Golden output for the `d_xattr_sorting` test; defines exact expected behavior of `debugfs` extended-attribute set/list/get operations and final `e2fsck` verification.
- **Important symbols/configuration**:
  - Verifies command transcript lines (`ea_set`, `ea_list`, `ea_get`, `e2fsck`) and explicit `Exit status is 0` after each step.
  - Expected `ea_list /` order is:
    - `user.moo`
    - `security.imb`
    - `security.SMEG64`
  - Includes expected missing-key behavior: `ea_get / nosuchea` prints key-not-found text but still ends with `Exit status is 0`.
- **Dependencies**: Implicitly depends on stable output formatting from `debugfs`, `mke2fs`, and `e2fsck` (after filtering in script).
- **Integration role**: Used by `cmp` in the script as pass/fail oracle for regression detection.
- **Risks**:
  - Brittle to output wording/order changes across tool versions.
  - Case-sensitive attribute names (`SMEG64` vs `imb`) are part of ordering expectation and can fail if sorting rules change.
- **Study notes**:
  - This file encodes both functional correctness and CLI UX contract (messages + statuses), not just data correctness.

## FILE: `sources/base-system/e2fsprogs/tests/d_xattr_sorting/name`

- **Purpose**: Human-readable description string: `sort extended attributes in debugfs`.
- **Important symbols/configuration**: Single-line metadata consumed by test harness (`$test_description`).
- **Dependencies**: Depends on harness conventions for `name` files.
- **Integration role**: Appears in status lines (`ok`/`failed`/`skipped`) for reporting clarity.
- **Risks**: Minimal; only affects diagnostics/readability.
- **Study notes**: Useful when tracing large suite output to identify intent quickly.

## FILE: `sources/base-system/e2fsprogs/tests/d_xattr_sorting/script`

- **Purpose**: Executes the end-to-end test scenario that validates debugfs xattr handling and sorted listing behavior on a fresh ext filesystem image.
- **Important symbols/configuration**:
  - Guard: skips if `$DEBUGFS_EXE` is not executable.
  - Core vars: `OUT`, `EXP`, `VERIFY_FSCK_OPT=-yf`, `TMPFILE`, `test_name`, `test_dir`, `cmd_dir`.
  - Filesystem setup: `dd` creates 512 KiB image; `mke2fs -Fq -b 1024`.
  - Test data: temp file `B` containing 256 `x` bytes via Perl.
  - Xattr operations:
    - `ea_set -f $B / security.SMEG64`
    - `ea_set -f $B / security.imb`
    - `ea_set / user.moo cow`
    - `ea_list /`
    - `ea_get` for both security attrs and missing key `nosuchea`
  - Integrity check: `$FSCK $VERIFY_FSCK_OPT -N test_filesys $TMPFILE`.
  - Output normalization: `sed -f $cmd_dir/filter.sed`.
  - Verification: `cmp -s $OUT $EXP`; on failure writes diff to `$test_name.failed`.
- **Dependencies**:
  - External tools: `dd`, `mktemp`, `perl`, `sed`, `cmp`, `diff`.
  - e2fsprogs tools/harness vars: `$DEBUGFS`, `$MKE2FS`, `$FSCK`, `$TMPFILE`, `$DIFF_OPTS`.
  - Filter script: `filter.sed`.
- **Integration role**: Standard harness test script producing `.ok`/`.failed` artifacts and deterministic logs for CI/regression runs.
- **Risks**:
  - Uses many unquoted vars/paths; spaces in paths or unusual env values could break execution.
  - Assumes stable command output structure post-filtering.
  - `ea_get / nosuchea` expecting exit status 0 may hide semantic error signaling changes.
- **Study notes**:
  - The test is primarily about ordering + retrieval correctness, secondarily about fs consistency after xattr writes.
  - `VERIFY_FSCK_OPT` and `-N test_filesys` suggest harness-controlled fsck output normalization rather than strict raw fsck invocation semantics.

