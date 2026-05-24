# Research: sources/base-system/shadow/tests/login/01_login_prompt/login.test

Source group: `group-006580-f698e3bef91d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/login/01_login_prompt/config.txt`
- **Purpose**: Declares test fixture credentials for the `01_login_prompt` login test scenario.
- **Important symbols/config**:
  - Comment notes: no testsuite password.
  - Root password fixture: `rootF00barbaz`.
  - Test user fixture: `myuser` / `myuserF00barbaz`.
- **Dependencies**: Consumed indirectly by shared test setup helpers (`change_config`/`save_config`/`restore_config`) rather than by this file itself.
- **Integration role**: Acts as scenario-specific input data for the login test harness in this directory.
- **Risks**:
  - Plaintext credentials in repo (acceptable for isolated test fixtures, but risky if reused elsewhere).
  - Drift risk if account/password assumptions change in setup scripts.
- **Study notes**:
  - Verify where `config.txt` is parsed (likely in `../../common/config.sh`) to confirm exact mapping into passwd/shadow fixtures.

### `sources/base-system/shadow/tests/login/01_login_prompt/login.exp`
- **Purpose**: Expect script that automates an interactive `login` flow and verifies resulting identity.
- **Important symbols/config**:
  - `set timeout 2`: strict timing; fails quickly on slow environments.
  - `expect_after default { ... FAIL ... }`: global failure handler for unexpected output/timeouts.
  - Sequence:
    - Spawn `/bin/bash`.
    - Run `login`, expect `login:` prompt, send `myuser`.
    - Expect `Password:`, send `myuserF00barbaz`.
    - Verify shell prompt `$ `.
    - Run `id` and assert exact string: `uid=424242(myuser) gid=424242(myuser) groups=424242(myuser)`.
- **Dependencies**:
  - `expect` runtime.
  - System `login` binary behavior/prompt text.
  - Preconfigured user `myuser` with UID/GID `424242`.
- **Integration role**: Core behavioral check for prompt-driven login in this test case; invoked by `login.test`.
- **Risks**:
  - Fragile prompt matching (`" login: "`, `"Password: "`, `"$ "`) can break across locales/PAM/login implementations.
  - Hardcoded UID/GID exact string may fail if fixture IDs differ.
  - Short timeout may cause flaky CI failures under load.
- **Study notes**:
  - Good to compare with sibling login tests for prompt/locale normalization strategy.
  - Check whether test harness forces `LANG=C` to stabilize prompt text.

### `sources/base-system/shadow/tests/login/01_login_prompt/login.test`
- **Purpose**: Shell-level test wrapper orchestrating setup, execution, logging, and cleanup for `login.exp`.
- **Important symbols/config**:
  - `set -e`: immediate exit on command failure.
  - Sources shared helpers:
    - `../../common/config.sh`
    - `../../common/log.sh`
  - Lifecycle:
    - `save_config`
    - `trap '... restore_config' 0` for failure-safe cleanup.
    - `change_config`
    - run `./login.exp`
    - on success: log success, restore config, clear trap.
- **Dependencies**:
  - Shared test harness functions (`save_config`, `change_config`, `restore_config`, `log_start`, `log_status`).
  - Executable `login.exp` and working `expect`.
- **Integration role**: Entry point likely discovered by testsuite runner; ensures environmental mutation is reversible.
- **Risks**:
  - Relies on `trap ... 0` pattern; if helper functions fail unexpectedly, cleanup behavior depends on their robustness.
  - No explicit diagnostics from `login.exp` beyond FAIL marker.
- **Study notes**:
  - Inspect `common/config.sh` to understand exactly what state is patched/restored and whether parallel test runs are isolated.

