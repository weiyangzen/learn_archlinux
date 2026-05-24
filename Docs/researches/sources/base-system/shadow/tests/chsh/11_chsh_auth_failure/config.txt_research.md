# Research: sources/base-system/shadow/tests/chsh/11_chsh_auth_failure/config.txt

Source group: `group-004810-a931d19465f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chsh/11_chsh_auth_failure/chsh.test`

- **Purpose**
  - End-to-end regression test for `chsh` auth failure path: verifies non-root user cannot change shell with wrong password.
  - Confirms no account database files are modified after failed auth.

- **Important symbols / configuration**
  - `set -e`: fail fast on command errors.
  - `. ../../common/config.sh`, `. ../../common/log.sh`: imports shared test harness helpers.
  - `save_config` / `change_config` / `restore_config`: snapshot, apply test fixture config, then restore.
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`: ensures cleanup and failure log on unexpected exit.
  - `su myuser -c "./run.exp /bin/bash"`: runs expect scenario as non-root user.
  - `compare_file.pl` checks:
    - `data/passwd` vs `/etc/passwd`
    - `config/etc/group` vs `/etc/group`
    - `config/etc/shadow` vs `/etc/shadow`
    - `config/etc/gshadow` vs `/etc/gshadow`

- **Dependencies**
  - Shell test harness in `../../common/`.
  - `expect` script `run.exp`.
  - System tools: `su`, `chmod`, Perl compare script.
  - Test fixtures under `data/` and `config/etc/`.

- **Integration role**
  - Scenario-specific test case within `shadow/tests/chsh` suite.
  - Exercises PAM auth handling and verifies filesystem/account DB invariants after denial.

- **Risks / fragility**
  - Hard-coded user `myuser` must exist in test setup.
  - Relies on exact auth prompt/error behavior through PAM and locale-sensitive output.
  - `chmod a+w tmp` broadens permissions; safe in isolated test env but risky outside.
  - Direct comparison with `/etc/*` implies privileged, controlled environment requirements.

- **Study notes**
  - Success criterion is “failure to authenticate” + “no mutations in passwd/group/shadow/gshadow.”
  - Trap reset at end (`trap '' 0`) indicates explicit success path cleanup override.

---

### FILE: `sources/base-system/shadow/tests/chsh/11_chsh_auth_failure/config.txt`

- **Purpose**
  - Placeholder/companion config marker for this test case.

- **Important symbols / configuration**
  - File is empty; no inline configuration provided.

- **Dependencies**
  - Likely consumed implicitly by common harness conventions (directory-level fixture discovery), but no direct content dependency here.

- **Integration role**
  - Structural artifact to keep test layout consistent with other cases.

- **Risks / fragility**
  - Empty config may be misleading if readers expect overrides here.

- **Study notes**
  - Actual effective config comes from `config/` subtree and common scripts, not this file.

---

### FILE: `sources/base-system/shadow/tests/chsh/11_chsh_auth_failure/run.exp`

- **Purpose**
  - Automates interactive `chsh` session to validate authentication failure on wrong password input.

- **Important symbols / configuration**
  - `set timeout 5`: short interaction timeout.
  - Args:
    - required: target shell (`[shell]`, though not used directly in command invocation).
    - optional second arg: username passed to `chsh`.
  - Spawn logic:
    - `spawn /usr/bin/chsh [user]` if user arg provided.
    - else `spawn /usr/bin/chsh`.
  - Interaction assertions:
    - expects `Password: `
    - sends `wrong pass\r`
    - expects exact `chsh: PAM: Authentication failure\r\n`
  - EOF check:
    - If extra buffered output exists at EOF, writes to `tmp/out` and fails.

- **Dependencies**
  - `/usr/bin/expect`, `/usr/bin/chsh`.
  - PAM-backed auth/error behavior.
  - Writable `tmp/` directory for failure output.

- **Integration role**
  - Core interaction driver invoked by `chsh.test` under `su myuser`.
  - Encapsulates TTY/prompt handling that shell script alone cannot robustly do.

- **Risks / fragility**
  - Exact-string matching is brittle across PAM modules, distro patches, i18n/locales, or message wording changes.
  - 5-second timeout may be too tight on slow CI/VM environments.
  - First argument `shell` is parsed but not used; potential confusion or stale interface.

- **Study notes**
  - Test intentionally validates a negative path and strict output contract, not just exit status.
  - Capturing unexpected trailing output (`tmp/out`) supports post-failure debugging.

