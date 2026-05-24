# Research: sources/base-system/shadow/tests/su/11_su_sulog_failure/run_su.exp

Source group: `group-006968-f637959ef45c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/su/11_su_sulog_failure/config.txt`
- **Purpose:** Test fixture notes documenting account password state expected by this test case.
- **Important symbols/configuration:**  
  - `testsuite` user has no password.  
  - `root` password comment: `rootF00barbaz`.  
  - `myuser` password comment: `myuserF00barbaz`.
- **Dependencies:** Indirectly consumed by humans and aligned with `su.test`/`run_su.exp` hardcoded credentials.
- **Integration role:** Serves as quick reference for environment preconditions used by this specific `su` logging-failure scenario.
- **Risks:** Comments can drift from real test setup if credentials or account policy changes elsewhere.
- **Study notes:** Not parsed programmatically in the shown files; treat as documentation, not source of truth.

### FILE: `sources/base-system/shadow/tests/su/11_su_sulog_failure/run_su.exp`
- **Purpose:** Automates interactive `su` behavior via Expect to validate a failed password attempt while remaining in `testsuite`.
- **Important symbols/configuration:**  
  - `set timeout 5`; `expect_after default` forces fail-fast.  
  - CLI contract: `run_su.exp <user> <password> <prompt>` (expects 3 args).  
  - Hard checks for identity string: `uid=424243(testsuite) gid=424243 groups=424243`.  
  - Sends intentionally wrong password: `"$password wrong"`.
- **Dependencies:** `/usr/bin/expect`, `/bin/su`, shell prompt matching (`"$ "`), functioning `id` command, test account `testsuite`.
- **Integration role:** Core execution driver called by `su.test`; establishes session transitions and confirms failed `su` leaves caller unchanged.
- **Risks:**  
  - Prompt matching is brittle (`"$ "` exact).  
  - UID/GID/group IDs are hardcoded and environment-specific.  
  - Timing sensitivity (`sleep 0.1`) may be flaky under load/slow systems.
- **Study notes:** This script validates interaction outcome, while log correctness is validated separately in `su.test`.

### FILE: `sources/base-system/shadow/tests/su/11_su_sulog_failure/su.test`
- **Purpose:** End-to-end shell test asserting failed `su` attempt behavior and `/var/log/sulog` output normalization.
- **Important symbols/configuration:**  
  - Sources shared helpers: `../../common/config.sh`, `../../common/log.sh`.  
  - Uses `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.  
  - Trap on exit defaults to failure logging + config restore, then cleared on success.  
  - Invokes `./run_su.exp myuser myuserF00barbaz '$ '`.  
  - Sulog filtering allows current minute and previous minute via `d1`/`d2` patterns.
- **Dependencies:** POSIX shell tools (`wc`, `date`, `cat`, `grep`, `diff`, `rm`), writable `tmp/`, readable `/var/log/sulog`, baseline file `data/sulog`.
- **Integration role:** Wrapper/orchestrator for this test case in shadow’s `su` test suite; combines interaction test plus log-file verification.
- **Risks:**  
  - Log matching depends on locale/time format and GNU `date -d` behavior.  
  - `/dev/pts/[0-9]*` regex assumes PTY naming convention.  
  - Strict diff against `data/sulog` can break with harmless log-format changes.
- **Study notes:** The grep chain intentionally strips expected dynamic sulog lines before diffing; remaining content must match golden baseline exactly.

