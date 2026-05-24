# Research: sources/base-system/shadow/tests/cktools/grpck/07_grpck_missing_field_gshadow_add/grpck.test

Source group: `group-004856-bc2db97ff7c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/grpck/07_grpck_missing_field_gshadow_add/config.txt`
- **Purpose**: Declares the test scenario setup at a human-readable level.
- **Key content**:
  - `user foo`
  - `group foo with typo in gshadow`
- **Configuration role**: Signals this case is about a `group`/`gshadow` mismatch and malformed `gshadow` entry handling.
- **Dependencies**: Consumed indirectly by the test harness/process that prepares fixture files (not shown in this item).
- **Integration role**: Serves as scenario metadata for the `grpck` test case directory (`07_*`).
- **Risks**:
  - Ambiguous wording (“with typo”) may drift from actual fixture state if data files change.
- **Study notes**:
  - Treat as descriptive metadata, not executable logic.
  - Cross-check with `data/gshadow` and expect script prompts for actual behavior validation.

### `sources/base-system/shadow/tests/cktools/grpck/07_grpck_missing_field_gshadow_add/grpck.exp`
- **Purpose**: Drives interactive `grpck` execution via Expect, validates prompts, applies corrective answers, and checks exit status.
- **Important symbols/configuration**:
  - `set timeout 2`: short interaction timeout.
  - `expect_after default { ... FAIL ... }`: global fail-fast handler.
  - Spawns `/bin/sh`, sets root-like prompt logic, expects `# `.
  - Runs `grpck`, expects:
    1. missing `/etc/gshadow` match message,
    2. add-group prompt for `foo`,
    3. invalid shadow group entry message,
    4. delete malformed line prompt (`foo:*:`),
    5. final “files have been updated”.
  - Verifies shell `$?` is `2`.
- **Dependencies**:
  - `expect` runtime.
  - `grpck` binary and its prompt text stability.
  - Test fixture state in `/etc/{group,gshadow,...}` prepared by wrapper script.
- **Integration role**:
  - Core behavioral oracle for this case: confirms both detection and interactive remediation path.
- **Risks**:
  - Brittle to localization or wording changes in `grpck` output.
  - Tight timeout can cause flakes on slow environments.
  - Prompt assumption `# ` implies root-shell formatting expectations.
- **Study notes**:
  - Exit code `2` is meaningful here: updated files after detected issues.
  - This case specifically tests sequential fixes (add missing entry, then remove malformed entry).

### `sources/base-system/shadow/tests/cktools/grpck/07_grpck_missing_field_gshadow_add/grpck.test`
- **Purpose**: Shell test harness that sets environment, runs the Expect scenario, and validates resulting system database files.
- **Important symbols/configuration**:
  - `set -e`: stop on command failure.
  - Sources:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - `save_config` / `change_config` / `restore_config`: fixture lifecycle.
  - `trap '... restore_config' 0`: ensures restoration on exit/failure.
  - Runs `./grpck.exp`.
  - Post-checks with `../../../common/compare_file.pl`:
    - `config/etc/passwd` vs `/etc/passwd`
    - `config/etc/group` vs `/etc/group`
    - `config/etc/shadow` vs `/etc/shadow`
    - `data/gshadow` vs `/etc/gshadow`
- **Dependencies**:
  - Common test framework scripts and Perl comparator.
  - Writable test environment for `/etc/*` replacements (likely sandbox/chroot managed by framework).
  - `expect` script success.
- **Integration role**:
  - Wraps interactive tool test into repo-wide automated suite conventions (logging, cleanup, deterministic file assertions).
- **Risks**:
  - Operates on critical account files; safety depends entirely on `change_config` isolation.
  - Trap usage on EXIT (`0`) is robust but can mask partial-state debugging unless logs are detailed.
- **Study notes**:
  - The test validates no unintended changes to `passwd/group/shadow`, while asserting intended correction in `gshadow`.
  - This is a good pattern for cktools tests: interactive fix + full-file regression checks.

