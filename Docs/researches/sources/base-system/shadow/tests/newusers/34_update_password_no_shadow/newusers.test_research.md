# Research: sources/base-system/shadow/tests/newusers/34_update_password_no_shadow/newusers.test

Source group: `group-006721-ee6c565501ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/34_update_password_no_shadow/config.txt`

- **Purpose:** Declares test preconditions for scenario `34_update_password_no_shadow`.
- **Important symbols/configuration:**
  - `User foo exists, with password fooPass`
  - `/etc/shadow will be destroyed`
- **Dependencies:** Consumed by shared test harness/config tooling (not shown here) to seed account state before running `newusers.test`.
- **Integration role:** Acts as fixture metadata for the `shadow` project’s `newusers` regression tests; defines initial system account/shadow-file conditions.
- **Risks/edge concerns:** Human-readable and implicit; correctness depends on external parser/harness behavior. If harness semantics change, this file may silently stop enforcing intended setup.
- **Study notes:** Treat this as declarative fixture input, not executable logic. Cross-check with `change_config` behavior in test script to confirm how this text is interpreted.

## FILE: `sources/base-system/shadow/tests/newusers/34_update_password_no_shadow/newusers.test`

- **Purpose:** Verifies `newusers` can update an existing user password when `/etc/shadow` and `/etc/gshadow` are absent.
- **Important symbols/configuration:**
  - `set -e` for fail-fast behavior.
  - Sources shared helpers: `../../common/config.sh`, `../../common/log.sh`.
  - Lifecycle calls: `save_config`, `change_config`, `restore_config`.
  - Failure trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0`.
  - Test action: `newusers data/newusers.list`.
  - Assertions:
    - `/etc/passwd` matches `data/passwd` via `compare_file.pl`.
    - `/etc/group` matches `config/etc/group`.
    - `/etc/shadow` and `/etc/gshadow` must not exist.
- **Dependencies:**
  - External command: `newusers`.
  - Perl comparator: `../../common/compare_file.pl`.
  - Fixture files: `data/newusers.list`, `data/passwd`, `config/etc/group`.
  - System files: `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Integration role:** Regression/integration test in shadow’s suite for non-shadow password-update path; validates behavior and file side effects under legacy/no-shadow condition.
- **Risks/edge concerns:**
  - Operates on real `/etc/*` paths; relies heavily on harness isolation and reliable `save_config`/`restore_config`.
  - If cleanup/trap fails, host state could be impacted.
  - Assumes deterministic `newusers` output formatting/content in passwd/group files.
- **Study notes:**
  - This test intentionally asserts **absence** of shadow files after execution, not regeneration.
  - Success path explicitly clears trap after restore (`trap '' 0`) to avoid false failure logging.
  - Good reference for understanding how shadow tests model destructive system-file scenarios safely via harness wrappers.

