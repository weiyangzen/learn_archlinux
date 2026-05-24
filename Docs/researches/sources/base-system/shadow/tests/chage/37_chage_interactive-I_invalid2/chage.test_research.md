# Research: sources/base-system/shadow/tests/chage/37_chage_interactive-I_invalid2/chage.test

Source group: `group-004649-ab94b9074073`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/chage/37_chage_interactive-I_invalid2/chage.test`

- **Purpose**: Shell harness for a negative interactive `chage` test. It validates that an invalid field entry does not mutate account databases.
- **Important symbols/config**:
  - `set -e`: fail fast on command errors.
  - `log_start`, `log_status`: test lifecycle reporting from shared test utilities.
  - `save_config` / `change_config` / `restore_config`: sandbox-like fixture setup/teardown.
  - `trap '... restore_config' 0`: guarantees cleanup on exit, marking failure unless explicitly cleared.
- **Dependencies**:
  - Shared scripts: `../../common/config.sh`, `../../common/log.sh`.
  - Expect scenario: `./run.exp`.
  - Verifier: `../../common/compare_file.pl`.
- **Integration role**:
  - Runs the interactive session as `myuser1`, then compares `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against expected fixture copies under `config/etc/*`.
  - Confirms rejected interactive input leaves identity/auth files unchanged.
- **Risks/observations**:
  - Relies on live `/etc/*` paths; safety depends entirely on correct fixture redirection inside `change_config`.
  - `set -e` plus trap is robust, but any missing helper script breaks the flow early.
- **Study notes**:
  - Pattern indicates shadow test suite style: run action, then assert full file-level invariants.
  - Useful reference for testing “failure path must be non-destructive.”

## `sources/base-system/shadow/tests/chage/37_chage_interactive-I_invalid2/config.txt`

- **Purpose**: Minimal fixture declaration for this test case.
- **Important symbols/config**:
  - `group foo, GID 1000`: declares a test group entry expected in generated config.
- **Dependencies**:
  - Consumed by common config tooling (`config.sh` helpers), not directly by `chage.test`.
- **Integration role**:
  - Seeds baseline account/group state before running `run.exp`.
- **Risks/observations**:
  - Very sparse fixture; correctness depends on defaults or additional generated entities from shared test framework.
- **Study notes**:
  - Keep in mind this file likely augments, not fully defines, the environment.

## `sources/base-system/shadow/tests/chage/37_chage_interactive-I_invalid2/run.exp`

- **Purpose**: Drives `chage` interactive prompts and injects an invalid value to trigger an error.
- **Important symbols/config**:
  - `set timeout 5`: short interaction timeout.
  - `spawn /usr/bin/chage myuser1`: launches target command.
  - Sequential `expect -re` + `send` for prompts; sends `-2` for “Password Inactive” to provoke validation failure.
  - Expects exact error: `chage: error changing fields\r\n`.
- **Dependencies**:
  - `expect` runtime.
  - Prompt text/format from the installed `chage` binary and locale.
- **Integration role**:
  - Behavioral core of the test: proves invalid interactive input is rejected.
  - Paired with `chage.test` post-checks to validate no file mutation after rejection.
- **Risks/observations**:
  - Regexes are brittle against prompt wording changes, localization, or formatting differences.
  - Contains commented-out step for account expiration date, suggesting incomplete/unstable coverage for later prompts.
- **Study notes**:
  - Good example of negative-path CLI interaction testing; file-integrity assertions are intentionally delegated to the shell harness.

