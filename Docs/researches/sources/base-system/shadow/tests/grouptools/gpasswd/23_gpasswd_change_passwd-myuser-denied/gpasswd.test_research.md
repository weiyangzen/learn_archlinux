# Research: sources/base-system/shadow/tests/grouptools/gpasswd/23_gpasswd_change_passwd-myuser-denied/gpasswd.test

Source group: `group-005830-592e5a4dac7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/23_gpasswd_change_passwd-myuser-denied/config.txt`
- **Purpose**: Declares the test precondition in plain language: `myuser` exists and is an admin of group `users`.
- **Important configuration**: This is human-readable metadata, not executable config; the real state is likely enforced by fixture files under `config/etc/*` used by the test harness.
- **Integration role**: Documents scenario intent for this test case (`...myuser-denied`), helping interpret why denial is expected.
- **Risks / caveats**: Wording may be confusing versus expected output (`Permission denied`), implying either:
  - only root may change group password in this path, or
  - comment/name drift exists between scenario description and actual authorization model.
- **Study notes**: Treat this file as intent annotation; verify effective group admin/root rules from `gpasswd` behavior and fixture `gshadow` entries rather than this text alone.

### `sources/base-system/shadow/tests/grouptools/gpasswd/23_gpasswd_change_passwd-myuser-denied/gpasswd.exp`
- **Purpose**: Expect script that runs an interactive `su` session as `myuser`, executes `gpasswd users`, and asserts denial (`gpasswd: Permission denied.`), then exits with `PASS`.
- **Important symbols / flow**:
  - `set timeout 2`, `expect_after default { ... FAIL ... }`: global strict failure behavior.
  - Args: `run_user`, `group`, `g_password`, `user_prompt` (though `g_password` is logged but never sent due denial path).
  - `spawn /bin/su $run_user` + prompt checks + `whoami` verification.
  - Core assertion: exact stderr/stdout match of `"gpasswd: Permission denied."`.
- **Dependencies**: `/usr/bin/expect`, `/bin/su`, `whoami`, `gpasswd`; shell prompt contract from caller.
- **Integration role**: Interactive executor used by `gpasswd.test` to validate authorization behavior under non-root user context.
- **Risks**:
  - Very brittle prompt matching (`'$ '` literal).
  - Very short timeout (`2s`) can cause flaky failures on slow CI.
  - Exact English message match is locale/output-format sensitive.
  - Comment `# Not an admin` may be stale/misleading if denial is actually “non-root cannot set group password”.
- **Study notes**: For robustness, future hardening could normalize locale (`LC_ALL=C`), relax prompt handling, and increase timeout.

### `sources/base-system/shadow/tests/grouptools/gpasswd/23_gpasswd_change_passwd-myuser-denied/gpasswd.test`
- **Purpose**: Shell harness for the scenario; sets up fixture state, runs `gpasswd.exp`, then verifies no system account DB files changed.
- **Important symbols / configuration**:
  - `set -e`: fail fast.
  - Sources shared helpers: `../../../common/config.sh`, `../../../common/log.sh`.
  - Lifecycle: `save_config` → `change_config` → run expect test → compare files → `restore_config`.
  - Cleanup guard: `trap 'log_status "$0" "FAILURE"; restore_config' 0` until success path clears trap.
  - Integrity checks via `compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies**: POSIX shell, shared test harness scripts, Perl compare tool, expect script, privileged fixture manipulation.
- **Integration role**: End-to-end regression test in Shadow’s `grouptools/gpasswd` suite ensuring unauthorized password-change attempts do not mutate account/group databases.
- **Risks**:
  - `log_start` description says root can change group passwd, which does not match this denial scenario name.
  - Assumes direct access to real `/etc/*` (or controlled test environment); unsafe outside isolated test runner.
  - Relies on interactive prompt contract passed as `'$ '`.
- **Study notes**: This test is primarily a **negative authorization + no-side-effects** check; useful when auditing privilege boundaries in account-management tooling.

