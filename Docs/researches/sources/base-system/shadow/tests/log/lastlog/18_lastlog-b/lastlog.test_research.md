# Research: sources/base-system/shadow/tests/log/lastlog/18_lastlog-b/lastlog.test

Source group: `group-006571-3758573f460d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/lastlog/18_lastlog-b/config.txt`
- **Purpose**: Declares a test precondition: user `foo` must exist with UID `1000`.
- **Important symbols/config**: Plain-text fixture line `user foo exists, UID 1000`.
- **Dependencies**: Consumed by the surrounding shadow test harness (not shown here), likely during setup/validation.
- **Integration role**: Anchors deterministic expectations for `/var/log/lastlog` indexing/output by ensuring at least one known account.
- **Risks**: Only `foo` is declared here, while the test script also logs in `bar` and `baz`; their existence must come from broader fixtures.
- **Study notes**: Verify where this config is parsed and where `bar`/`baz` are provisioned to avoid hidden coupling.

### `sources/base-system/shadow/tests/log/lastlog/18_lastlog-b/lastlog.test`
- **Purpose**: End-to-end test for `lastlog -b 3`, validating filtered last-login reporting against expected usernames.
- **Important symbols/configuration**:
  - `set -e` for fail-fast behavior.
  - Sources `../../../common/config.sh` and `../../../common/log.sh`.
  - Uses `save_config`/`restore_config` and `change_config`.
  - `trap ... 0` ensures cleanup/logging on exit.
  - Recreates `/var/log/lastlog` empty, then performs synthetic logins.
  - Uses `LD_PRELOAD=.../time_past.so` with `PAST_DAYS=2` and `PAST_DAYS=4` to backdate selected logins.
  - Runs `lastlog -b 3 > tmp/lastlog.out`, extracts first field, compares to `data/lastlog.list`.
- **Dependencies**:
  - Local helper script: `login.exp`.
  - Test harness helpers in `tests/common`.
  - `expect`, `login`, `lastlog`, `cut`, `diff`.
  - Preload library `time_past.so`.
- **Integration role**: Regression test for shadow’s `lastlog` behavior with date cutoff (`-b`) and output ordering/content.
- **Risks**:
  - Requires privilege/environment where `/var/log/lastlog` can be overwritten.
  - Prompt/login behavior can vary by distro/PAM config.
  - `cut -d" " -f1` is whitespace-fragile if formatting changes.
  - Depends on undeclared users (`bar`, `baz`) and stable `lastlog` output format.
- **Study notes**: Confirm exact `-b` semantics (older-than cutoff) and inspect `data/lastlog.list` to see whether “Never logged in” or sparse UID entries are expected.

### `sources/base-system/shadow/tests/log/lastlog/18_lastlog-b/login.exp`
- **Purpose**: Minimal `expect` driver to force a login event for a specified user.
- **Important symbols/configuration**:
  - Accepts optional username arg, defaults to `foo`.
  - `set timeout 2`.
  - `expect_after default { ... FAIL ... }` turns unexpected interaction into hard failure.
  - `spawn /bin/bash`, expects root-like prompt `# `.
  - Executes `login -p -f $user`, expects user prompt `$ `, then exits.
- **Dependencies**: `/usr/bin/expect`, shell prompt conventions, `login` command supporting `-p -f`.
- **Integration role**: Reusable login-trigger primitive for `lastlog.test` timestamp population.
- **Risks**:
  - Prompt matching (`# ` then `$ `) is brittle with custom PS1/localization/non-root execution.
  - Very short timeout can cause flaky failures on slow systems/CI load.
  - Assumes forced login path behaves consistently across PAM/login implementations.
- **Study notes**: If flakes appear, investigate prompt-agnostic matching and longer timeout; verify whether `login -f` behavior is restricted by platform policy.

