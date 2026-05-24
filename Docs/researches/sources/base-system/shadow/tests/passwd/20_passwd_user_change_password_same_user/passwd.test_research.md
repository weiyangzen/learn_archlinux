# Research: sources/base-system/shadow/tests/passwd/20_passwd_user_change_password_same_user/passwd.test

Source group: `group-006895-2966a4c52967`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/passwd/20_passwd_user_change_password_same_user/passwd.exp`

- **Purpose**: End-to-end `expect` interaction test for `passwd` where user `foo` changes their own password after logging in via `su -l foo`.
- **Important symbols/config**:
  - `set timeout 2`: very short interaction timeout.
  - `expect_after default { ... FAIL ... exit 1 }`: any unmatched/late interaction fails test hard.
  - Prompt bootstrap: sets `PS1` based on `id -u` and expects root prompt `# ` first.
  - Validates identity with exact `id` output: `uid=1000(foo) gid=1000(foo) groups=1000(foo)`.
  - Password flow checks exact prompts/messages and final exit code `0`.
- **Dependencies**:
  - Runtime tools: `/usr/bin/expect`, `/bin/sh`, `su`, `id`, `passwd`.
  - Test fixture assumptions: user `foo` exists and current password is `foopassword`.
- **Integration role**:
  - Behavioral driver called by the companion `.test` shell wrapper.
  - Produces a strict pass/fail signal (`OK` + `exit 0`, or immediate failure).
- **Risks**:
  - Brittle to localization or wording changes (`passwd` prompt strings must match exactly).
  - Brittle to prompt formatting differences (`# ` / `$ ` exact expectations).
  - Timeout `2s` can cause flaky failures on slow CI or loaded environments.
  - Hardcoded UID/GID (`1000`) may fail if fixture provisioning differs.
- **Study notes**:
  - This test validates the **interactive UX contract** as much as functionality.
  - Because it checks unchanged shell prompt and `$?`, it confirms command success from the caller shell context, not just message text.

### FILE: `sources/base-system/shadow/tests/passwd/20_passwd_user_change_password_same_user/passwd.test`

- **Purpose**: Test harness that prepares/restores config state, runs `passwd.exp`, then verifies system account databases against expected fixtures.
- **Important symbols/config**:
  - `set -e`: fail fast on command errors.
  - Sources shared helpers: `../../common/config.sh` and `../../common/log.sh`.
  - Lifecycle:
    - `save_config`
    - `trap ... restore_config` on exit/failure
    - `change_config`
    - run `./passwd.exp`
    - verify `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` via `compare_file.pl`
    - mark success and cleanup trap.
  - Log string says `"root can change her password"`; this appears inconsistent with scenario directory/name (same-user change by `foo`).
- **Dependencies**:
  - Shared test framework functions in `common/`.
  - `../../common/compare_file.pl` and fixture files under `config/` and `data/`.
  - Requires permissions/environment allowing staged config manipulation and reads of `/etc/*`.
- **Integration role**:
  - Canonical orchestrator for this case in the shadow test suite; ensures both action execution and post-state integrity checks.
  - Enforces no unintended changes to `passwd/group/gshadow` and expected change to `shadow`.
- **Risks**:
  - Tight coupling to fixture contents; any upstream format/policy change can break expected-file comparisons.
  - Trap-based restoration is robust, but any failure before `save_config` (not shown here) would be dangerous in similar patterns.
  - Message mismatch in `log_start` can mislead debugging/reporting.
- **Study notes**:
  - This wrapper verifies **database-level side effects**, complementing interactive prompt validation from `passwd.exp`.
  - Good example of split responsibilities: interaction in `expect`, state auditing in shell harness.

