# Research: sources/base-system/shadow/tests/grouptools/gpasswd/61_gpasswd_usage/data/usage.out

Source group: `group-005979-269d3502161b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/61_gpasswd_usage/data/usage.out`

### Purpose
Golden-output fixture for the `gpasswd` usage/help text in test case `61_gpasswd_usage`. It defines the exact expected `--help`/usage message format.

### Important symbols / configuration
- Command synopsis: `Usage: gpasswd [option] GROUP`
- Enumerated options and descriptions:
  - `-a/--add`, `-d/--delete`, `-r/--remove-password`, `-R/--restrict`
  - `-M/--members`, `-A/--administrators`
  - `-Q/--root`, `-h/--help`
- Behavioral rule encoded in text:  
  “Except for the `-A` and `-M` options, the options cannot be combined.”

### Dependencies
- Depends on `gpasswd` option parser and help/usage rendering in shadow’s grouptools implementation.
- Depends on test harness comparison behavior (likely exact/near-exact text match, including spacing/newlines).

### Integration role
- Serves as a contract between CLI UX and tests: if usage text changes, this fixture drives pass/fail for the usage test.
- Helps detect regressions in documented flags and combination constraints.

### Risks
- Brittle to harmless formatting changes (spacing, wrapping, punctuation, capitalization).
- Locale/i18n differences can break matching if tests are not forced to `C` locale.
- Option set drift: adding/removing flags requires coordinated fixture updates.

### Study notes
- Cross-check with the matching test driver in `61_gpasswd_usage` to confirm whether comparison is strict or normalized.
- Review `gpasswd` source `usage()`/help generation to map each line to implementation and ensure rule text is enforced, not just documented.

