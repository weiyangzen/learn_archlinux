# Research: sources/base-system/shadow/tests/usertools/useradd/24_useradd_usage-s_invalid2/data/usage.out

Source group: `group-007792-b36a2dc423a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/24_useradd_usage-s_invalid2/data/usage.out`

### Purpose
Captures expected stderr output for a `useradd` test case where the `-s` shell argument is invalid (contains an embedded newline), so the command rejects it.

### Important Symbols / Configuration
- Message string:
  - `useradd: invalid shell '/home/no`
  - `body'`
- The split across two lines indicates the shell value includes a newline (`/home/no\nbody`), not just a normal bad path.

### Dependencies
- Used by the shadow test harness for `useradd` behavior verification.
- Depends on exact error text matching rules in the surrounding test framework (not shown here).

### Integration Role
Acts as a golden output fixture for regression testing input validation and error reporting in `useradd` when parsing invalid shell paths.

### Risks
- Fragile to wording/format changes in `useradd` diagnostics (prefix, quoting, newline rendering).
- Locale/i18n differences could break strict comparisons if tests are not forced to `C` locale.
- Line-ending normalization issues could affect matching due to the intentional multi-line payload.

### Study Notes
- This fixture specifically validates handling of control characters/newlines in option values, not filesystem existence.
- If a failure appears here, inspect whether parser sanitization, diagnostic formatting, or test comparison mode changed.

