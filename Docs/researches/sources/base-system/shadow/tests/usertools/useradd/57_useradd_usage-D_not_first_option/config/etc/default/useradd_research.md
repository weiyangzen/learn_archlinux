# Research: sources/base-system/shadow/tests/usertools/useradd/57_useradd_usage-D_not_first_option/config/etc/default/useradd

Source group: `group-007923-0ff782aabe65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/57_useradd_usage-D_not_first_option/config/etc/default/useradd`

- **Purpose**
  - Test fixture for `useradd` default configuration (`/etc/default/useradd`) used by a shadow test case (`57_useradd_usage-D_not_first_option`).
  - Provides non-standard defaults so the test can detect whether `useradd` reads and applies defaults correctly when `-D` is not the first CLI option.

- **Important symbols / configuration**
  - `SHELL=/bin/foobar`: intentionally unusual shell to make default-shell behavior observable.
  - `GROUP=10`: default primary group when `-n` is used (per comments).
  - `HOME=/tmp`: default base home directory.
  - `INACTIVE=12`: days after password expiry before permanent disable.
  - `EXPIRE=2007-12-02`: default account expiration date.
  - Optional settings are commented out:
    - `SKEL` (skeleton directory)
    - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

- **Dependencies**
  - Parsed by `useradd(8)` logic in shadow’s usertools.
  - Semantics depend on command-line flags (`-D`, `-n`, `-g`) and the default precedence rules implemented by `useradd`.
  - Used by the test harness via the `config/etc/default/useradd` path (fixture-style override of runtime config root).

- **Integration role**
  - Acts as controlled input for a specific CLI parsing/behavior test.
  - Supports assertions around default reporting/application and option-order handling in `useradd`.

- **Risks / edge cases**
  - `EXPIRE=2007-12-02` is in the past; behavior may differ if code validates or rejects expired defaults.
  - `SHELL=/bin/foobar` likely does not exist; useful for testing parsing, but could cause failures if execution/validation is stricter than expected.
  - Group/home assumptions (`GROUP=10`, `HOME=/tmp`) may interact with environment-specific account/group setups if isolation is weak.
  - Commented options (`SKEL`, `CREATE_MAIL_SPOOL`) are not covered by this fixture unless enabled in another test.

- **Study notes**
  - Focus review on how `useradd` merges CLI options with file defaults and whether option order affects `-D` behavior.
  - Compare this fixture with other `tests/usertools/useradd/*/config/etc/default/useradd` variants to map which default keys are explicitly exercised across cases.
  - If debugging failures, inspect whether the test environment chroots or remaps config paths consistently to avoid host `/etc/default/useradd` leakage.

