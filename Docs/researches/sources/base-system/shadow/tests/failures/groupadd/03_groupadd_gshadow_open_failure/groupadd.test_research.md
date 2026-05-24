# Research: sources/base-system/shadow/tests/failures/groupadd/03_groupadd_gshadow_open_failure/groupadd.test

Source group: `group-005264-ef1ccc2942ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/groupadd/03_groupadd_gshadow_open_failure/config.txt`

- **Purpose**: Defines the baseline fixture input for this failure test case.
- **Important symbols/configuration**:
  - `group foo, GID 1000`: declares a target group entry expected in test setup context.
- **Dependencies**: Consumed by the surrounding test harness/scripts (not directly executable itself).
- **Integration role**: Acts as static test data to align expected account/group state before/after `groupadd` failure-path execution.
- **Risks**:
  - If fixture parsing rules change upstream, this minimal line may no longer initialize state as intended.
  - Hardcoded `GID 1000` may conflict in less-isolated environments.
- **Study notes**:
  - Treat this as declarative fixture data, not assertion output.
  - Cross-check with `config/etc/group` snapshots used later in `groupadd.test`.

---

### `sources/base-system/shadow/tests/failures/groupadd/03_groupadd_gshadow_open_failure/groupadd.test`

- **Purpose**: Verifies `groupadd` fails correctly when `/etc/gshadow` cannot be opened for read/write, and that no account database files are modified.
- **Important symbols/configuration**:
  - `set -e`: fail-fast for unexpected command failures.
  - `trap 'log_status ...; restore_config' 0`: always restore test-modified system files, report failure by default.
  - `LD_PRELOAD=../../../common/open_RDWR_failure.so FAILURE_PATH=/etc/gshadow`: fault injection mechanism forcing open failure on target path.
  - Expected exit code: `test "$status" = "10"`.
  - Error message assertion: `diff -au data/groupadd.err tmp/groupadd.err`.
  - File integrity assertions via `compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies**:
  - Shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
  - Fault injector shared object: `open_RDWR_failure.so`.
  - Golden error output: `data/groupadd.err`.
  - File comparison utility: `../../../common/compare_file.pl`.
  - Requires writable test temp dir `tmp/` and access to `/etc/*` test-managed copies.
- **Integration role**:
  - One targeted negative-path regression test in `shadow`’s `groupadd` failure suite.
  - Confirms both user-visible behavior (exit code + stderr) and transactional safety (no partial writes).
- **Risks**:
  - Exit-code coupling (`10`) can break if upstream error-code mapping changes.
  - Exact stderr diff is brittle to wording/localization/format changes.
  - `LD_PRELOAD`-based injection may behave differently across libc/linker environments.
  - Relies on harness-controlled `/etc` state; weak isolation can cause flaky results.
- **Study notes**:
  - The `&& exit 1 || { status=$?; }` pattern ensures success is treated as failure, while capturing expected nonzero status.
  - Final `trap '' 0` disables cleanup trap only after explicit success path (`log_status ... SUCCESS; restore_config`).
  - Good reference for validating “fail without side effects” semantics in account-management tooling.

