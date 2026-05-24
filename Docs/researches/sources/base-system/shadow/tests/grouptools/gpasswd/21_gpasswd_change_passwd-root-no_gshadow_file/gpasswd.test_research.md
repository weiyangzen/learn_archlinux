# Research: sources/base-system/shadow/tests/grouptools/gpasswd/21_gpasswd_change_passwd-root-no_gshadow_file/gpasswd.test

Source group: `group-005824-a7f1948a2006`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/21_gpasswd_change_passwd-root-no_gshadow_file/config.txt`

- **Purpose**: Human-readable fixture notes for this test case; records expected account passwords used by the test environment.
- **Important symbols/config**: Only comments:
  - `root password: rootF00barbaz`
  - `myuser password: myuserF00barbaz`
  - “no testsuite password” indicates no password is set for the generic testsuite user context.
- **Dependencies**: None at runtime; informational only.
- **Integration role**: Documents the credential assumptions that `gpasswd.exp`/`gpasswd.test` rely on when switching users.
- **Risks**: Secrets are hardcoded in plaintext comments (acceptable in isolated test fixtures, risky if reused elsewhere).
- **Study notes**: Treat as fixture metadata, not executable config.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/21_gpasswd_change_passwd-root-no_gshadow_file/gpasswd.exp`

- **Purpose**: Expect script that drives an interactive `su` + `gpasswd` flow to change a group password and assert prompt-level success.
- **Important symbols/config**:
  - `set timeout 2` and `expect_after default { ... FAIL ... }` enforce fast failure.
  - CLI args: `run_user`, `group`, `g_password`, `user_prompt`.
  - Core flow: `spawn /bin/su $run_user` → verify via `whoami` → run `gpasswd $group` → answer `New Password:` and `Re-enter new password:` prompts.
  - `sleep 0.1` inserted before sending passwords to avoid timing races.
- **Dependencies**: `expect`, `/bin/su`, `whoami`, `gpasswd`, shell prompt matching.
- **Integration role**: Automation backend called by `gpasswd.test`; provides deterministic pass/fail for interactive behavior that plain shell cannot easily script.
- **Risks**:
  - Prompt matching is brittle (`'# '` or other exact prompt text required).
  - Very short timeout (`2s`) may flake on slow systems.
  - Timing workaround (`sleep 0.1`) is race-prone across environments.
- **Study notes**: This script validates interaction success, not deep file-content correctness; those checks happen in the shell test.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/21_gpasswd_change_passwd-root-no_gshadow_file/gpasswd.test`

- **Purpose**: End-to-end test case asserting root can change a group password when `/etc/gshadow` is missing.
- **Important symbols/config**:
  - `set -e` for immediate failure.
  - Sources `../../../common/config.sh` and `../../../common/log.sh`.
  - Uses `save_config`, `change_config`, `restore_config`, with failure trap:
    - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
  - Deletes `/etc/gshadow`, runs `./gpasswd.exp root users usersPAS '# '`.
  - Post-checks:
    - `/etc/passwd` equals `config/etc/passwd`
    - `/etc/group` equals `data/group`
    - `/etc/shadow` equals `config/etc/shadow`
    - `/etc/gshadow` does not exist
- **Dependencies**: POSIX shell, test harness common scripts, `gpasswd.exp`, `compare_file.pl`, system account files under `/etc`.
- **Integration role**: Scenario-specific regression test in `shadow` grouptools suite; verifies fallback behavior without `gshadow` and guards system-file side effects.
- **Risks**:
  - Directly mutates `/etc/*`; must run in isolated test environment.
  - Assumes root-level capabilities and exact prompt format via expect script.
  - If trap/restore fails, host account files could remain altered.
- **Study notes**: The key assertion is not just command success but file-state invariants after the operation, especially absence of recreated `/etc/gshadow`.

