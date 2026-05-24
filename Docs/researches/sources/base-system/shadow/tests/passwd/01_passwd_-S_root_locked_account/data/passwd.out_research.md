# Research: sources/base-system/shadow/tests/passwd/01_passwd_-S_root_locked_account/data/passwd.out

Source group: `group-006837-03d8e07f1567`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/passwd/01_passwd_-S_root_locked_account/data/passwd.out`

- **Purpose**
  - Golden/output fixture for a `shadow` test case validating `passwd -S` status formatting for a **locked account**.

- **Important symbols / configuration**
  - `foo`: account name under test (not `root` despite directory name).
  - `L`: lock-state marker (locked password/account).
  - `07/14/2005`: last password change date in `MM/DD/YYYY`.
  - `0 99999 7 -1`: policy/status fields emitted by `passwd -S` (min days, max days, warn days, inactive/expiry sentinel).

- **Dependencies**
  - Depends on `passwd -S` output contract from `shadow` utilities.
  - Depends on locale/date formatting assumptions (US-style date).
  - Used by test harness diff/compare logic against command output.

- **Integration role**
  - Acts as expected stdout for `01_passwd_-S_root_locked_account`; helps catch regressions in status-token order/values for locked-account reporting.

- **Risks**
  - Directory/test name vs content mismatch (`root_locked_account` vs `foo`) may confuse maintainers.
  - Hard-coded date/field formatting may be brittle across platform, locale, or upstream format changes.

- **Study notes**
  - Treat as snapshot data, not semantic source logic.
  - Cross-check sibling test input/setup files to map each numeric field precisely before changing expectations.

