# Research: sources/base-system/shadow/tests/chsh/06_chsh_myuser_non_restricted_shell/config.txt

Source group: `group-004795-ecc803906710`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chsh/06_chsh_myuser_non_restricted_shell/chsh.test`
- **Purpose**: End-to-end test wrapper for `chsh` where `myuser` changes shell to a non-restricted shell (`/bin/sh`) and system account files are validated afterward.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - Sources `../../common/config.sh` and `../../common/log.sh`.
  - Lifecycle calls: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
  - `trap '... restore_config' 0`: ensures cleanup/logging on exit; trap cleared at success end.
  - `chmod a+w tmp`: enables write access for temp outputs (used by `run.exp` on failure).
  - Executes as target user: `su myuser -c "./run.exp /bin/sh"`.
  - Validates files with `../../common/compare_file.pl`:
    - `data/passwd` vs `/etc/passwd`
    - `config/etc/group` vs `/etc/group`
    - `config/etc/shadow` vs `/etc/shadow`
    - `config/etc/gshadow` vs `/etc/gshadow`
- **Dependencies**: POSIX shell, `su`, Perl compare script, shared test harness scripts, `expect` script `run.exp`, writable `tmp/`.
- **Integration role**: Scenario-specific test case in Shadow’s `chsh` suite; combines interactive action + post-state verification of account database files.
- **Risks/edge cases**:
  - Hard dependency on `myuser` credentials and prompts matching expected locale/text.
  - Any prompt/string drift in `chsh` can fail the test even if behavior is correct.
  - Cleanup relies on trap path; early environment issues before setup could leave unclear state.
- **Study notes**:
  - Check how `change_config` sets up `/etc/*` test fixtures to understand why only `passwd` is expected to differ.
  - Compare with sibling `chsh` tests to map restricted vs non-restricted shell behavior coverage.

### `sources/base-system/shadow/tests/chsh/06_chsh_myuser_non_restricted_shell/config.txt`
- **Purpose**: Placeholder/empty config file for this test case directory.
- **Important symbols/configuration**: None (file is empty).
- **Dependencies**: None directly.
- **Integration role**: Likely present for suite consistency/convention; no active logic here.
- **Risks/edge cases**: Empty file may mislead if readers assume per-test config exists.
- **Study notes**: Verify whether harness auto-loads `config.txt` in other tests; here it provides no parameters.

### `sources/base-system/shadow/tests/chsh/06_chsh_myuser_non_restricted_shell/run.exp`
- **Purpose**: Drives interactive `chsh` session via Expect to set `myuser`’s login shell.
- **Important symbols/configuration**:
  - `set timeout 5`: short interaction timeout.
  - CLI contract: `run.exp [shell] [user]` (shell required by script logic).
  - Spawns `/usr/bin/chsh` optionally with explicit username.
  - Expects exact prompts:
    - `Password: `
    - `Changing the login shell for myuser`
    - `Enter the new value, or press ENTER for the default`
    - `Login Shell ... ]: `
  - Sends hardcoded password: `myuserF00barbaz`.
  - Sends new shell (`$shell`), then checks for clean EOF with no unexpected buffer.
  - On unexpected trailing output, writes buffer to `tmp/out` and exits failure.
- **Dependencies**: `expect`, `/usr/bin/chsh`, predictable English prompt strings, test user/password, writable `tmp/`.
- **Integration role**: Interaction engine called by `chsh.test`; isolates TTY/prompt handling from shell wrapper.
- **Risks/edge cases**:
  - Brittle against localization or minor prompt wording changes.
  - Hardcoded credentials are test-fixture-specific.
  - Timeout `5` can be flaky under slow CI/load.
  - EOF-buffer check may fail on benign extra output/newlines.
- **Study notes**:
  - If test flakes, inspect `tmp/out` first.
  - Consider whether sibling tests share a reusable expect helper to reduce prompt-string duplication.

