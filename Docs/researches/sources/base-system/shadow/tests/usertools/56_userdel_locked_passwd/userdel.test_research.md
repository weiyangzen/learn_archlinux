# Research: sources/base-system/shadow/tests/usertools/56_userdel_locked_passwd/userdel.test

Source group: `group-007530-85394ab739d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/56_userdel_locked_passwd/config.txt`

- **Purpose**: No local config payload is provided for this test case.
- **Important symbols/configuration**: Empty file; test behavior is driven entirely by `userdel.test` and shared harness scripts.
- **Dependencies**: Indirect only (shared `../../common/config.sh` flow used by the test script).
- **Integration role**: Acts as a placeholder in the test directory layout; keeps per-test config convention consistent even when no overrides are needed.
- **Risks**: Easy to misread as missing content rather than intentional “no extra config.”
- **Study notes**: Treat this as a structural artifact, not functional test logic.

### FILE: `sources/base-system/shadow/tests/usertools/56_userdel_locked_passwd/userdel.test`

- **Purpose**: Verifies `userdel` fails when `/etc/passwd` is lock-held (`/etc/passwd.lock` exists), and confirms account DB files remain unchanged.
- **Important symbols/configuration**:
  - `set -e`: aborts on unexpected command failures.
  - `log_start`, `log_status`: test lifecycle logging.
  - `save_config` / `change_config` / `restore_config`: harness-managed test fixture setup/teardown.
  - `trap '... restore_config; rm -f /etc/passwd.lock' 0`: cleanup + failure logging on exit.
  - `touch /etc/passwd.lock`: injects lock condition.
  - `userdel foo 2>tmp/userdel.err && exit 1 || { status=$?; }`: expects failure path and captures nonzero status.
  - `test "$status" = "1"`: asserts exact exit code.
  - `diff -au data/userdel.err tmp/userdel.err`: validates expected stderr text.
  - `compare_file.pl ...`: verifies `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged.
- **Dependencies**:
  - Runtime tools: `sh`, `userdel`, `touch`, `diff`, `cat`, `rm`, `test`.
  - Harness files: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
  - Baseline artifact: `data/userdel.err`.
- **Integration role**: Negative-path regression in Shadow’s `usertools` suite to enforce lock-handling correctness and non-destructive failure semantics.
- **Risks**:
  - Requires privileged/system-level context; unsafe outside isolated test env.
  - Assumes exit code `1` and exact stderr text; brittle if implementation/messages change.
  - Manipulates `/etc/passwd.lock`; partial harness failure could interfere with host state if not sandboxed.
- **Study notes**:
  - Key invariant is **fail-fast + no mutation** under lock contention.
  - This test checks both UX contract (error message) and data integrity contract (all account DB files unchanged).

