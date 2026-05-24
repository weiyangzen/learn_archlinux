# Research: sources/base-system/shadow/tests/log/faillog/23_faillog-a_removed_user/faillog.test

Source group: `group-006381-0f93ef0e8e6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/23_faillog-a_removed_user/config.txt`
- **Purpose**: Declares test precondition for this case: user `foo` must exist with UID `1000`.
- **Important symbols/configuration**: Single requirement line, effectively an environment contract for the test harness.
- **Dependencies**: Relies on account state in `/etc/passwd` (and likely shadow setup) matching this assumption before test start.
- **Integration role**: Acts as metadata/input for the broader `shadow` test framework so the scenario is reproducible.
- **Risks**: If UID/user differs, later scripted expectations may fail or become misleading.
- **Study notes**: Treat this file as a strict fixture declaration, not executable logic.

### FILE: `sources/base-system/shadow/tests/log/faillog/23_faillog-a_removed_user/faillog.test`
- **Purpose**: Validates `faillog -a` behavior when one user (`bar`) has failed-login records but is removed from passwd/shadow afterward.
- **Important symbols/configuration**:
  - `set -e` for fail-fast shell behavior.
  - Sources shared helpers: `../../../common/config.sh` and `../../../common/log.sh`.
  - Uses `save_config` / `restore_config`, plus `trap` for cleanup-on-failure.
  - Reinitializes `/var/log/faillog` to empty, then triggers failed logins for `foo`, `bar`, `baz`.
  - Deletes `bar` from `/etc/passwd` and `/etc/shadow`.
  - Captures `faillog -a` output and validates first 28 chars (`cut -c-28`) against `data/faillog.list`.
- **Dependencies**:
  - System files: `/var/log/faillog`, `/etc/passwd`, `/etc/shadow`.
  - External tools: `faillog`, `sed`, `cut`, `diff`, `expect` script (`login.exp`).
  - Expected baseline file: `data/faillog.list`.
- **Integration role**: End-to-end regression test around logging/reporting semantics in the `shadow` suite’s log/faillog area.
- **Risks**:
  - Direct edits to real `/etc/passwd` and `/etc/shadow` are high-impact if cleanup fails.
  - Comment says faillog file “will not be restored”; this may leak state across tests.
  - Output comparison by fixed columns (`-c-28`) is format-fragile across locale/version changes.
- **Study notes**:
  - Core assertion is list/reporting behavior after account deletion, not authentication correctness.
  - Test likely checks whether removed-user faillog entries are still represented in `faillog -a` output.

### FILE: `sources/base-system/shadow/tests/log/faillog/23_faillog-a_removed_user/login.exp`
- **Purpose**: Generates a failed login attempt for a specified user to populate `/var/log/faillog`.
- **Important symbols/configuration**:
  - Argument handling: defaults to `foo` when no user is passed.
  - `expect_after default` error handler prints `FAIL` and exits nonzero on unexpected interaction.
  - Spawns `/bin/bash`, runs `login <user>`, waits for `Password:`, sends `badpass`, expects return to `login:` prompt, then exits.
- **Dependencies**:
  - `expect` runtime and `/bin/bash`.
  - Availability/behavior of `login` command and prompt strings (`Password:`, `login:`).
- **Integration role**: Helper fixture tool invoked multiple times by `faillog.test` to create deterministic failed-login records for different usernames.
- **Risks**:
  - Prompt matching is brittle (localized prompts, PAM banners, timing variations).
  - Very short timeouts (`2`/`5` seconds) can cause flakiness under load or slow CI.
- **Study notes**:
  - This script intentionally does not authenticate; it exists only to create failure entries quickly and repeatedly.

