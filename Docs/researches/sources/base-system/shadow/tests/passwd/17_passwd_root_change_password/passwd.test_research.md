# Research: sources/base-system/shadow/tests/passwd/17_passwd_root_change_password/passwd.test

Source group: `group-006883-2aa2a7fba3fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/passwd/17_passwd_root_change_password/passwd.exp`

- **Purpose**: Drives an interactive `passwd` session via Expect to verify that root can set a new password and that `passwd` exits successfully.
- **Important symbols/config**
  - `set timeout 2`: very short global timeout for each expect step.
  - `expect_after default { ... FAIL ... exit 1 }`: any unexpected output/timeout causes immediate failure.
  - Prompt normalization:
    - Spawns `/bin/sh`
    - Sets `PS1` to `# ` if UID is 0, else `$ `
    - Explicitly expects `# `, so test effectively requires root.
  - Hardcoded interaction:
    - sends `passwd`
    - expects exact prompts (`Enter new UNIX password`, `Retype new UNIX password`)
    - sends `rootpassword` twice
    - expects success string and then checks `$? == 0`.
- **Dependencies**
  - `expect` runtime.
  - System `passwd` command behavior and English prompt text.
  - Root privileges in test environment.
- **Integration role**
  - Serves as the execution core of test case `17_passwd_root_change_password`, invoked by `passwd.test`.
- **Risks**
  - Brittle against localization or prompt text changes.
  - `timeout 2` may be flaky on slow CI/VMs.
  - Fails outright if not running as root.
- **Study notes**
  - This script validates both user-visible success text and command exit code, giving stronger signal than output-only checks.

---

### `sources/base-system/shadow/tests/passwd/17_passwd_root_change_password/passwd.test`

- **Purpose**: Test harness that prepares controlled config state, runs `passwd.exp`, and verifies resulting account database files.
- **Important symbols/config**
  - `set -e`: abort on first failing command.
  - Sources shared helpers:
    - `../../common/config.sh`
    - `../../common/log.sh`
  - Lifecycle:
    - `save_config`
    - `trap '... restore_config' 0` for cleanup on failure/exit
    - `change_config`
    - run `./passwd.exp`
    - compare expected vs actual files with `../../common/compare_file.pl`
    - log success, restore config, clear trap.
  - File assertions:
    - `/etc/passwd` vs `config/etc/passwd`
    - `/etc/group` vs `config/etc/group`
    - `/etc/shadow` vs `data/shadow`
    - `/etc/gshadow` vs `config/etc/gshadow`
- **Dependencies**
  - Shared test framework functions (`log_start`, `log_status`, `save_config`, `change_config`, `restore_config`).
  - `compare_file.pl`.
  - Writable and test-controlled `/etc/*` account files (or isolated environment providing them).
- **Integration role**
  - End-to-end verifier for this scenario: not just interactive success, but exact post-state of credential/account files.
- **Risks**
  - Heavy dependence on global system file paths (`/etc/...`) requires strong isolation; unsafe on non-test hosts.
  - Expected fixtures can become stale if upstream default file formats/fields change.
- **Study notes**
  - The checks imply intent: only shadow content should change for password update, while passwd/group/gshadow remain unchanged for this case.

