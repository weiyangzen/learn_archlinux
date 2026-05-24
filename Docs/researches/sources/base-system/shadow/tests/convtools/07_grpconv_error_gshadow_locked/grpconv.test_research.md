# Research: sources/base-system/shadow/tests/convtools/07_grpconv_error_gshadow_locked/grpconv.test

Source group: `group-005047-81359db478ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/convtools/07_grpconv_error_gshadow_locked/config.txt`

### Purpose
Defines the fixture scenario for this test case: a `group` entry (`foo`) has a password and is **not** represented in `gshadow`.

### Important symbols / configuration
- Plain-text scenario description: `group foo with a password, not in gshadow`.
- Acts as human-readable metadata for the test directory’s expected precondition.

### Dependencies
- Indirectly depends on the test harness that reads/applies `config.txt` context (not shown in provided files).

### Integration role
- Documents why `grpconv` is being exercised here and what account/group state should exist before execution.

### Risks
- If this description drifts from actual fixture files under `config/etc/*`, test intent becomes ambiguous.
- No machine enforcement in this file itself; correctness relies on surrounding harness/scripts.

### Study notes
- Treat this as intent, not executable logic.
- Cross-check with `config/etc/group` and `config/etc/gshadow` in this test folder when validating failures.

---

## FILE: `sources/base-system/shadow/tests/convtools/07_grpconv_error_gshadow_locked/grpconv.test`

### Purpose
Validates that `grpconv` fails correctly when `/etc/gshadow` is lock-blocked (`/etc/gshadow.lock` exists), and that system account files remain unchanged.

### Important symbols / configuration
- `set -e`: abort on unhandled command failure.
- `trap '...; restore_config; rm -f /etc/gshadow.lock' 0`: ensures cleanup and marks failure unless success path resets trap.
- Harness calls:
  - `. ../../common/config.sh`
  - `. ../../common/log.sh`
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Lock simulation:
  - `touch /etc/gshadow.lock`
- Failure capture pattern:
  - `grpconv 2>tmp/grpconv.err && exit 1 || { status=$?; }`
  - Expects non-zero status and saves it.
- Assertions:
  - `test "$status" = "5"` (expected error code).
  - `diff -au data/grpconv.err tmp/grpconv.err` (expected stderr text).
  - `compare_file.pl` checks `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged versus `config/etc/*`.

### Dependencies
- Runtime tools: `grpconv`, `diff`, `cat`, shell utilities.
- Project helpers: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
- Test data: `data/grpconv.err`, `config/etc/*`.
- Requires permission to create/remove `/etc/gshadow.lock` and read `/etc/*`.

### Integration role
- Negative-path regression test in `shadow` conversion tools suite.
- Confirms lock-handling contract: specific failure code/message and no partial mutation of account databases.

### Risks
- High environment sensitivity: writes under `/etc`, so unsafe outside isolated test environment/container.
- Exit code `5` and exact stderr diff are brittle across implementation/message wording changes.
- Trap initially logs failure by default; success depends on final `log_status ... "SUCCESS"` and `trap '' 0` executing.

### Study notes
- The `&& exit 1 || { status=$?; }` idiom intentionally inverts success: if `grpconv` unexpectedly succeeds, the test hard-fails.
- Strong invariant focus: both behavioral output and file immutability are asserted.
- Useful reference pattern for lockfile-related failure-path tests in other account-conversion tools.

