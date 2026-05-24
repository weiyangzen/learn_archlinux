# Research: sources/base-system/shadow/tests/cktools/pwck/05_pwck_missing_field_passwd_keep/config.txt

Source group: `group-004951-4f58efd9c220`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/cktools/pwck/05_pwck_missing_field_passwd_keep/config.txt`

- **Purpose**: Scenario descriptor for this `pwck` test case; defines synthetic account/group inputs used by the test fixture setup.
- **Important symbols/configuration**:
  - `user foo`
  - `group foo with typo in group`
  These lines indicate a deliberately malformed or inconsistent group-side setup paired with user `foo`.
- **Dependencies**: Consumed indirectly by shared test harness logic (likely via `change_config`/fixture generators in `common` scripts), not executed directly.
- **Integration role**: Seeds test data that should trigger `pwck` diagnostics about account database inconsistencies.
- **Risks**:
  - Free-form text (`with typo in group`) implies parser sensitivity; small format changes could break fixture generation.
  - Behavior depends on external harness interpretation, which is not shown here.
- **Study notes**: Confirm exact grammar expected by config loader in `../../../common` to understand how this line maps to `/etc/{passwd,group,shadow,gshadow}` fixtures.

---

## `sources/base-system/shadow/tests/cktools/pwck/05_pwck_missing_field_passwd_keep/pwck.exp`

- **Purpose**: Expect script that drives interactive `pwck` behavior and asserts prompts/exit status for this corruption case.
- **Important symbols/configuration**:
  - `set timeout 2` and `expect_after default { ... FAIL ... }`: strict, fail-fast interaction window.
  - Spawns `/bin/sh`, normalizes prompt to `# ` for predictable matching.
  - Checks for:
    - `"invalid password file entry"`
    - prompt to delete passwd line for `foo` -> answers `no`
    - `"no matching password file entry in /etc/passwd"`
    - prompt to delete shadow line for `foo` -> answers `yes`
  - Verifies final `pwck` exit code is `2`.
- **Dependencies**:
  - `expect` runtime.
  - `pwck` binary and root shell context (script expects `# `).
  - Preloaded malformed account DB state from test setup.
- **Integration role**: Core behavioral assertion layer for interactive remediation policy: keep bad passwd entry, remove orphaned shadow entry, and return warning/error status.
- **Risks**:
  - Fragile exact-string matching against localized/version-dependent `pwck` messages.
  - Tight timeout (`2s`) can cause flaky failures on slow CI.
  - Prompt assumptions may fail if shell/profile emits extra output.
- **Study notes**: If porting across distros/locales, message matching likely needs regex/localization handling and potentially longer timeout.

---

## `sources/base-system/shadow/tests/cktools/pwck/05_pwck_missing_field_passwd_keep/pwck.test`

- **Purpose**: Top-level shell test harness wrapper that prepares system files, runs `pwck.exp`, then verifies post-state of all relevant account DB files.
- **Important symbols/configuration**:
  - `set -e`: abort on first failing command.
  - Sources `../../../common/config.sh` and `../../../common/log.sh`.
  - Lifecycle:
    1. `save_config`
    2. `trap ... restore_config` on exit/failure
    3. `change_config`
    4. run `./pwck.exp`
    5. compare resulting files via `../../../common/compare_file.pl`
       - `/etc/passwd` vs `config/etc/passwd`
       - `/etc/group` vs `config/etc/group`
       - `/etc/shadow` vs `data/shadow`
       - `/etc/gshadow` vs `config/etc/gshadow`
    6. mark success, restore, clear trap
- **Dependencies**:
  - Shared test utilities in `tests/common`.
  - `compare_file.pl`.
  - Ability to modify/read system account files in test environment.
- **Integration role**: Ensures the interactive choices from `pwck.exp` produce exact filesystem-level side effects, not just expected prompts.
- **Risks**:
  - Touches real `/etc/*` paths; requires strict sandboxing/isolation to avoid host damage.
  - Test correctness depends on hidden helper semantics (`save_config/change_config/restore_config`).
  - Missing or mismatched golden files (`config/...`, `data/shadow`) can cause opaque failures.
- **Study notes**: Review `common/config.sh` for isolation mechanics (chroot/temp root vs direct host edits) before running outside controlled CI/lab environments.

