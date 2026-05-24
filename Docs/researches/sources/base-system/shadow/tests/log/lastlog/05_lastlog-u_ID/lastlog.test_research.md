# Research: sources/base-system/shadow/tests/log/lastlog/05_lastlog-u_ID/lastlog.test

Source group: `group-006532-89fc9787d37e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/lastlog/05_lastlog-u_ID/config.txt`

- **Purpose**: Declares test precondition data for this case: user `foo` must exist with UID `1000`.
- **Important symbols/configuration**: Single requirement line, effectively fixture metadata for the test environment.
- **Dependencies**: Relies on whatever harness/parser in `shadow` tests consumes `config.txt` and ensures account state.
- **Integration role**: Provides baseline identity context for `lastlog -u <ID>` behavior checks in the sibling test script.
- **Risks**: If fixture application is skipped or user mapping differs on host/container, test expectations can drift.
- **Study notes**: This file does not define expected output directly; it defines identity state the test suite assumes.

### FILE: `sources/base-system/shadow/tests/log/lastlog/05_lastlog-u_ID/lastlog.test`

- **Purpose**: Validates `lastlog -u 1001` behavior when `/var/log/lastlog` is empty, and compares produced username column against expected list.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - Sources `../../../common/config.sh` and `../../../common/log.sh`.
  - `log_start`, `log_status`, `save_config`, `change_config`, `restore_config`: harness lifecycle hooks.
  - `trap '... restore_config' 0`: cleanup/failure reporting on exit until success path disables it.
  - `> /var/log/lastlog`: truncates/creates empty log file.
  - `lastlog -u 1001 > tmp/lastlog.out`: main command under test.
  - `cut -d" " -f1` + `diff -au data/lastlog.list ...`: assertion logic on first whitespace-delimited field.
- **Dependencies**:
  - External binaries: `lastlog`, `cut`, `diff`, shell utilities.
  - Writable `/var/log/lastlog` and `tmp/` directory.
  - Expected fixture file: `data/lastlog.list`.
  - Harness behavior from common scripts (not shown here).
- **Integration role**: One targeted regression/behavior test in shadow’s `lastlog` suite, focused on `-u ID` filtering/output formatting.
- **Risks**:
  - Direct write to real `/var/log/lastlog`; comment notes it “will not be restored,” so host contamination is possible.
  - Parsing with `cut -d" "` is brittle if spacing changes (multiple spaces/tabs in `lastlog` output).
  - Hardcoded UID `1001` may be environment-sensitive if test fixtures are not strictly controlled.
- **Study notes**:
  - The assertion checks only the first column, not full line semantics.
  - Success path explicitly restores config and clears trap, indicating harness expects deterministic cleanup despite destructive log-file step.

