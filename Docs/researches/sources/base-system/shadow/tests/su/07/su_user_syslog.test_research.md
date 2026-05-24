# Research: sources/base-system/shadow/tests/su/07/su_user_syslog.test

Source group: `group-006957-5def22366502`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/su/07/config.txt`
- **Purpose**: Human-readable credential notes for this `su` test scenario; not executable config.
- **Important symbols/config**:
  - `root password: rootF00barbaz`
  - `myuser password: myuserF00barbaz`
  - Explicit note that `testsuite` has no password.
- **Dependencies**: Indirectly tied to test scripts that use these credentials (`run_su.exp`, `su_user_syslog.test`).
- **Integration role**: Documents expected account setup so scripted login/switch steps succeed.
- **Risks**:
  - Contains plaintext test passwords; safe only in isolated test fixtures.
  - Drift risk if account fixtures/passwords change but this note is not updated.
- **Study notes**: Treat as operator/test-maintainer documentation rather than machine-consumed input.

### FILE: `sources/base-system/shadow/tests/su/07/run_su.exp`
- **Purpose**: Expect-based interactive test driver for `su`: switch to passwordless `testsuite`, then `su` to target user with password, validate identity/prompt, and return pass/fail.
- **Important symbols/config**:
  - `set timeout 2`: tight global timeout.
  - `expect_after default { ... FAIL ... }`: default failure handler.
  - CLI contract: `run_su.exp <user> <password> <prompt>`.
  - Hardcoded identity check for testsuite: `uid=424243(testsuite) gid=424243 groups=424243`.
  - Password prompt match: `"Password: "`.
  - Small delay before password send: `sleep 0.1`.
  - Post-switch identity regex: `\($user\).*\($user\).*\($user\)`.
- **Dependencies**:
  - `/usr/bin/expect`, `/bin/su`, shell prompt behavior, `id` output format.
  - Pre-created `testsuite` and target user accounts with known credentials.
- **Integration role**: Core execution helper invoked by the shell test; establishes behavioral truth for successful `su` to non-root user.
- **Risks**:
  - Brittle against locale/output changes (`Password:` and exact `id` text).
  - Hardcoded UID/GID makes environment assumptions strict.
  - `timeout 2` can create flaky failures on slow systems.
  - Prompt matching expects simple `$ ` form; custom prompts may break it.
- **Study notes**: Read this first to understand the behavioral contract the shell test asserts.

### FILE: `sources/base-system/shadow/tests/su/07/su_user_syslog.test`
- **Purpose**: End-to-end shell test: run `su` scenario and verify syslog/auth log records for successful switch.
- **Important symbols/config**:
  - Sources shared helpers: `../../common/config.sh`, `../../common/log.sh`.
  - Uses `save_config`, `change_config`, `restore_config`.
  - Failure trap: `trap 'log_status ... "FAILURE"; restore_config' 0`.
  - Executes: `./run_su.exp myuser myuserF00barbaz '$ '`.
  - Log assertions on `/var/log/auth.log`.
- **Dependencies**:
  - Test harness helper scripts/functions, `run_su.exp`.
  - Writable/readable `/var/log/auth.log`, `grep`, `sync`.
  - System logging configured to emit `su` events into auth log.
- **Integration role**: Wraps the interactive `su` check with logging verification and harness lifecycle/reporting.
- **Risks**:
  - **Likely assertion bug**:  
    `grep -v -q -E "\+ pts/[0-9]+ testsuite:myuser" /var/log/auth.log`  
    `-v -q` succeeds if *any non-matching line* exists, so this check can pass even when target line is absent.
  - Echo text typo (`tstsuite`) may mislead debugging.
  - Hardcoded `/var/log/auth.log` path may not match all distro/journald setups.
- **Study notes**: This file is mainly orchestration + log assertions; correctness of grep logic is the key point to validate when maintaining this test.

