# Research: sources/base-system/shadow/tests/su/10_su_sulog_success/run_su.exp

Source group: `group-006964-f5859f08d3bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/su/10_su_sulog_success/config.txt`
- **Purpose**: Human-readable credential notes for this test scenario (`su` success path + `sulog` validation).
- **Important symbols/config**:
  - `root password: rootF00barbaz`
  - `myuser password: myuserF00barbaz`
  - `# no testsuite password` indicates passwordless transition to `testsuite` is expected.
- **Dependencies**: Indirect; consumed by humans/maintainers, not parsed in the shown scripts.
- **Integration role**: Documents the account state assumed by `run_su.exp` and `su.test`.
- **Risks**:
  - Plaintext test passwords in repo (acceptable for isolated test fixtures, but easy to misuse if copied into real environments).
  - Drift risk if actual fixture setup changes but comments are not updated.
- **Study notes**: Treat as scenario metadata, not executable config.

## `sources/base-system/shadow/tests/su/10_su_sulog_success/run_su.exp`
- **Purpose**: Expect-based interactive driver that verifies `su` authentication and identity switch from `testsuite` to target user.
- **Important symbols/config**:
  - `set timeout 2` and `expect_after default { ... FAIL ... }` enforce fast fail behavior.
  - CLI contract: `run_su.exp <user> <password> <prompt>`.
  - Hard checks:
    - Initial shell prompt for `testsuite`: `"$ "`.
    - `id` output must include exact `uid=424243(testsuite) gid=424243 groups=424243`.
    - Password prompt: `"Password: "`.
    - Target identity regex: `\($user\).*\($user\).*\($user\)`.
- **Dependencies**:
  - `/usr/bin/expect`, `/bin/su`, shell prompt behavior, `id` command output format.
  - Existing `testsuite` and target user accounts/passwords.
- **Integration role**: Core behavioral check called by `su.test`; establishes that login succeeds and correct user context is reached before log-file assertions.
- **Risks**:
  - Very short timeout (`2s`) can cause flaky failures on slow CI.
  - Prompt assumptions (`$ `) are brittle if shell init or locale changes.
  - Hardcoded UID/GID for `testsuite` tightly couples to fixture provisioning.
  - `sleep 0.1` workaround signals timing sensitivity around password input readiness.
- **Study notes**: This script validates interaction correctness, not just exit codes; it is the test’s most environment-sensitive component.

## `sources/base-system/shadow/tests/su/10_su_sulog_success/su.test`
- **Purpose**: End-to-end test wrapper for “`su` can switch to non-root user” plus `/var/log/sulog` content verification.
- **Important symbols/config**:
  - `set -e` for immediate failure on command errors.
  - Shared harness imports: `../../common/config.sh`, `../../common/log.sh`.
  - Lifecycle controls:
    - `save_config`, `change_config`, `restore_config`
    - failure trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0`
  - Executes: `./run_su.exp myuser myuserF00barbaz '$ '`.
  - Sulog check:
    - captures `wc -l /var/log/sulog` to `tmp/sulog`
    - filters expected dynamic lines using date prefix `SU %m/%d %H:%M` and `grep -E -v`
    - compares with golden file `data/sulog` via `diff -auN`.
- **Dependencies**:
  - Shell utilities: `wc`, `date`, `cat`, `grep`, `diff`, `rm`.
  - Writable `tmp/` and readable `/var/log/sulog`.
  - Common test framework functions from sourced scripts.
- **Integration role**: Orchestrator that combines config mutation, interaction test (`run_su.exp`), and audit-log regression check; reports via `log_start/log_status`.
- **Risks**:
  - Date granularity (`%H:%M`) may collide with unrelated log entries in same minute.
  - `/dev/pts/[0-9]*` regex may miss alternate PTY naming on nonstandard systems.
  - Depends on exact sulog formatting; format drift can produce false failures.
- **Study notes**: The sulog validation is a normalization pattern: remove expected volatile lines, then diff against stable fixture content.

