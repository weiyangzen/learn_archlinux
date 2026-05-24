# Research: sources/base-system/shadow/tests/usertools/usermod/42_usermod-u_copy_faillog_entry/usermod.test

Source group: `group-008178-c2e11e07cbd2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/usermod/42_usermod-u_copy_faillog_entry/config.txt`

- **Purpose**: Declares the initial fixture assumption for the test: user `foo` exists with UID `1000`.
- **Important symbols/config**: Single precondition line, no executable logic.
- **Dependencies**: Depends on test harness/parser in Shadow test framework that reads this file to provision/validate test state.
- **Integration role**: Baseline identity state that `usermod.test` later mutates (`1000 -> 4242`) to validate faillog behavior across UID change.
- **Risks**: If fixture setup is skipped or parser behavior changes, the test may fail for unrelated reasons (missing user, wrong UID).
- **Study notes**: Treat as contract for test reproducibility; verify how `save_config/change_config` consume this file in shared test helpers.

---

### `sources/base-system/shadow/tests/usertools/usermod/42_usermod-u_copy_faillog_entry/login.exp`

- **Purpose**: Uses `expect` to force one failed login attempt for `foo`, creating a faillog entry before UID change.
- **Important symbols/configuration**:
  - `set timeout 5`
  - `expect_after default { ... FAIL ... }` for fail-fast behavior
  - `spawn /bin/bash` then `login foo`
  - Sends bad password `badpass`
- **Dependencies**: `expect`, `/bin/bash`, `login` command/prompt behavior, TTY-interactive login flow.
- **Integration role**: Generates the pre-migration faillog state consumed by `usermod.test` (`faillog > tmp/faillog.out`).
- **Risks**:
  - Prompt-string fragility (`# `, `Password: `, `login: `) across distro/localization/PAM stacks.
  - Timing sensitivity (`sleep 0.1`, timeout 5s).
  - Requires root-like shell prompt context assumptions.
- **Study notes**: If flaky, check prompt matching and locale; consider pattern-hardening before interpreting failures as `usermod` regressions.

---

### `sources/base-system/shadow/tests/usertools/usermod/42_usermod-u_copy_faillog_entry/usermod.test`

- **Purpose**: End-to-end regression test asserting `usermod -u` does not alter/create unexpected `/var/log/faillog` content when changing UID.
- **Important symbols/configuration**:
  - `set -e` strict exit-on-error.
  - Harness hooks: `. ../../../common/config.sh`, `. ../../../common/log.sh`, `save_config`, `change_config`, `restore_config`.
  - Failure trap: `trap 'log_status ... "FAILURE"; restore_config' 0`.
  - Key actions:
    1. Truncate/create `/var/log/faillog`.
    2. Run `./login.exp` to create failed login record.
    3. Capture faillog snapshot (`tmp/faillog.out`).
    4. `usermod -u 4242 foo`.
    5. Verify `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` via `compare_file.pl`.
    6. Re-capture faillog and `diff -au` snapshots.
- **Dependencies**: Shadow utilities (`usermod`, `faillog`, `login`), Perl comparator script, shared test harness scripts, write access to `/etc/*` and `/var/log/faillog`.
- **Integration role**: Validates cross-file/account metadata consistency plus faillog invariance during UID migration; part of usermod test suite coverage for log-side effects.
- **Risks**:
  - Directly modifies system files/logs; must run in isolated test environment.
  - Comment notes `/var/log/faillog` “will not be restored”; potential residue outside harness restore scope.
  - External command output format changes may affect snapshot diff stability.
- **Study notes**:
  - Test intent is invariance of faillog content before/after UID change, not just command success.
  - Compare expected files in `data/` and `config/etc/` to understand exact account DB deltas expected from `usermod -u`.

