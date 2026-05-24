# Research: sources/base-system/shadow/tests/log/lastlog/07_lastlog-u_ID_invalid/lastlog.test

Source group: `group-006538-0f59362b5954`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/log/lastlog/07_lastlog-u_ID_invalid/config.txt`

- **Purpose**: Declares test precondition data: user `foo` must exist with UID `1000`.
- **Important symbols/config**: Single fixture line, likely parsed by the test harness to provision/validate account state before running `lastlog.test`.
- **Dependencies**: Depends on the surrounding shadow test framework that understands this config format.
- **Integration role**: Acts as environment contract for this test case; keeps account assumptions explicit and reproducible.
- **Risks**: Minimal file-level risk, but if harness parsing rules change or fixture application fails, the test may run with unintended user database state.
- **Study notes**: The configured UID (`1000`) does not match the queried UID (`1003`) in the test script, which is central to the “invalid ID” scenario.

## `sources/base-system/shadow/tests/log/lastlog/07_lastlog-u_ID_invalid/lastlog.test`

- **Purpose**: Validates `lastlog -u 1003` behavior when `/var/log/lastlog` is empty, comparing output against a golden file (`data/lastlog.list`).
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - Sources `../../../common/config.sh` and `../../../common/log.sh` for harness utilities.
  - `save_config` / `restore_config` / `change_config`: test environment lifecycle hooks.
  - `trap 'log_status ... "FAILURE"; restore_config' 0`: failure-safe cleanup/logging on exit.
  - `> /var/log/lastlog`: truncates/creates log file.
  - `lastlog -u 1003 > tmp/lastlog.out` and `diff -au data/lastlog.list tmp/lastlog.out`: assertion mechanism.
- **Dependencies**:
  - External binary: `lastlog`.
  - Writable `/var/log/lastlog` (usually requires elevated privileges).
  - Harness functions from common scripts and expected output file under `data/`.
- **Integration role**: One case in the shadow logging test suite focused on UID filtering/error handling (`-u` with non-matching/invalid target context).
- **Risks**:
  - Explicitly mutates `/var/log/lastlog`; comment says it “will not be restored,” so host contamination is possible outside isolated test environments.
  - Tight coupling to exact output formatting via `diff`; small upstream formatting changes can break test without semantic regression.
  - Assumes deterministic locale/output and stable `lastlog` behavior.
- **Study notes**:
  - The filename suggests “ID invalid,” but script behavior should be interpreted from expected output file, not filename alone.
  - Useful follow-up is inspecting `data/lastlog.list` and common harness scripts to confirm whether expected result is empty output, header-only output, or specific error text.

