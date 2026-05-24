# Research: sources/base-system/shadow/tests/grouptools/gpasswd/20_gpasswd_change_passwd-root-no_shadow_group/gpasswd.test

Source group: `group-005821-427a0ebad6a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/20_gpasswd_change_passwd-root-no_shadow_group/config.txt`

- **Purpose**: Human-readable fixture notes for the test scenario; records credential assumptions used by the interactive `expect` flow.
- **Important symbols/config**:
  - Comments indicate:
    - no testsuite password
    - root password: `rootF00barbaz`
    - myuser password: `myuserF00barbaz`
- **Dependencies**: Indirect only; consumed by people/maintainers, not parsed by scripts in this work item.
- **Integration role**: Documents expected auth state for this test directory, helping align local test environment with scripted interactions.
- **Risks**:
  - Credential drift risk if comments are not kept in sync with actual fixture/account state.
  - Plaintext password hints in repo comments can be sensitive (even if test-only).
- **Study notes**:
  - Treat this as fixture metadata, not executable config.
  - Cross-check with `save_config/change_config` behavior in shell harness when debugging auth failures.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/20_gpasswd_change_passwd-root-no_shadow_group/gpasswd.exp`

- **Purpose**: Drives an interactive `gpasswd` password-change session via `expect`, including user switch and prompt/password exchanges.
- **Important symbols/config**:
  - `set timeout 2`: very short global timeout.
  - `expect_after default { ... FAIL ... }`: default failure handler.
  - Args: `<run_user> <group> <g_password> <user_prompt>`.
  - Core flow:
    - `spawn /bin/su $run_user`
    - verify identity with `whoami`
    - run `gpasswd $group`
    - answer `New Password:` and `Re-enter new password:`
    - expect prompt, then `exit`, print `PASS`.
  - Uses `sleep 0.1` before sending passwords due to timing sensitivity.
- **Dependencies**:
  - Runtime tools: `/usr/bin/expect`, `/bin/su`, `whoami`, `gpasswd`.
  - Relies on shell prompt exact match from `user_prompt`.
- **Integration role**: Acts as the interactive executor invoked by `gpasswd.test`; validates behavior that is hard to express non-interactively.
- **Risks**:
  - Fragile prompt matching (`"$user_prompt"` exact string).
  - Timing flakiness from tiny timeout and fixed `sleep 0.1`.
  - Locale/output differences could break string matches (`New Password`, `Re-enter new password`).
- **Study notes**:
  - If failures are intermittent, first suspect timeout/prompt assumptions.
  - This script validates interaction success, while file-state assertions are done in the `.test` wrapper.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/20_gpasswd_change_passwd-root-no_shadow_group/gpasswd.test`

- **Purpose**: End-to-end test harness for “root can change a group password” scenario; executes interaction script then verifies system files.
- **Important symbols/config**:
  - `set -e`: fail fast.
  - Sources shared helpers:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Lifecycle:
    - `save_config`
    - `trap ... restore_config` on exit/failure
    - `change_config`
    - run `./gpasswd.exp root users usersPAS '# '`
    - compare files with `compare_file.pl`:
      - `config/etc/passwd` vs `/etc/passwd`
      - `config/etc/group` vs `/etc/group`
      - `config/etc/shadow` vs `/etc/shadow`
      - `data/gshadow` vs `/etc/gshadow`
    - mark success and restore config.
- **Dependencies**:
  - Shell + common test framework scripts/functions (`log_start`, `log_status`, `save_config`, `change_config`, `restore_config`).
  - Perl comparator `../../../common/compare_file.pl`.
  - `gpasswd.exp` and underlying system account/group files.
- **Integration role**: Primary orchestrator in this test case; binds fixture setup, interactive action, and post-condition verification.
- **Risks**:
  - Hard-coded prompt `'# '` assumes root shell prompt format.
  - Writes/compares real `/etc/*` paths in test environment; requires strict isolation.
  - Any divergence in fixture setup can cause false negatives across multiple file comparisons.
- **Study notes**:
  - Strong pattern: perform action, then assert unchanged files plus targeted change (`/etc/gshadow`).
  - Trap-based restore is critical; if extending test, preserve cleanup guarantees.

