# Research: sources/base-system/shadow/tests/su/06/su_user_syslog.test

Source group: `group-006954-cfbc06385c81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/su/06/config.txt`
- **Purpose:** Documents expected test credentials for this `su` test case.
- **Important symbols/configuration:**  
  - Comments state `root` password `rootF00barbaz` and `myuser` password `myuserF00barbaz`.  
  - Explicitly notes there is no password for `testsuite`.
- **Dependencies:** Indirectly coupled to account setup in the test environment; values must match actual user database state.
- **Integration role:** Human-readable fixture metadata used by operators/maintainers to understand why `run_su.exp` first switches to `testsuite` and then authenticates as another user.
- **Risks:** Plaintext credentials in repository comments can be reused accidentally outside isolated test environments.
- **Study notes:** Treat as environment contract, not executable config; drift between this file and real test users will cause false debugging trails.

### `sources/base-system/shadow/tests/su/06/run_su.exp`
- **Purpose:** Expect-driven interaction test that verifies `su` from passwordless `testsuite` to a target user requiring password, then confirms identity switch.
- **Important symbols/configuration:**  
  - `set timeout 2` and `expect_after default { ... FAIL ... }` enforce fast failure.  
  - CLI args: `<user> <password> <prompt>`.  
  - Hardcoded validation for testsuite identity: `uid=424243(testsuite) gid=424243 groups=424243`.  
  - Looks for `"Password: "` prompt, sends password, then matches target prompt and regex-checks `id` output for `($user)` triplet.
- **Dependencies:**  
  - `/usr/bin/expect` runtime.  
  - `/bin/su`, `id`, working PAM/auth stack and terminal prompt behavior.  
  - Presence of `testsuite` and target user with expected passwords.
- **Integration role:** Core executor called by shell wrapper test (`su_user_syslog.test`) before log assertions.
- **Risks:**  
  - Very tight timeout (`2s`) and `sleep 0.1` can be flaky on slow systems.  
  - Hardcoded UID/GID makes test environment-specific.  
  - Prompt matching is strict (`"$ "` or provided prompt), sensitive to shell customization/localization.
- **Study notes:** This script verifies both authentication path and post-switch identity, not syslog content; logging checks are deferred to wrapper.

### `sources/base-system/shadow/tests/su/06/su_user_syslog.test`
- **Purpose:** End-to-end shell test ensuring `su` to non-root user succeeds and writes expected auth log entries.
- **Important symbols/configuration:**  
  - `set -e` for immediate abort on command failure.  
  - Sources shared helpers: `../../common/config.sh`, `../../common/log.sh`.  
  - Uses `save_config`/`change_config` and trap-based `restore_config`.  
  - Runs `./run_su.exp myuser myuserF00barbaz '$ '`.  
  - Greps `/var/log/auth.log` for:
    - `Successful su for myuser by testsuite`
    - `\+ /dev/pts/[0-9]+ testsuite:myuser`
- **Dependencies:**  
  - Common test framework functions (`log_start`, `log_status`, config mutators).  
  - Writable/readable `/var/log/auth.log` with expected syslog format.  
  - Working `sync`, `grep`, `cat`, and permissions to run `su` tests.
- **Integration role:** Scenario-level validator that combines interactive `su` behavior with audit/syslog verification.
- **Risks:**  
  - Log format and path are distro/syslog-implementation dependent.  
  - Potential race despite `sync`; log write timing may still vary.  
  - One progress message contains typo (`tstsuite`) but grep pattern uses correct `testsuite` (message mismatch only).
- **Study notes:** Good example of layered testing: interaction handled in Expect script, policy/audit evidence checked here; trap cleanup ensures config restoration on failure.

