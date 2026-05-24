# Research: sources/base-system/shadow/tests/usertools/useradd/43_useradd_default_no_final_eol/useradd.test

Source group: `group-007865-0a87310c776e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config.txt` — `43_useradd_default_no_final_eol/config.txt`
- **Purpose**
  - Defines the fixture state assumptions for account/group data used by this test case.
  - Documents intended group memberships/admin roles for `foo`, including asymmetric entries between `/etc/group` and `/etc/gshadow`.

- **Important symbols/configuration**
  - Commented credential notes (`root`, `myuser`) indicate expected test fixture passwords.
  - Key fixture lines:
    - `user foo` membership-only in `users` via `/etc/group`.
    - `user foo` membership-only in `tty` via `/etc/gshadow`.
    - Dual admin/member combinations for `fax` and `cdrom`, with a special `/etc/gshadow`-only note on `cdrom`.
  - File is part of a test named around “no final EOL”; handling of trailing newline absence is likely intentional.

- **Dependencies**
  - Consumed indirectly by test setup/compare helpers in this directory tree.
  - Coupled to canonical fixture files under `config/etc/*` used for post-run validation.

- **Integration role**
  - Serves as human-readable fixture intent for how identity/group databases should look before/after `useradd -D` mutation.
  - Helps ensure `useradd` default-setting does not corrupt account/group consistency.

- **Risks**
  - Divergence risk between this descriptive file and actual `config/etc/*` fixtures.
  - Asymmetric group/gshadow entries can be misread as errors rather than deliberate edge cases.

- **Study notes**
  - Verify whether this file is parsed by tooling or purely documentary.
  - Confirm absence of final newline if reproducing the exact edge condition.

---

### `useradd.test` — `43_useradd_default_no_final_eol/useradd.test`
- **Purpose**
  - Regression test: verifies `useradd` correctly accepts/handles input conditions where a relevant line/file lacks final EOL at EOF while setting defaults.

- **Important symbols/configuration**
  - `set -e`: fail fast on command errors.
  - `log_start`, `log_status`: standardized test lifecycle logging.
  - `save_config` / `restore_config` / `change_config`: fixture lifecycle management.
  - `trap '...; restore_config' 0`: ensures cleanup and failure logging on exit unless cleared.
  - Core action: `useradd -D -b /toto` (set default base directory).
  - Validation steps:
    - `diff -Nau data/useradd /etc/default/useradd`
    - `compare_file.pl` checks for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

- **Dependencies**
  - Shell libs: `../../../common/config.sh`, `../../../common/log.sh`.
  - Helper script: `../../../common/compare_file.pl`.
  - Fixture files: `data/useradd`, `config/etc/{passwd,group,shadow,gshadow}`.
  - Requires privilege/context allowing modifications to `/etc/default/useradd` and account DB files.

- **Integration role**
  - Part of shadow `usertools/useradd` test suite; validates parser/IO robustness around line termination edge cases while exercising `useradd -D`.
  - Guards against regressions that could mutate sensitive auth/group files unexpectedly.

- **Risks**
  - Environment-sensitive: running outside isolated test harness could alter host `/etc/*`.
  - Trap behavior relies on normal shell exit path; abrupt termination may bypass cleanup.
  - Only one default field (`-b`) is exercised; other defaults may still be vulnerable.

- **Study notes**
  - Inspect `data/useradd` to confirm expected exact file formatting (especially trailing newline behavior).
  - Review `change_config` implementation to see how EOF/no-EOL condition is injected.
  - Compare with neighboring test IDs for broader coverage of newline/EOF parsing cases.

