# Research: sources/base-system/shadow/tests/log/lastlog/14_lastlog-u_range_invalid3/lastlog.test

Source group: `group-006559-74c3b88ab21a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/lastlog/14_lastlog-u_range_invalid3/config.txt`

- **Purpose**: Declares a test precondition/fixture: user `foo` must exist with UID `1000`.
- **Important symbols/configuration**: Plain-text fixture line (`user foo exists, UID 1000`), likely consumed by shared test harness setup logic.
- **Dependencies**: Depends on harness support that can parse/apply this config and on system user management state.
- **Integration role**: Ensures deterministic identity context for the `lastlog` invalid `-u` range test case.
- **Risks**: Environment drift (missing user, wrong UID, pre-existing conflicting account) can cause false failures before command behavior is tested.
- **Study notes**: Verify where fixture parsing is implemented in `common/config.sh` or related harness scripts to confirm exact semantics and failure mode.

---

### FILE: `sources/base-system/shadow/tests/log/lastlog/14_lastlog-u_range_invalid3/lastlog.test`

- **Purpose**: Negative test validating `lastlog -u -foo` reports an invalid range correctly (exit status and stderr usage text).
- **Important symbols/configuration**:
  - `set -e`: fail-fast behavior.
  - Sources shared helpers: `../../../common/config.sh`, `../../../common/log.sh`.
  - Harness calls: `log_start`, `save_config`, `change_config`, `restore_config`, `log_status`.
  - Trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0` for cleanup/failure reporting.
  - Golden output check: `diff -au data/lastlog.err tmp/lastlog.err`.
- **Dependencies**:
  - `lastlog` binary available in PATH.
  - Writable `/var/log/lastlog` (likely root-required test environment).
  - Existing `tmp/` and `data/` test directories/files.
  - Shared harness behavior from common scripts.
- **Integration role**: Part of shadow’s `lastlog` CLI argument validation coverage, specifically malformed `-u` range syntax beginning with `-`.
- **Risks**:
  - Test mutates `/var/log/lastlog` and explicitly notes it is not restored; can leak side effects across tests.
  - Strict stderr diff is locale/version sensitive (small wording/format changes can fail test despite correct semantics).
  - Requires privileged filesystem access; may fail in sandboxed/non-root CI.
- **Study notes**:
  - This case expects exit code `1` and exact usage message; compare with sibling `14_lastlog-u_range_invalid*` tests to map full invalid-range matrix.
  - Cleanup is robust for config state, but not for log file content; check suite ordering/isolation assumptions.

