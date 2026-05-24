# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/003-mixed-with-wrong-nodesize/test.sh

Source group: `group-001096-dad4fc85fe09`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/btrfs-progs/tests/mkfs-tests/003-mixed-with-wrong-nodesize/test.sh`

**Purpose**
- Negative mkfs test ensuring mixed block-group mode (`-M`) rejects mismatched `sectorsize` and `nodesize`.
- Encodes rule: in mixed mode, sector size and node size must be equal.

**Important symbols / configuration**
- `source "$TEST_TOP/common"`: imports shared test harness helpers/env.
- `check_prereq mkfs.btrfs`: skips/fails early if mkfs tool is unavailable.
- Test command:
  - `-b 512M`: filesystem size
  - `-f`: force
  - `-M`: mixed mode
  - `-s 4096`: sector size
  - `-n 16384`: node size (intentionally wrong vs sector size)
  - `"$TEST_DEV"`: target test device
- `run_mayfail ... && _fail`: expects command to fail; if it succeeds, mark test failure.

**Dependencies**
- Harness variables/functions from `common` (`TEST_TOP`, `TOP`, `TEST_DEV`, `run_mayfail`, `_fail`, `check_prereq`).
- Built/installed `mkfs.btrfs` at `$TOP/mkfs.btrfs`.

**Integration role**
- Part of mkfs validation suite; guards a specific CLI/configuration constraint.
- Helps prevent regressions where invalid mixed-mode geometry is accidentally accepted.

**Risks**
- If mkfs error behavior changes (e.g., permissive parsing), this catches it but gives minimal diagnostics.
- Assumes harness-provided device/env correctness; failures may be environmental, not logic-related.
- No explicit stderr pattern check, so it verifies failure status only, not exact reason.

**Study notes**
- Pattern demonstrates canonical “expected failure” style in this test suite.
- Useful reference for adding stricter negative tests (optionally including error-message matching for stronger assertions).

