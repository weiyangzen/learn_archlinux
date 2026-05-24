# Research: sources/base-system/shadow/tests/cktools/pwck/23_pwck_locked_passwd/config.txt

Source group: `group-004998-94b226b186a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/23_pwck_locked_passwd/config.txt`

- **Purpose**
  - Per-test configuration placeholder for this `pwck` scenario.
  - In this work item it is empty, so the test appears to rely on default harness behavior and files prepared by `save_config` / `change_config`.

- **Important symbols/configuration**
  - No key/value settings or directives are present.
  - Practical meaning: no test-specific config overrides are declared here.

- **Dependencies**
  - Implicitly depends on the surrounding test framework that reads this file (if at all) and falls back to defaults.

- **Integration role**
  - Acts as a manifest-level companion file for the case directory; keeps structure consistent with other test cases even when no extra config is required.

- **Risks**
  - Empty config can hide assumptions: future maintainers may not know whether emptiness is intentional or missing setup.

- **Study notes**
  - Verify in harness docs/scripts whether empty `config.txt` is semantically meaningful or simply optional boilerplate.


### FILE: `sources/base-system/shadow/tests/cktools/pwck/23_pwck_locked_passwd/pwck.test`

- **Purpose**
  - Validates that `pwck` detects `/etc/passwd` lock state (`/etc/passwd.lock`) and fails safely with expected error output and exit code.

- **Important symbols/configuration**
  - `set -e`: abort on unexpected command failure.
  - `trap ... 0`: always restore config, mark failure by default, and remove `/etc/passwd.lock`.
  - `save_config` / `change_config` / `restore_config`: test harness lifecycle for system account files.
  - `pwck 2>tmp/pwck.err && exit 1 || { status=$?; }`: enforces that `pwck` must fail; captures nonzero exit status.
  - `test "$status" = "4"`: asserts specific failure code (`4`) for lock condition.
  - `diff -au data/pwck.err tmp/pwck.err`: output golden-file check.
  - `compare_file.pl` checks `/etc/{passwd,group,shadow,gshadow}` unchanged.

- **Dependencies**
  - Shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
  - External tools: `pwck`, `diff`, `touch`, `cat`, Perl script `compare_file.pl`.
  - Expected artifact: `data/pwck.err` (golden stderr).

- **Integration role**
  - Negative-path regression test in Shadow’s `cktools/pwck` suite.
  - Confirms both behavior contract (exit code + message) and non-mutation safety of account databases under lock contention.

- **Risks**
  - Writes to real `/etc/passwd.lock`; requires controlled test environment/root privileges.
  - Exact stderr diff may be brittle across localization/message wording changes.
  - Hardcoded exit code `4` ties test to current `pwck` contract; upstream changes could cause false failures.

- **Study notes**
  - This test encodes an invariant: lock detection should fail fast and not alter identity files.
  - Useful to compare with neighboring `pwck` tests for full exit-code taxonomy and error-message stability policy.

