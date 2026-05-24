# Research: sources/base-system/shadow/tests/login/03_login_check_tty/config.txt

Source group: `group-006584-c288726ded37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/login/03_login_check_tty/config.txt`
- **Purpose**: Documents credential assumptions for this test scenario.
- **Important symbols/config**:
  - Comments state there is **no testsuite password**.
  - Explicit test credentials:
    - `root` password: `rootF00barbaz`
    - `myuser` password: `myuserF00barbaz`
- **Dependencies**: Consumed indirectly by surrounding test framework/config helpers (`change_config` flow in `login.test`), not parsed directly in this file.
- **Integration role**: Serves as human-readable test fixture metadata for login-related tests; likely aligned with temporary passwd/shadow setup done by shared scripts.
- **Risks**:
  - Plaintext passwords in repo test assets (acceptable for fixtures, but sensitive-pattern scanners may flag).
  - Drift risk if helper scripts change actual fixture credentials without updating comments.
- **Study notes**:
  - Verify where `change_config` reads/applies these credentials.
  - Confirm whether “no testsuite password” affects PAM/auth path selection.

### `sources/base-system/shadow/tests/login/03_login_check_tty/login.exp`
- **Purpose**: Expect script validating that a normal `login` for `myuser` yields correct TTY ownership/mode.
- **Important symbols/config**:
  - `set timeout 2`: short interaction timeout.
  - `expect_after default {puts stderr "\nFAIL"; exit 1}`: global fail-fast on unmatched expectations.
  - Spawns `/bin/bash`, runs `login myuser`, submits password `myuserF00barbaz`.
  - Executes `stat -c '%A %t %u/%U %g/%G' \`tty\`` and expects:
    - `crw------- 88 424242/myuser 5/tty`
  - Inline comment says `c--x-wx--T ...`, but assertion expects `crw------- ...` (comment is stale/mismatched).
- **Dependencies**:
  - `/usr/bin/expect`
  - `/bin/bash`, `login`, `stat`, `tty`
  - Test user `myuser` with UID `424242`, group tty GID `5` expected by environment.
- **Integration role**: Core behavioral assertion for test case `03_login_check_tty`; ensures login sets secure TTY permissions and ownership.
- **Risks**:
  - Hard-coded UID/GID and mode make test environment-sensitive (fails on distros with different IDs/group naming).
  - Very short timeout (`2s`) can cause flaky failures on slow CI.
  - Stale comment may mislead maintainers during debugging.
- **Study notes**:
  - Confirm why major hex `%t` is expected as `88` here.
  - Check if testsuite normalizes UID/GID before run.
  - Consider whether mode expectation should be parametrized by platform policy.

### `sources/base-system/shadow/tests/login/03_login_check_tty/login.test`
- **Purpose**: Shell wrapper orchestrating setup/teardown and execution of `login.exp`.
- **Important symbols/config**:
  - `set -e`: stop on command errors.
  - Sources shared helpers:
    - `../../common/config.sh`
    - `../../common/log.sh`
  - Lifecycle:
    1. `log_start`
    2. `save_config`
    3. `trap ... restore_config` on exit/failure
    4. `change_config`
    5. run `./login.exp`
    6. log success, restore config, clear trap
- **Dependencies**:
  - POSIX shell environment
  - Shared common scripts (`config.sh`, `log.sh`) providing config mutation and logging APIs.
  - Executable `login.exp`.
- **Integration role**: Harness entrypoint for the testsuite; guarantees config rollback and status logging around interactive expect test.
- **Risks**:
  - Behavior depends heavily on shared helper semantics (not visible here).
  - If `restore_config` fails, environment contamination may affect subsequent tests.
  - Uses unquoted command substitutions (`cd $(dirname $0)`), typically safe here but less robust for unusual paths.
- **Study notes**:
  - Review `common/config.sh` to understand what `change_config` mutates (PAM/login defs? passwd/shadow fixtures?).
  - Check how `log_status` and trap semantics interact on `set -e` edge cases.

