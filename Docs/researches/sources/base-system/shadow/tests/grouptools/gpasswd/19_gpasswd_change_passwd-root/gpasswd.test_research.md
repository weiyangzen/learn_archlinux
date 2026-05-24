# Research: sources/base-system/shadow/tests/grouptools/gpasswd/19_gpasswd_change_passwd-root/gpasswd.test

Source group: `group-005818-5eee3b9dd7f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/19_gpasswd_change_passwd-root/config.txt`

- **Purpose**: Documents test account password assumptions for this case (`root`, `myuser`) and notes that there is no separate “testsuite” password.
- **Important symbols/configuration**:
  - Comment-only metadata:
    - `root password: rootF00barbaz`
    - `myuser password: myuserF00barbaz`
- **Dependencies**: Indirectly depends on test environment provisioning matching these credentials.
- **Integration role**: Acts as human-readable fixture context for the sibling test scripts; no executable effect by itself.
- **Risks**:
  - Credentials are in plaintext comments (acceptable in test fixtures, but still sensitive if reused elsewhere).
  - Drift risk if environment passwords change but comments are not updated.
- **Study notes**: Treat as documentation, not source of truth; execution logic comes from `gpasswd.test` + `gpasswd.exp`.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/19_gpasswd_change_passwd-root/gpasswd.exp`

- **Purpose**: `expect` automation that logs in as a target user and performs interactive `gpasswd <group>` password change flow.
- **Important symbols/configuration**:
  - `set timeout 2`: aggressive timeout for each expect step.
  - `expect_after default { ... FAIL ... }`: global fallback failure handler.
  - Args: `<run_user> <group> <g_password> <user_prompt>`.
  - Uses prompt matching (`expect "$user_prompt"`) as flow synchronization.
  - Sends password twice (`New Password`, `Re-enter new password`), with `sleep 0.1` before each send to avoid race.
- **Dependencies**:
  - `/usr/bin/expect`, `/bin/su`, `gpasswd`, shell prompt behavior, configured user credentials.
- **Integration role**:
  - Invoked by `gpasswd.test` as the interactive executor for the scenario “root changes group password”.
  - Produces `PASS`/`FAIL` signal via exit code and stdout/stderr.
- **Risks**:
  - Prompt-coupled; mismatched `user_prompt` breaks flow.
  - Very short timeout (`2s`) can cause flaky failures on slow systems.
  - `expect "$ "` after `exit` assumes a specific post-exit shell prompt.
  - Password handling is plaintext in process interaction/log stream.
- **Study notes**:
  - Key reliability mechanism is explicit prompt gating plus short sleeps.
  - Good candidate for robustness hardening: broader prompt patterns, longer timeout, less prompt-specific final check.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/19_gpasswd_change_passwd-root/gpasswd.test`

- **Purpose**: End-to-end test driver validating that root can change a group password and only expected account DB files change.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - Loads shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
  - Lifecycle calls: `save_config`, `change_config`, `restore_config`.
  - Safety trap: on exit, logs failure and restores config unless cleared.
  - Executes: `./gpasswd.exp root users usersPAS '# '`.
  - Validates files with `compare_file.pl`:
    - `/etc/passwd`, `/etc/group`, `/etc/shadow` unchanged vs fixture
    - `/etc/gshadow` matches expected changed fixture (`data/gshadow`)
- **Dependencies**:
  - Shell test harness functions from shared `common/` scripts.
  - Perl comparison helper.
  - Writable test sandbox for `/etc/*`-like files managed by harness.
- **Integration role**:
  - Scenario case in shadow’s `grouptools/gpasswd` suite; combines interaction script + file-state assertions + logging/reporting.
- **Risks**:
  - Hardcoded prompt `'# '` and test values (`users`, `usersPAS`) assume specific environment conventions.
  - If harness isolation fails, could target real system files (mitigated by `change_config`/`restore_config` pattern, but still critical).
  - Strong reliance on exact fixture outputs can fail with platform-specific formatting differences.
- **Study notes**:
  - Test intent is twofold: behavioral success of interactive command and precise file mutation boundary (only `gshadow` should differ).

