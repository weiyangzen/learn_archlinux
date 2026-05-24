# Research: sources/base-system/shadow/tests/grouptools/gpasswd/71_gpasswd_change_passwd_4_tries/gpasswd.test

Source group: `group-006006-35076963d008`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/71_gpasswd_change_passwd_4_tries/config.txt`

- **Purpose**: Declares the precondition for this test scenario: `myuser` exists and is an admin of group `users`.
- **Important symbols/configuration**: Human-readable fixture requirement only; no executable symbols.
- **Dependencies**: Relies on the test harness/environment setup to provision `myuser` and group admin rights before execution.
- **Integration role**: Serves as scenario metadata for the `71_gpasswd_change_passwd_4_tries` case; aligns with `gpasswd.exp` assumptions about permissions.
- **Risks**: If fixture state drifts (user missing, wrong group ownership/admin flag), test may fail for setup reasons rather than gpasswd retry logic.
- **Study notes**: Treat this as a contract for environment state, not an assertion artifact.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/71_gpasswd_change_passwd_4_tries/gpasswd.exp`

- **Purpose**: Automates an interactive `gpasswd` password-change flow and verifies lockout behavior after repeated mismatched password entries.
- **Important symbols/configuration**:
  - `set timeout 2` and `expect_after default { ... FAIL ... }` enforce fast failure.
  - Positional args: `run_user`, `group`, `g_password`, `user_prompt`.
  - `spawn /bin/su $run_user` ensures non-root interactive path where password prompts occur.
  - Repeated sequence: send mismatched pair (`wrong <pass>` then `<pass>`) three times, expecting `"They don't match; try again"` twice, then `"gpasswd: Try again later"` on third failure.
- **Dependencies**:
  - `expect` runtime and `/bin/su`.
  - Stable prompt string matching (`user_prompt`).
  - `gpasswd` exact output strings (locale/output-sensitive).
- **Integration role**: Core behavioral validator for this case; it is invoked by `gpasswd.test` and determines PASS/FAIL before file integrity checks.
- **Risks**:
  - Fragile timing (`sleep 0.1`) indicates race sensitivity with TTY input readiness.
  - Prompt/output text coupling can break with localization or upstream message changes.
  - Short timeout (`2s`) may cause flakiness on slow CI/VM environments.
- **Study notes**: This test targets retry-limit UX/state handling rather than final password update success; expected terminal state is denial (`Try again later`) and shell prompt recovery.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/71_gpasswd_change_passwd_4_tries/gpasswd.test`

- **Purpose**: Orchestrates end-to-end test execution with environment snapshot/restore and post-run system file consistency checks.
- **Important symbols/configuration**:
  - `set -e` for fail-fast shell behavior.
  - Imports: `../../../common/config.sh` and `../../../common/log.sh`.
  - Lifecycle: `save_config` → `change_config` → run `./gpasswd.exp ...` → compare `/etc/*` against expected fixtures.
  - Trap: `trap '... restore_config' 0` ensures rollback on failure path; later cleared on success.
  - Invocation args: `./gpasswd.exp myuser users usersPAS '$ '`.
- **Dependencies**:
  - Common harness functions/scripts: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
  - `../../../common/compare_file.pl`.
  - Fixture files under `config/etc/{passwd,group,shadow,gshadow}`.
- **Integration role**: Wrapper test entrypoint used by broader shadow testsuite; validates both interactive behavior and no-unexpected-mutation guarantees across account databases.
- **Risks**:
  - Hardcoded prompt `'$ '` must match shell prompt after `su`.
  - Strong dependence on exact fixture snapshots can fail if unrelated environment differences leak in.
  - Comments mention passwords/credentials; even test-only secrets can create hygiene concerns if reused elsewhere.
- **Study notes**: The final four `compare_file.pl` checks imply the negative-path expectation: after retry exhaustion, account/group DB state should match predefined expected files exactly.

