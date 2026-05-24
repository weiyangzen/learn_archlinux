# Research: sources/base-system/shadow/tests/chsh/09_chsh_myuser_to_missing_shell/config.txt

Source group: `group-004804-2da65ec216c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/chsh/09_chsh_myuser_to_missing_shell/chsh.test`

**Purpose**
- End-to-end regression test for `chsh` behavior when user `myuser` tries to switch to a shell path that should be rejected (`/tmp/bash`).
- Verifies both interactive flow success/failure signaling and that account databases remain unchanged.

**Important symbols/configuration**
- `set -e`: aborts on first failing shell command.
- Sources shared test helpers:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Lifecycle calls:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Failure trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Adds `/tmp/bash` to `/etc/shells`, then runs `su myuser -c "./run.exp /tmp/bash"`.

**Dependencies**
- External tools/scripts: `su`, `chmod`, `expect` script `run.exp`, `compare_file.pl`.
- Writable test environment for `/etc/shells`, `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- Pre-existing test fixtures: `data/passwd`, `config/etc/{group,shadow,gshadow}`.

**Integration role**
- Orchestrator for this test case directory: prepares mutable state, invokes interactive Expect driver, then validates no unintended DB changes.
- Uses common harness APIs, so results feed into broader shadow test logging/reporting conventions.

**Risks**
- Appending to `/etc/shells` without isolated namespace can leak state if cleanup fails.
- Depends on exact user/password (`myuser` / `myuserF00barbaz`) and prompt text shape.
- `chmod a+w tmp` broad permissions could hide permission-related defects.

**Study notes**
- Despite test name mentioning “missing shell,” this specific case asserts **invalid shell rejection** string from `chsh`.
- Critical invariant validated: passwd/group/shadow/gshadow should match fixtures after failed shell change.

---

## `sources/base-system/shadow/tests/chsh/09_chsh_myuser_to_missing_shell/config.txt`

**Purpose**
- Present but empty; likely placeholder for per-test metadata/config override used by surrounding tooling.

**Important symbols/configuration**
- No content; no local knobs defined.

**Dependencies**
- None in-file.

**Integration role**
- May satisfy test directory structure expectations in the suite.

**Risks**
- Empty placeholder can mislead maintainers into assuming missing config was accidental.

**Study notes**
- No runtime effect observable from provided content.

---

## `sources/base-system/shadow/tests/chsh/09_chsh_myuser_to_missing_shell/run.exp`

**Purpose**
- Automates interactive `chsh` session and asserts precise failure path when provided shell is rejected.

**Important symbols/configuration**
- `set timeout 5`: strict interaction timeout.
- CLI contract:
  - `run.exp [shell] [user]`
  - if user omitted, runs `chsh` for current account.
- Expect/send sequence:
  - waits for `Password:`
  - sends fixed password
  - validates prompts for changing shell
  - sends candidate shell
  - expects error: `chsh: $shell is an invalid shell`
- End-state check:
  - expects immediate `eof` with empty trailing buffer; otherwise writes `tmp/out` and fails.

**Dependencies**
- `/usr/bin/expect`
- `/usr/bin/chsh`
- Specific localized prompt/error text from `chsh` and PAM password prompt behavior.
- Writable `tmp/out` path for failure diagnostics.

**Integration role**
- Interactive assertion engine invoked by `chsh.test`; converts prompt-level behavior into pass/fail exit codes.

**Risks**
- Brittle against i18n/localization or upstream message wording changes.
- Hard-coded password and username-specific prompt expectation (`myuser`) reduce reuse.
- Short timeout may cause flaky failures on slow CI.

**Study notes**
- The `expect "$shell\r\n"` step ensures echoed input is observed before invalid-shell error, tightening behavioral checks.
- Buffer emptiness check after expected error is an additional guard against extra unexpected output.

