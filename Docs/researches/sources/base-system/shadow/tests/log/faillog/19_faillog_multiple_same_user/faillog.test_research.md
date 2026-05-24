# Research: sources/base-system/shadow/tests/log/faillog/19_faillog_multiple_same_user/faillog.test

Source group: `group-006365-9aed35a87901`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/19_faillog_multiple_same_user/config.txt`

- **Purpose**
  - Declares required fixture state for this test: user `foo` must exist with UID `1000`.
- **Important symbols/configuration**
  - Plain-text requirement: `user foo exists, UID 1000`.
- **Dependencies**
  - Consumed by the test harness or setup scripts (not shown here) that provision/check accounts before running `faillog.test`.
- **Integration role**
  - Ensures deterministic mapping between login attempts and `/var/log/faillog` records for `foo`.
- **Risks**
  - If UID/user mapping differs on host, expected output comparisons can fail even if `faillog` behavior is correct.
- **Study notes**
  - This file is minimal but critical: it encodes preconditions rather than executable logic.

---

### FILE: `sources/base-system/shadow/tests/log/faillog/19_faillog_multiple_same_user/faillog.test`

- **Purpose**
  - End-to-end shell test validating `faillog` output when multiple failed logins occur, including repeated attempts for the same username.
- **Important symbols/configuration**
  - `set -e`: abort on command failure.
  - Sources shared harness helpers: `../../../common/config.sh` and `../../../common/log.sh`.
  - `save_config` / `change_config` / `restore_config`: environment mutation + cleanup lifecycle.
  - `trap 'log_status ... "FAILURE"; restore_config' 0`: default failure handling until explicit success path.
  - Resets log file with `> /var/log/faillog`.
  - Executes failed login attempts via `./login.exp` for users: `foo`, `bar`, `bar`, `baz`.
  - Captures `faillog` output, truncates columns (`cut -c-28`), compares with golden file `data/faillog.list`.
- **Dependencies**
  - Runtime tools: POSIX shell, `faillog`, `cut`, `diff`, `cat`.
  - Writable `/var/log/faillog`.
  - Expect script `login.exp`.
  - Test data file `data/faillog.list` and writable `tmp/`.
- **Integration role**
  - Regression test in Shadow’s logging test suite, checking user listing behavior from `/var/log/faillog` under repeated failures.
  - Column cut indicates tolerance for variable tail fields (dates/counters formatting), focusing comparison on stable prefix.
- **Risks**
  - Directly truncates `/var/log/faillog` and explicitly notes it will not be restored; risky on non-isolated systems.
  - Assumes prompt/behavior compatible with `login.exp`; environment differences (PAM/login prompts, shell prompt) may cause flakes.
  - Hard-coded column width (`-c-28`) may hide meaningful formatting regressions outside that slice.
- **Study notes**
  - Test intent (“reports all entry from /var/log/faillog”) and repeated `bar` attempts suggest verifying aggregation/list presence behavior for duplicate username failures.

---

### FILE: `sources/base-system/shadow/tests/log/faillog/19_faillog_multiple_same_user/login.exp`

- **Purpose**
  - Expect automation that triggers one failed `login` attempt for a target username.
- **Important symbols/configuration**
  - User arg parsing: first CLI arg or default `foo`.
  - `set timeout` and `expect_after default { ... FAIL ... }`: fail-fast on unexpected interaction/timeouts.
  - `spawn /bin/bash`, expect root-like prompt `# `, run `login $user`.
  - Waits for `"Password: "`, sends fixed bad password `badpass`, then expects return to `"login: "`.
  - Exits shell and returns success (`exit 0`) if expected dialogue completes.
- **Dependencies**
  - `expect` interpreter.
  - `/bin/bash`, `login` command, terminal interaction semantics.
- **Integration role**
  - Reusable stimulus generator for `faillog.test`: each invocation should append/update failed-login record for the selected username.
- **Risks**
  - Prompt assumptions (`# `, `Password: `, `login: `) are locale/ distro/ PAM dependent.
  - Very short timeouts can be flaky under load/CI latency.
  - Sends plaintext test password; acceptable for isolated test but not portable to hardened interactive policies.
- **Study notes**
  - Script validates login failure path only; it does not verify successful auth or account state directly.

