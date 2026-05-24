# Research: sources/base-system/shadow/tests/su/05/su_user_wrong_passwd_syslog.test

Source group: `group-006951-3d03a99c936c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/su/05/config.txt`
- **Purpose:** Documents test fixture assumptions for test case `su/05`.
- **Important configuration:** States this case reuses case `04` config but with `SYSLOG_SU_ENAB="no"`.
- **Credentials context:** Notes expected test passwords (`rootF00barbaz`, `myuserF00barbaz`) and that `testsuite` is passwordless.
- **Integration role:** Serves as human-readable metadata for how `su_user_wrong_passwd_syslog.test` should be interpreted.
- **Risks:** Actual effective config is indirect (“same as 04”), so understanding depends on another file not shown here.
- **Study notes:** Cross-read with `su/04` config to confirm exactly what logging knobs differ besides `SYSLOG_SU_ENAB`.

### `sources/base-system/shadow/tests/su/05/run_su_failed.exp`
- **Purpose:** Expect script that validates failed `su` authentication path and ensures caller identity remains unchanged after failure.
- **Important symbols/logic:**
  - `set timeout 5`, `expect_after default { ... FAIL ... }` => strict fail-fast harness.
  - CLI contract: `run_su.exp <user> <password> <prompt>` (expects 3 args).
  - Hardcoded identity check: expects `uid=424243(testsuite) gid=424243 groups=424243`.
  - Flow: `su testsuite` → verify prompt/ID → `su $user` → send password → expect `su: Authentication failure` → verify still `testsuite` → `PASS`.
  - Uses `sleep 0.1` before sending password to avoid race.
- **Dependencies:** `/usr/bin/expect`, `/bin/su`, shell prompt matching (`"$ "`), `id` output format, English `su` messages.
- **Integration role:** Core behavioral probe used by the shell wrapper test to create a known failed `su` event for log validation.
- **Risks:**
  - Locale/message sensitivity (`Password: ` and `Authentication failure`).
  - Prompt sensitivity (`$ ` exact match).
  - Hardcoded UID/GID makes environment coupling tight.
  - Timing sensitivity around `sleep 0.1`.
- **Study notes:** If this flakes, check locale, prompt customization, PAM message variations, and user provisioning in test setup.

### `sources/base-system/shadow/tests/su/05/su_user_wrong_passwd_syslog.test`
- **Purpose:** End-to-end shell test for failed `su` to non-root user with syslog-related config applied.
- **Important symbols/flow:**
  - Sources shared harness files: `../../common/config.sh`, `../../common/log.sh`.
  - Lifecycle: `save_config` → `change_config` → run expect script with wrong password → inspect `/var/log/auth.log` → `restore_config`.
  - Trap strategy: default EXIT trap marks failure + restores config; cleared at success end.
  - Assertions:
    - Must contain: `FAILED su for myuser by testsuite`.
    - Intended absence check for `- pts/[0-9]+ testsuite:myuser`.
- **Dependencies:** POSIX `sh`, shared common test helpers, expect script, writable/readable `/var/log/auth.log`, `grep`, `sync`.
- **Integration role:** Case `05` policy/logging validation tying auth behavior to logging output expectations under this config variant.
- **Risks:**
  - `grep -v -q -E ... /var/log/auth.log` is a weak/likely incorrect absence assertion (passes if *any* non-matching line exists, which is usually true).
  - Assumes log file backend/path is `/var/log/auth.log` (not journal-only setups).
  - Log race/noise from unrelated auth events can affect pattern checks.
- **Study notes:** For reliable “not logged” validation, invert with `if grep -q -E ...; then fail; fi` (or equivalent).

