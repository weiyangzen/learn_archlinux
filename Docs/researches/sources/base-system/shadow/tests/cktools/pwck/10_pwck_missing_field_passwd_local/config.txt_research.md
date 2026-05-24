# Research: sources/base-system/shadow/tests/cktools/pwck/10_pwck_missing_field_passwd_local/config.txt

Source group: `group-004964-e314004d0bb4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/pwck/10_pwck_missing_field_passwd_local/config.txt`

- **Purpose**: Test fixture input for account/group setup in this `pwck` scenario.
- **Important symbols/configuration**:
  - `user foo`
  - `group foo with typo in group`
  - The second line appears intentionally malformed/noisy to create inconsistent local DB state.
- **Dependencies**: Consumed indirectly by shared test helpers (`save_config` / `change_config` flow in `pwck.test`).
- **Integration role**: Seeds config that makes `pwck` detect/fix local `tmp/passwd` + `tmp/shadow` issues while preserving system files.
- **Risks**:
  - Free-form text format is easy to typo in unintended ways, making failures ambiguous.
  - If parser behavior in shared helpers changes, this fixture may stop producing the intended state.
- **Study notes**: Verify how `common/config.sh` parses `config.txt` to confirm exactly which files/accounts are created or altered.

### `sources/base-system/shadow/tests/cktools/pwck/10_pwck_missing_field_passwd_local/pwck.exp`

- **Purpose**: Automates interactive `pwck` session and validates prompts/outcome.
- **Important symbols/configuration**:
  - `set timeout 2` and `expect_after default { ... FAIL ... }` enforce strict timing/expected output.
  - Runs `pwck tmp/passwd tmp/shadow`.
  - Expects:
    - `invalid password file entry`
    - prompt to delete passwd line `'foo:x:1000:1000::'`
    - prompt to delete shadow line `'foo:!:12977:0:99999:7:::'`
    - final `pwck: the files have been updated`
  - Checks exit code is `2`.
- **Dependencies**:
  - `expect` runtime.
  - Shell prompt handling assumes root (`expect "# "` after prompt setup).
  - `pwck` binary behavior/output strings.
- **Integration role**: Core behavioral assertion for this case: `pwck` detects malformed passwd entry + orphan shadow entry and updates local temp files.
- **Risks**:
  - Brittle against wording/localization changes in `pwck` messages.
  - Prompt matching is strict; non-root execution or different shell prompt breaks test.
  - Very short timeout (`2s`) can cause flaky failures under load/slow CI.
- **Study notes**: If modernizing, prefer regex-tolerant patterns and explicit privilege checks before prompt assertions.

### `sources/base-system/shadow/tests/cktools/pwck/10_pwck_missing_field_passwd_local/pwck.test`

- **Purpose**: End-to-end shell harness around the Expect script; prepares environment, runs test, and verifies file integrity.
- **Important symbols/configuration**:
  - `set -e` for fail-fast behavior.
  - Sources shared helpers:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Lifecycle:
    - `save_config` → `change_config`
    - trap on exit: log failure + `restore_config`
    - copy `/etc/passwd` and `/etc/shadow` to `tmp/`
    - run `./pwck.exp`
    - compare expected vs actual via `compare_file.pl`
    - cleanup temp files
    - log success + `restore_config` + clear trap
- **Dependencies**:
  - Shared test framework functions (`log_start`, `log_status`, `save_config`, `change_config`, `restore_config`).
  - `compare_file.pl`.
  - Access to `/etc/passwd`, `/etc/shadow`, and temp workspace.
- **Integration role**: Safety wrapper ensuring this `pwck` case validates both mutation of local temp DBs and non-mutation of system DBs (`/etc/*` compared to saved config baselines).
- **Risks**:
  - Assumes ability to read sensitive files (`/etc/shadow`), typically requiring root.
  - If trap/restore flow is interrupted unexpectedly, host config state could be at risk in poorly isolated environments.
  - Tight coupling to relative paths and shared harness layout.
- **Study notes**:
  - Key assertion pattern: local `tmp/*` should change as expected, system `/etc/*` should remain identical.
  - Review `data/passwd` and `data/shadow` fixtures to see exact post-fix canonical content expected from `pwck`.

