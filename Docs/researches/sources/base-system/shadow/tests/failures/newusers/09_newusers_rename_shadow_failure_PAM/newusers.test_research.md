# Research: sources/base-system/shadow/tests/failures/newusers/09_newusers_rename_shadow_failure_PAM/newusers.test

Source group: `group-005400-8518ab819ad4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/newusers/09_newusers_rename_shadow_failure_PAM/config.txt`

### Purpose
Defines baseline test fixture data for the failure scenario by precreating a group entry:
- `group foo, GID 1000`

This likely ensures the environment has deterministic group state before `newusers` runs.

### Important Symbols / Configuration
- Group name: `foo`
- Fixed numeric GID: `1000`

### Dependencies
- Consumed indirectly by shared test harness helpers (`save_config` / `change_config`) sourced in `newusers.test`.
- Depends on the surrounding test framework’s expected config file format.

### Integration Role
Acts as static setup input for this single failure test case, aligning system files to known initial conditions so post-failure comparisons are meaningful.

### Risks
- Hardcoded GID (`1000`) can collide in non-isolated test environments.
- Format assumptions are implicit; if parser expectations change, setup may silently fail.

### Study Notes
- Verify how `change_config` parses `config.txt` in `tests/common/config.sh`.
- Confirm whether `foo` must exist before `newusers` input is applied, or is only for fixture consistency.

---

## FILE: `sources/base-system/shadow/tests/failures/newusers/09_newusers_rename_shadow_failure_PAM/newusers.test`

### Purpose
End-to-end negative test ensuring `newusers`:
1. Fails when writing `/etc/shadow` fails (simulated rename failure),
2. Returns exit code `1`,
3. Emits expected error output,
4. Leaves system account files in expected state.

### Important Symbols / Configuration
- `set -e`: fail fast on unexpected command errors.
- `LD_PRELOAD=../../../common/rename_failure.so`
- `FAILURE_PATH=/etc/shadow`
  - Injects a controlled failure when rename/write path touches `/etc/shadow`.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`
  - Ensures cleanup and failure logging on premature exit.
- Expected status check: `test "$status" = "1"`.
- Golden output diff: `diff -au data/newusers.err tmp/newusers.err`.
- File integrity checks via `compare_file.pl` against:
  - `/etc/passwd`
  - `/etc/group`
  - `/etc/shadow`
  - `/etc/gshadow`

### Dependencies
- Shared test libs:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Failure injection shim:
  - `../../../common/rename_failure.so`
- Comparator utility:
  - `../../../common/compare_file.pl`
- Test fixtures:
  - `data/newusers.list`, `data/newusers.err`, `data/passwd`, `data/group`, `data/gshadow`
  - `config/etc/shadow`
- System command under test: `newusers` (PAM-enabled scenario per test name).

### Integration Role
Part of Shadow’s failure-test suite for `newusers`, validating transactional/error behavior when shadow-file persistence fails. It protects against regressions where account database files become partially updated or error handling changes.

### Risks
- Requires privilege/system-file manipulation (`/etc/*`): sensitive to environment isolation.
- Reliant on `LD_PRELOAD`; may break under restricted loaders, static binaries, or hardened environments.
- Exact stderr diff is brittle across message wording/localization changes.
- Implicit assumption that exit code is exactly `1`; upstream behavior changes could require test updates.

### Study Notes
- Confirm whether test runner enforces `LC_ALL=C` to stabilize stderr text.
- Review `rename_failure.so` trigger semantics to ensure failure occurs at intended operation (rename vs open/write).
- Check if post-failure `shadow` expectation (`config/etc/shadow`) implies full rollback semantics or “no write attempted” behavior.

