# Research: sources/base-system/shadow/tests/grouptools/gpasswd/69_gpasswd_change_passwd_2_tries/gpasswd.test

Source group: `group-006000-1112fd70301b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/69_gpasswd_change_passwd_2_tries/config.txt`
- **Purpose:** Declares the test precondition: `myuser` exists and is an admin of group `users`.
- **Important symbols/configuration:** Single natural-language requirement; no executable logic.
- **Dependencies:** Relies on the test harness setup (`change_config`) to materialize this account/group state.
- **Integration role:** Serves as fixture intent for the `gpasswd` scenario run by `gpasswd.test` + `gpasswd.exp`.
- **Risks:** If fixture provisioning diverges from this statement, the Expect script may fail for permission/auth reasons that look like functional regressions.
- **Study notes:** This test is role-sensitive (group admin path), not root path, despite test log text mentioning root.

### `sources/base-system/shadow/tests/grouptools/gpasswd/69_gpasswd_change_passwd_2_tries/gpasswd.exp`
- **Purpose:** Automates interactive `gpasswd` password change flow where first confirmation mismatches, then retry succeeds.
- **Important symbols/configuration:**
  - `set timeout 2` and `expect_after default { ... FAIL ... }` enforce fast failure.
  - Args: `run_user`, `group`, `g_password`, `user_prompt`.
  - Sequence: `su` to user, verify via `whoami`, run `gpasswd`, send mismatched pair (`wrong $g_password` then `$g_password`), expect `"They don't match; try again"`, then send matching pair.
  - Uses `sleep 0.1` before password sends to avoid prompt/readiness races.
- **Dependencies:** `/usr/bin/expect`, `/bin/su`, `gpasswd`, stable shell prompt, English prompt/output strings from `gpasswd`.
- **Integration role:** Core behavioral checker for retry logic in interactive password setting.
- **Risks:**
  - Fragile string matching (`"New Password: "`, `"Re-enter new password: "`, exact mismatch message) breaks under localization/version text changes.
  - Short timeout may be flaky on slow CI.
  - Prompt matching depends on exact `user_prompt` (`'$ '` in caller), which can vary by shell config.
- **Study notes:** Script validates both auth context switch and functional retry semantics, not just final file state.

### `sources/base-system/shadow/tests/grouptools/gpasswd/69_gpasswd_change_passwd_2_tries/gpasswd.test`
- **Purpose:** Shell harness orchestrating fixture setup, Expect run, and post-run filesystem assertions.
- **Important symbols/configuration:**
  - `set -e` for immediate abort on command errors.
  - Sources `../../../common/config.sh` and `../../../common/log.sh`.
  - Uses `save_config`, `change_config`, `restore_config`, and trap-on-exit failure logging.
  - Invokes `./gpasswd.exp myuser users usersPAS '$ '`.
  - Verifies `/etc/passwd`, `/etc/group`, `/etc/shadow` unchanged against `config/etc/*`; verifies `/etc/gshadow` matches `data/gshadow`.
- **Dependencies:** Common test framework scripts, Perl comparator `compare_file.pl`, permission to manipulate and read `/etc/*` within test environment.
- **Integration role:** End-to-end regression test ensuring only expected credential store changes occur after interactive retry flow.
- **Risks:**
  - Log message says “used by root” while execution uses `myuser`; potential naming/documentation drift.
  - Assumes deterministic `/etc/*` contents from fixture; external system drift can cause false failures.
  - Hardcoded prompt argument and account/group names reduce portability.
- **Study notes:** Strong invariant pattern: functional success is validated both by interactive completion (`PASS`) and precise file-level diffs.

