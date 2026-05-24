# Research: sources/base-system/shadow/tests/passwd/02_passwd_-S_root_valid_account/data/passwd.out

Source group: `group-006840-ecfcd8cef66e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/passwd/02_passwd_-S_root_valid_account/data/passwd.out`

### Purpose
Golden-output fixture for a `passwd -S` test case. It captures the exact expected stdout line for a valid account-status query.

### Important symbols / configuration
Observed line:

```text
foo P 07/13/2005 0 99999 7 -1
```

Field-like tokens (as emitted by `passwd -S`) appear to be:
- `foo`: account name under test
- `P`: password status code (set/usable password state)
- `07/13/2005`: last password change date (locale-formatted)
- `0`: minimum days before change
- `99999`: maximum password age
- `7`: warning period (days)
- `-1`: inactive/disable-after-expiry sentinel value

### Dependencies
- Test harness that compares command output to fixture text.
- `passwd` implementation and its `-S` output format.
- Locale/date formatting behavior (date token is format-sensitive).

### Integration role
This file is an assertion target in the Shadow test suite: if runtime output differs (fields/order/format), the related test should fail.

### Risks
- Brittle to locale/date-format differences (`MM/DD/YYYY` here).
- Sensitive to whitespace/token ordering.
- Account name mismatch risk (`foo` vs case name mentioning `root`) may be intentional test setup, but could confuse maintenance.

### Study notes
- Treat as exact snapshot, not semantic config.
- When debugging failures, verify locale and `passwd -S` formatting first, then policy defaults (min/max/warn/inactive).

