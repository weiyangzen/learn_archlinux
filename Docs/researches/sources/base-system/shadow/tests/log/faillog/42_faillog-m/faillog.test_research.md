# Research: sources/base-system/shadow/tests/log/faillog/42_faillog-m/faillog.test

Source group: `group-006456-750b1995dc6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/faillog/42_faillog-m/config.txt`
- **Purpose**: Declares a test precondition: user `foo` must exist with UID `1000`.
- **Important config/symbols**: Single fixture line, consumed by the test harness (not by shell code directly here).
- **Dependencies**: Relies on the surrounding test framework to enforce/provision this state.
- **Integration role**: Ensures deterministic identity mapping for `foo` before running `faillog` behavior checks.
- **Risks**: If UID/user state differs on the runner, downstream assertions can fail for reasons unrelated to `faillog -m`.
- **Study notes**: Treat this as environment contract, not executable logic.

### `sources/base-system/shadow/tests/log/faillog/42_faillog-m/faillog.test`
- **Purpose**: End-to-end regression test for `faillog -m`, validating reported failure entries from `/var/log/faillog`.
- **Important symbols/configuration**:
  - `set -e`: abort on command failure.
  - `. ../../../common/config.sh`, `. ../../../common/log.sh`: shared harness functions (`save_config`, `restore_config`, `change_config`, `log_start`, `log_status`).
  - `trap ... 0`: marks failure + restores config unless explicitly cleared.
  - Recreates `/var/log/faillog` as empty (`> /var/log/faillog`).
  - Runs failed login attempts via `./login.exp foo|bar|baz`.
  - Executes `faillog -m 10`, then captures `faillog` output to `tmp/faillog.out`.
  - Compares `cut -c-28` output to golden file `data/faillog.list`.
- **Dependencies**: `faillog`, `diff`, `cut`, shell utilities, writable `/var/log/faillog`, Expect helper script, and harness-provided temp/data layout.
- **Integration role**: Verifies CLI-visible behavior against a fixed expected user list after synthetic failures and `-m` operation.
- **Risks**:
  - Mutates real `/var/log/faillog`; script notes this file “will not be restored.”
  - Timing sensitivity (`sleep 2`) may hide race/flakiness issues.
  - Assertion truncates lines to 28 chars, so format changes beyond that width are ignored.
  - Requires privileged/root-like environment.
- **Study notes**: The oracle is `data/faillog.list`; this test is primarily about which accounts appear, not full-field formatting.

### `sources/base-system/shadow/tests/log/faillog/42_faillog-m/login.exp`
- **Purpose**: Generates one failed `login` attempt for a specified user (default `foo`).
- **Important symbols/configuration**:
  - Argument parsing: first argv element is username.
  - `timeout` and `expect_after default` enforce fail-fast behavior.
  - `spawn /bin/bash`, expects `# ` prompt, then sends `login $user`.
  - Sends bad password `badpass`, expects return to `login:` prompt, then exits.
- **Dependencies**: `/usr/bin/expect`, `/bin/bash`, `login` command behavior/prompts, root-shell prompt convention.
- **Integration role**: Test fixture driver used by `faillog.test` to create faillog entries for multiple users.
- **Risks**:
  - Prompt matching is brittle (`# ` and exact `Password:`/`login:` strings).
  - Locale/PAM/login prompt differences can break expectations.
  - Duplicate timeout setup appears redundant; final values override earlier ones.
- **Study notes**: This is interaction-level automation; failures here can indicate environment/prompt mismatch rather than `faillog` logic regressions.

