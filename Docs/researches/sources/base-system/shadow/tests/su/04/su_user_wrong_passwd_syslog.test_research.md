# Research: sources/base-system/shadow/tests/su/04/su_user_wrong_passwd_syslog.test

Source group: `group-006947-f8aeda7634e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/su/04/config.txt`
- **Purpose:** Documents test fixture credentials for this `su/04` scenario; indicates no password for `testsuite`, and known passwords for `root`/`myuser`.
- **Important symbols/configuration:** Comment-only metadata; `testsuite` passwordless assumption is central to later automation.
- **Dependencies:** Indirectly depends on account setup done elsewhere in the test harness/environment.
- **Integration role:** Human-readable companion for the test case; aligns with credentials used by `.exp`/`.test` scripts.
- **Risks:** Secrets are plaintext (even if test-only); drift risk if actual fixture passwords change and comments are not updated.
- **Study notes:** Verify where these users/passwords are provisioned (likely common setup scripts) to confirm source of truth.

## `sources/base-system/shadow/tests/su/04/run_su_failed.exp`
- **Purpose:** Expect script that validates failed authentication when switching from `testsuite` to a target user with wrong password.
- **Important symbols/configuration:**  
  - `timeout 5`, `expect_after default { ... FAIL ... }` for global failure handling.  
  - CLI args: `<user> <password> <prompt>`.  
  - Hard-coded identity check: `uid=424243(testsuite) gid=424243 groups=424243`.  
  - Expects exact strings: `"Password: "`, `"su: Authentication failure\r"`, shell prompt `"$ "`.
- **Dependencies:** `expect`, `/bin/su`, interactive shell prompt behavior, preexisting `testsuite` account, deterministic `id` output format.
- **Integration role:** Core reusable action script invoked by shell tests to exercise negative password path.
- **Risks:**  
  - Brittle against locale/message changes (`Authentication failure` text).  
  - Prompt sensitivity (`$ `) and tty behavior can break in different shells/PAM stacks.  
  - `sleep 0.1` race workaround is timing fragile.  
  - Hard-coded UID/GID ties to one fixture layout.
- **Study notes:** Check whether other tests parameterize locale/prompt/UID checks; this script currently only partially uses its `prompt` arg (expect lines remain `"$ "` literals).

## `sources/base-system/shadow/tests/su/04/su_user_wrong_passwd.test`
- **Purpose:** Test wrapper asserting `su` to existing non-root user fails with wrong password.
- **Important symbols/configuration:**  
  - `set -e`; sources `../../common/config.sh` and `../../common/log.sh`.  
  - Lifecycle: `save_config` → `change_config` → run `./run_su_failed.exp myuser myuserF00barbaz_wrongpass '$ '` → `restore_config`.  
  - Failure trap logs status and restores config.
- **Dependencies:** Common harness functions (`log_start`, `log_status`, config mutation helpers), Expect script, fixture users.
- **Integration role:** Declares one concrete regression/behavior test in `su/04`, using shared harness conventions.
- **Risks:** Depends on external fixture state and the brittle expectations in `run_su_failed.exp`; if `change_config` alters auth behavior unexpectedly, false negatives possible.
- **Study notes:** Inspect `common/config.sh` to understand what auth/logging knobs are being changed for this case.

## `sources/base-system/shadow/tests/su/04/su_user_wrong_passwd_syslog.test`
- **Purpose:** Extends wrong-password scenario by verifying expected auth failure entries in `/var/log/auth.log`.
- **Important symbols/configuration:**  
  - Reuses same setup and `run_su_failed.exp` call as previous test.  
  - Calls `sync`, dumps `/var/log/auth.log`, then greps for:  
    - `"FAILED su for myuser by testsuite"`  
    - regex `"\- /dev/pts/[0-9]+ testsuite:myuser"`.
- **Dependencies:** Syslog/audit pipeline writing to `/var/log/auth.log`, log format matching these patterns, grep with ERE support.
- **Integration role:** Adds observability/logging contract checks beyond CLI behavior.
- **Risks:** Highly environment-specific: log path, daemon timing, message format, and PAM/syslog configuration can vary; can be flaky despite `sync`.
- **Study notes:** Confirm whether harness normalizes rsyslog/journald behavior; portability may require conditional skips or alternate log backends.

## `sources/base-system/shadow/tests/su/04/su_wrong_user.test`
- **Purpose:** Verifies `su` behavior when target user does not exist (`myuser2`): expected exit code and stderr content.
- **Important symbols/configuration:**  
  - Runs `/bin/su myuser2 -c pwd > tmp/out 2> tmp/err`.  
  - Captures nonzero exit (`status`), expects `status=1`.  
  - Asserts `tmp/out` is empty and `tmp/err` matches golden file `data/wrong_user.err` via `diff -au`.
- **Dependencies:** `/bin/su` error semantics, fixture golden file, writable `tmp/` directory, common harness scripts.
- **Integration role:** Negative-path test for nonexistent user handling, complementing wrong-password tests.
- **Risks:** Error text comparison is exact and likely locale/version sensitive; if command unexpectedly succeeds, `status` may remain unset before `test "$status" = "1"` under `set -e`.
- **Study notes:** Review `data/wrong_user.err` and locale settings in harness to understand how strict message matching is stabilized.

