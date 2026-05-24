# Research: sources/base-system/shadow/tests/failures/grpck/06_grpck_sort_gshadow_rename_failure/config.txt

Source group: `group-005343-f6a6dd8f1450`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/grpck/06_grpck_sort_gshadow_rename_failure/config.txt`

- **Purpose:** Minimal account fixture defining one group entry used by this failure test scenario.
- **Important symbols/configuration:** `group foo, GID 1000` indicates the test user/group dataset includes a group named `foo` with numeric ID `1000`.
- **Dependencies:** Consumed indirectly by the test harness (`save_config`/`change_config`) to seed `/etc/*` test files.
- **Integration role:** Provides deterministic input state so the `grpck -s` rename-failure path can be isolated from unrelated data complexity.
- **Risks:** Extremely sparse fixture may miss edge cases (multiple groups, ordering conflicts, special chars), so it validates one narrow failure mode.
- **Study notes:** Treat as baseline fixture data, not behavior logic; behavior assertions are in `grpck.test`.

## FILE: `sources/base-system/shadow/tests/failures/grpck/06_grpck_sort_gshadow_rename_failure/grpck.test`

- **Purpose:** Verifies `grpck -s` correctly reports and handles failure when writing `/etc/gshadow` (simulated rename failure).
- **Important symbols/configuration:**
  - `set -e` enforces immediate exit on unhandled command failures.
  - `trap 'log_status ... "FAILURE"; restore_config' 0` guarantees cleanup and failure logging on exit unless cleared.
  - `LD_PRELOAD=../../../common/rename_failure.so FAILURE_PATH=/etc/gshadow` injects syscall-level rename failure for target path.
  - Expects exit status `5` from `grpck`.
  - Validates stderr via `diff -au data/grpck.err tmp/grpck.err`.
- **Dependencies:**
  - Harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
  - Fault injector shared object: `../../../common/rename_failure.so`.
  - File comparator: `../../../common/compare_file.pl`.
  - Fixture/expected files: `config/etc/{passwd,shadow,gshadow}`, `data/group`, `data/grpck.err`.
  - External binary: `grpck`.
- **Integration role:** Negative-path regression test in Shadow’s `grpck` suite ensuring robust error propagation and no unintended file mutations when gshadow write fails.
- **Risks:**
  - Environment-sensitive: depends on `LD_PRELOAD` behavior and dynamic linking.
  - Hardcoded expected status `5` may break if upstream error code mapping changes.
  - Path-specific failure injection (`/etc/gshadow`) assumes test root remapping done by harness.
- **Study notes:**
  - The test checks both diagnostics and state integrity: `group` output sorted file check plus invariance of `passwd/shadow/gshadow`.
  - Pattern `cmd && exit 1 || { status=$?; }` intentionally captures expected failure while still running under `set -e`.


